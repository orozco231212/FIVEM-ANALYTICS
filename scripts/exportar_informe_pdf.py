import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    LongTable,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    TableStyle,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = PROJECT_ROOT / "reports" / "analytical_report.md"
PDF_PATH = PROJECT_ROOT / "reports" / "analytical_report.pdf"
CONTENT_WIDTH = letter[0] - 1.25 * inch


def register_fonts() -> tuple[str, str]:
    windows_regular = Path("C:/Windows/Fonts/arial.ttf")
    windows_bold = Path("C:/Windows/Fonts/arialbd.ttf")
    linux_regular = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    linux_bold = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    regular, bold = windows_regular, windows_bold
    if not regular.is_file():
        regular, bold = linux_regular, linux_bold
    if regular.is_file() and bold.is_file():
        pdfmetrics.registerFont(TTFont("ReportSans", str(regular)))
        pdfmetrics.registerFont(TTFont("ReportSans-Bold", str(bold)))
        return "ReportSans", "ReportSans-Bold"
    return "Helvetica", "Helvetica-Bold"


def inline_markup(text: str) -> str:
    links = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    escaped = html.escape(text, quote=False)
    escaped = links.sub(lambda match: match.group(1), escaped)
    escaped = re.sub(r"`([^`]+)`", r'<font name="Courier">\1</font>', escaped)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", escaped)
    return escaped


def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_report(markdown: str, styles: dict[str, ParagraphStyle]) -> list[object]:
    lines = markdown.splitlines()
    story: list[object] = []
    index = 0
    in_code = False
    code_lines: list[str] = []
    paragraph_lines: list[str] = []
    list_items: list[str] = []

    def flush_paragraph() -> None:
        if paragraph_lines:
            text = " ".join(line.strip() for line in paragraph_lines)
            story.append(Paragraph(inline_markup(text), styles["BodyTextCustom"]))
            story.append(Spacer(1, 5))
            paragraph_lines.clear()

    def flush_list() -> None:
        for item in list_items:
            story.append(
                Paragraph(
                    inline_markup(item),
                    styles["BodyTextCustom"],
                    bulletText="•",
                )
            )
        if list_items:
            story.append(Spacer(1, 4))
        list_items.clear()

    while index < len(lines):
        line = lines[index]
        if line.strip().startswith("```"):
            flush_paragraph()
            flush_list()
            if in_code:
                story.append(Preformatted("\n".join(code_lines), styles["CodeBlockCustom"]))
                story.append(Spacer(1, 8))
                code_lines.clear()
            in_code = not in_code
            index += 1
            continue
        if in_code:
            code_lines.append(line)
            index += 1
            continue

        image_match = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
        if image_match:
            flush_paragraph()
            flush_list()
            caption, relative_image = image_match.groups()
            image_path = (REPORT_PATH.parent / relative_image).resolve()
            if not image_path.is_file():
                raise FileNotFoundError(f"No se encontró la figura referenciada: {image_path}")
            if caption:
                story.append(Paragraph(inline_markup(caption), styles["CaptionCustom"]))
            story.append(
                Image(
                    str(image_path),
                    width=CONTENT_WIDTH,
                    height=3.2 * inch,
                    kind="proportional",
                )
            )
            story.append(Spacer(1, 10))
            index += 1
            continue

        if line.strip().startswith("|"):
            flush_paragraph()
            flush_list()
            rows = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                cells = table_cells(lines[index])
                if cells and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                    index += 1
                    continue
                rows.append(cells)
                index += 1
            if rows:
                column_count = max(len(row) for row in rows)
                table_data = []
                for row_index, row in enumerate(rows):
                    padded = row + [""] * (column_count - len(row))
                    style = styles["TableHeaderCustom"] if row_index == 0 else styles["TableCellCustom"]
                    table_data.append(
                        [Paragraph(inline_markup(cell), style) for cell in padded]
                    )
                if column_count == 6:
                    weights = [0.14, 0.11, 0.32, 0.14, 0.15, 0.14]
                    widths = [CONTENT_WIDTH * weight for weight in weights]
                else:
                    widths = [CONTENT_WIDTH / column_count] * column_count
                table = LongTable(
                    table_data,
                    colWidths=widths,
                    repeatRows=1,
                    hAlign="LEFT",
                )
                table.setStyle(
                    TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF5")),
                            ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#172B4D")),
                            ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B8C2CC")),
                            ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("LEFTPADDING", (0, 0), (-1, -1), 4),
                            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                            ("TOPPADDING", (0, 0), (-1, -1), 4),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                        ]
                    )
                )
                story.extend([table, Spacer(1, 10)])
            continue

        heading = re.match(r"^(#{1,3})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            flush_list()
            level = len(heading.group(1))
            style = styles[f"Heading{level}Custom"]
            story.append(Paragraph(inline_markup(heading.group(2)), style))
            index += 1
            continue

        if not line.strip():
            flush_paragraph()
            flush_list()
            index += 1
            continue

        if line.startswith(">"):
            flush_paragraph()
            flush_list()
            story.append(
                Paragraph(
                    inline_markup(line.lstrip("> ").strip()),
                    styles["QuoteCustom"],
                )
            )
            index += 1
            continue

        if re.match(r"^\s*[-*]\s+", line):
            flush_paragraph()
            list_items.append(re.sub(r"^\s*[-*]\s+", "", line))
            index += 1
            continue

        if re.match(r"^\s*\d+\.\s+", line):
            flush_paragraph()
            list_items.append(re.sub(r"^\s*\d+\.\s+", "", line))
            index += 1
            continue

        paragraph_lines.append(line)
        index += 1

    flush_paragraph()
    flush_list()
    return story


def add_page_number(canvas, document) -> None:
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#52606D"))
    canvas.drawRightString(letter[0] - 0.6 * inch, 0.35 * inch, str(document.page))
    canvas.restoreState()


def main() -> None:
    if not REPORT_PATH.is_file():
        raise FileNotFoundError(f"No se encontró el informe Markdown: {REPORT_PATH}")

    regular_font, bold_font = register_fonts()
    base = getSampleStyleSheet()
    styles = {
        "BodyTextCustom": ParagraphStyle(
            "BodyTextCustom",
            parent=base["BodyText"],
            fontName=regular_font,
            fontSize=11,
            leading=15,
            spaceAfter=3,
        ),
        "Heading1Custom": ParagraphStyle(
            "Heading1Custom",
            parent=base["Heading1"],
            fontName=bold_font,
            fontSize=25,
            leading=30,
            textColor=colors.HexColor("#17365D"),
            spaceBefore=4,
            spaceAfter=12,
        ),
        "Heading2Custom": ParagraphStyle(
            "Heading2Custom",
            parent=base["Heading2"],
            fontName=bold_font,
            fontSize=16,
            leading=20,
            textColor=colors.HexColor("#1F4E79"),
            spaceBefore=9,
            spaceAfter=6,
        ),
        "Heading3Custom": ParagraphStyle(
            "Heading3Custom",
            parent=base["Heading3"],
            fontName=bold_font,
            fontSize=12,
            leading=15,
            textColor=colors.HexColor("#2F5597"),
            spaceBefore=6,
            spaceAfter=4,
        ),
        "TableHeaderCustom": ParagraphStyle(
            "TableHeaderCustom",
            fontName=bold_font,
            fontSize=9,
            leading=11,
        ),
        "TableCellCustom": ParagraphStyle(
            "TableCellCustom",
            fontName=regular_font,
            fontSize=9,
            leading=11,
        ),
        "CaptionCustom": ParagraphStyle(
            "CaptionCustom",
            fontName=regular_font,
            fontSize=9,
            leading=12,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#404B56"),
            spaceBefore=3,
            spaceAfter=4,
        ),
        "QuoteCustom": ParagraphStyle(
            "QuoteCustom",
            fontName=regular_font,
            fontSize=9,
            leading=12,
            leftIndent=12,
            borderColor=colors.HexColor("#9FBAD0"),
            borderWidth=1,
            borderPadding=6,
            backColor=colors.HexColor("#F3F7FA"),
            spaceBefore=4,
            spaceAfter=8,
        ),
        "CodeBlockCustom": ParagraphStyle(
            "CodeBlockCustom",
            fontName="Courier",
            fontSize=8,
            leading=10,
            backColor=colors.HexColor("#F3F4F6"),
            borderColor=colors.HexColor("#D1D5DB"),
            borderWidth=0.5,
            borderPadding=6,
            leftIndent=8,
            rightIndent=8,
        ),
    }

    document = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=letter,
        rightMargin=0.62 * inch,
        leftMargin=0.62 * inch,
        topMargin=0.58 * inch,
        bottomMargin=0.62 * inch,
        title="Informe analítico FiveM - EV09",
        author="David Alejandro Orozco Henao",
    )
    story = parse_report(REPORT_PATH.read_text(encoding="utf-8"), styles)
    document.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"PDF generado: {PDF_PATH.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
