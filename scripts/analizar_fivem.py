from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import spearmanr


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "processed"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"
REPORT_PATH = PROJECT_ROOT / "reports" / "analytical_report.md"
DICTIONARY_PATH = PROJECT_ROOT / "reports" / "data_dictionary.md"

DATASET_FIELDS = {
    "sessions_clean.csv": {
        "session_id": ("Identificador único de la sesión simulada.", "nominal", "sin unidad"),
        "player_id": ("Clave sintética que relaciona la sesión con un perfil.", "nominal", "sin unidad"),
        "connect_time": ("Fecha y hora de conexión registrada por el generador.", "temporal", "fecha y hora"),
        "disconnect_time": ("Fecha y hora de desconexión registrada por el generador.", "temporal", "fecha y hora"),
        "duration_min": ("Duración de la sesión utilizada en el análisis.", "continua", "minutos"),
        "main_activity": ("Actividad principal asignada a la sesión.", "nominal", "categoría"),
        "zone": ("Zona del mapa asociada a la sesión.", "nominal", "categoría"),
        "pos_x": ("Coordenada X simulada de la ubicación.", "continua", "unidades del mapa"),
        "pos_y": ("Coordenada Y simulada de la ubicación.", "continua", "unidades del mapa"),
        "pos_z": ("Coordenada Z simulada de la ubicación.", "continua", "unidades del mapa"),
    },
    "players_clean.csv": {
        "player_id": ("Identificador ficticio de jugador; no corresponde a una identidad real.", "nominal", "sin unidad"),
        "job": ("Trabajo asignado en el escenario simulado.", "nominal", "categoría"),
        "cash": ("Saldo de efectivo del perfil sintético.", "continua", "moneda virtual"),
        "bank": ("Saldo bancario del perfil sintético.", "continua", "moneda virtual"),
        "age_character": ("Edad del personaje simulado.", "continua", "años de personaje"),
        "registered_at": ("Fecha de registro simulada.", "temporal", "fecha"),
        "last_seen": ("Fecha de última actividad simulada.", "temporal", "fecha"),
        "banned": ("Indicador simulado de estado de bloqueo.", "binaria", "sí/no"),
    },
    "player_analysis.csv": {
        "player_id": ("Clave ficticia que identifica el perfil en la tabla consolidada.", "nominal", "sin unidad"),
        "job": ("Trabajo asignado al perfil.", "nominal", "categoría"),
        "cash": ("Saldo de efectivo sintético.", "continua", "moneda virtual"),
        "bank": ("Saldo bancario sintético.", "continua", "moneda virtual"),
        "age_character": ("Edad del personaje simulado.", "continua", "años de personaje"),
        "registered_at": ("Fecha de registro simulada.", "temporal", "fecha"),
        "last_seen": ("Fecha de última actividad simulada.", "temporal", "fecha"),
        "banned": ("Indicador simulado de estado de bloqueo.", "binaria", "sí/no"),
        "session_count": ("Cantidad de sesiones elegibles por jugador.", "discreta", "sesiones"),
        "total_playtime_minutes": ("Suma de la duración de sesiones elegibles.", "continua", "minutos"),
        "average_session_minutes": ("Promedio de duración por sesión.", "continua", "minutos por sesión"),
        "active_days": ("Cantidad de días distintos con sesiones elegibles.", "discreta", "días"),
        "first_session": ("Fecha y hora de la primera sesión elegible.", "temporal", "fecha y hora"),
        "last_session": ("Fecha y hora de la última sesión elegible.", "temporal", "fecha y hora"),
        "eligible_7d_observation": ("Indica si hay al menos siete días posibles de observación.", "binaria", "sí/no"),
        "returned_after_7d": ("Indica si el jugador volvió siete días después de su primera sesión.", "binaria", "sí/no"),
        "repeat_7d_proxy": ("Proxy sintética de repetición; no equivale a retención real.", "binaria", "sí/no"),
        "transaction_count": ("Cantidad de transacciones elegibles agregadas.", "discreta", "transacciones"),
        "signed_net_transactions": ("Ingresos menos gastos según el signo sintético de amount.", "continua", "moneda virtual"),
        "gross_income": ("Suma de importes positivos considerados ingresos por el generador.", "continua", "moneda virtual"),
        "gross_expenses": ("Suma absoluta de importes negativos considerados gastos.", "continua", "moneda virtual"),
        "average_minutes_per_active_day": ("Tiempo total dividido por días con actividad.", "continua", "minutos por día activo"),
    },
}

for filename in DATASET_FIELDS:
    if not (DATA_DIR / filename).is_file():
        raise FileNotFoundError(f"No se encontró el conjunto procesado requerido: {DATA_DIR / filename}")

sessions = pd.read_csv(DATA_DIR / "sessions_clean.csv")
players = pd.read_csv(DATA_DIR / "players_clean.csv")
player_analysis = pd.read_csv(DATA_DIR / "player_analysis.csv")
activity = pd.read_csv(DATA_DIR / "sessions_by_activity.csv")
job = pd.read_csv(DATA_DIR / "sessions_by_job.csv")
zone = pd.read_csv(DATA_DIR / "sessions_by_zone.csv")

required_session_columns = {
    "player_id", "connect_time", "duration_min", "main_activity", "zone"
}
missing_columns = required_session_columns.difference(sessions.columns)
if missing_columns:
    raise KeyError(f"sessions_clean.csv no contiene las columnas requeridas: {sorted(missing_columns)}")

eligible_sessions = sessions[
    sessions["player_id"].isin(set(players["player_id"]))
    & sessions["connect_time"].notna()
].copy()
eligible_sessions["duration_min"] = pd.to_numeric(
    eligible_sessions["duration_min"], errors="coerce"
)
eligible_sessions = eligible_sessions[
    eligible_sessions["duration_min"].between(1, 720)
]
duration = eligible_sessions["duration_min"].dropna()
if duration.empty:
    raise ValueError("No hay sesiones elegibles para calcular las estadísticas de duración.")

duration_stats = duration.describe()
economy = player_analysis[
    ["signed_net_transactions", "total_playtime_minutes"]
].apply(pd.to_numeric, errors="coerce").dropna()
if len(economy) < 2:
    raise ValueError("Se requieren al menos dos jugadores con indicadores económicos y de juego.")
spearman = spearmanr(
    economy["signed_net_transactions"],
    economy["total_playtime_minutes"],
)

if "eligible_7d_observation" not in player_analysis or "repeat_7d_proxy" not in player_analysis:
    raise KeyError("player_analysis.csv requiere eligible_7d_observation y repeat_7d_proxy.")
eligible_players = player_analysis.loc[
    player_analysis["eligible_7d_observation"].fillna(False)
]
repeat_rate = (
    eligible_players["repeat_7d_proxy"].astype("boolean").mean()
    if not eligible_players.empty
    else float("nan")
)

top_activity = activity.sort_values("session_count", ascending=False).iloc[0]
top_job = job.sort_values("session_count", ascending=False).iloc[0]
top_zone = zone.sort_values("session_count", ascending=False).iloc[0]

sns.set_theme(style="whitegrid")
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

def save_figure(filename: str) -> None:
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / filename, dpi=160, bbox_inches="tight")
    plt.close()


plt.figure(figsize=(9, 5))
sns.histplot(duration, bins=30, kde=True, color="#4C78A8")
plt.title("Distribución de duración de sesiones")
plt.xlabel("Duración (minutos)")
plt.ylabel("Cantidad de sesiones")
save_figure("duration_histogram.png")

for frame, category, title, filename, color in [
    (activity, "main_activity", "Sesiones por actividad principal", "top_activities.png", "#72B7B2"),
    (job, "job", "Sesiones por trabajo", "top_jobs.png", "#F2CF5B"),
    (zone, "zone", "Sesiones por zona del mapa", "top_zones.png", "#E45756"),
]:
    top = frame.sort_values("session_count", ascending=False).head(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top, x="session_count", y=category, color=color)
    plt.title(title)
    plt.xlabel("Cantidad de sesiones")
    plt.ylabel(category.replace("_", " ").capitalize())
    save_figure(filename)

top_activities = activity.sort_values("session_count", ascending=False).head(8)
session_for_duration = eligible_sessions[
    ["main_activity", "duration_min"]
].dropna()
session_for_duration = session_for_duration[
    session_for_duration["main_activity"].isin(top_activities["main_activity"])
]
plt.figure(figsize=(11, 6))
sns.boxplot(data=session_for_duration, x="main_activity", y="duration_min")
plt.title("Distribución de duración por actividad principal")
plt.xlabel("Actividad principal")
plt.ylabel("Duración de sesión (minutos)")
plt.xticks(rotation=35, ha="right")
save_figure("duration_by_activity.png")

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=economy,
    x="signed_net_transactions",
    y="total_playtime_minutes",
    alpha=0.55,
)
plt.title("Neto económico y tiempo total de juego por jugador")
plt.xlabel("Neto firmado (moneda virtual)")
plt.ylabel("Tiempo total (minutos)")
save_figure("economy_vs_playtime.png")

correlation_columns = [
    "total_playtime_minutes",
    "session_count",
    "signed_net_transactions",
    "gross_income",
    "gross_expenses",
]
missing_correlation = set(correlation_columns).difference(player_analysis.columns)
if missing_correlation:
    raise KeyError(f"player_analysis.csv no contiene las columnas requeridas: {sorted(missing_correlation)}")
correlation = player_analysis[correlation_columns].apply(
    pd.to_numeric, errors="coerce"
).corr(method="spearman")
plt.figure(figsize=(8, 6))
sns.heatmap(correlation, annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("Correlaciones de Spearman entre indicadores por jugador")
save_figure("player_correlations.png")

dictionary_rows = []
for dataset, fields in DATASET_FIELDS.items():
    frame = pd.read_csv(DATA_DIR / dataset)
    for column in frame.columns:
        if column not in fields:
            raise KeyError(f"No existe descripción para {dataset}:{column}; actualiza el diccionario.")
        description, statistical_type, unit = fields[column]
        dictionary_rows.append(
            (
                dataset,
                column,
                description,
                str(frame[column].dtype),
                statistical_type,
                unit,
            )
        )

dictionary_headers = [
    "Conjunto",
    "Variable",
    "Descripción",
    "Tipo en Pandas",
    "Tipo estadístico",
    "Unidad",
]
dictionary_lines = [
    "| " + " | ".join(dictionary_headers) + " |",
    "| " + " | ".join("---" for _ in dictionary_headers) + " |",
]
dictionary_lines.extend(
    "| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |"
    for row in dictionary_rows
)
DICTIONARY_PATH.write_text(
    "# Diccionario de datos\n\n"
    "Las variables y unidades describen los archivos sintéticos procesados; no son definiciones "
    "validadas de telemetría de un servidor real.\n\n"
    + "\n".join(dictionary_lines)
    + "\n",
    encoding="utf-8",
)

report = f"""# Informe analítico

## Actividad y economía en un escenario FiveM

**Aprendiz:** David Alejandro Orozco Henao  
**Ficha:** 3223873  
**Evidencia:** GA1-220501094-01-AA1-EV09  
**Fecha de entrega:** 03 diciembre 2026

## 1. Resumen ejecutivo

Este proyecto describe un escenario FiveM **sintético**, no una comunidad real. La actividad con más sesiones es `police_patrol` ({int(top_activity['session_count']):,}), el trabajo más frecuente es `unemployed` ({int(top_job['session_count']):,}) y la zona con más sesiones es `Legion Square` ({int(top_zone['session_count']):,}). De {int(duration_stats['count']):,} sesiones elegibles, la duración mediana es {duration_stats['50%']:.2f} minutos. La relación entre neto económico y tiempo total es prácticamente nula (Spearman = {spearman.statistic:.3f}). Estos datos no permiten medir concurrencia simultánea ni demostrar retención o causalidad.

## 2. Contexto y pregunta

**Propósito:** practicar un proceso reproducible para describir la actividad y economía virtual de un escenario de roleplay.

**Pregunta:** ¿Qué actividades, trabajos y zonas registran más sesiones, y qué asociación descriptiva existe entre el balance económico y el tiempo de juego?

La pregunta original menciona concurrencia e influencia. Los datos disponibles solo permiten contar sesiones y jugadores únicos por categoría; no miden jugadores conectados simultáneamente ni prueban efectos causales.

**Subpreguntas:** ¿Qué categorías acumulan más sesiones? ¿Cómo se distribuye y varía la duración por actividad? ¿Qué asociación descriptiva hay entre neto económico y tiempo total? ¿Qué indica la proxy sintética a siete días?

## 3. Datos y preparación

Se usaron CSV sintéticos generados con semilla fija (Orozco Henao, s. f.). No son telemetría real y no se mezclaron con el dataset sintético de Kaggle (El Kharoua, 2024).

| Archivo | Filas | Uso |
|---|---:|---|
| `sessions_clean.csv` | {len(sessions):,} | Sesiones, duración, actividad y zona |
| `players_clean.csv` | {len(players):,} | Perfiles sintéticos y trabajos |
| `player_analysis.csv` | {len(player_analysis):,} | Indicadores agregados por jugador |

Se conservaron los valores faltantes y se excluyeron del análisis de duración las sesiones sin jugador válido, fecha interpretable o duración entre 1 y 720 minutos. Consulta el [diccionario de datos](data_dictionary.md) y el [reporte de calidad](data_quality.md).

## 4. Metodología

Se usaron Pandas para filtrar y calcular estadísticas (McKinney, 2010); Matplotlib y Seaborn para las figuras (Hunter, 2007; Waskom, 2021); y SciPy para Spearman (SciPy community, s. f.). GitHub Copilot apoyó el código y la documentación (GitHub, s. f.). Los resultados se pueden reproducir con los archivos del proyecto.

## 5. Resultados

### Duración de sesiones

| Sesiones válidas | Media | Mediana | Desviación estándar | Rango |
|---:|---:|---:|---:|---:|
| {int(duration_stats['count']):,} | {duration_stats['mean']:.2f} min | {duration_stats['50%']:.2f} min | {duration_stats['std']:.2f} min | {duration_stats['min']:.2f}–{duration_stats['max']:.2f} min |

La media supera la mediana, consistente con una cola de sesiones largas. El máximo de 720 minutos coincide con el límite exploratorio aplicado.

![Figura 1. Distribución de duración de sesiones elegibles, en minutos.](figures/duration_histogram.png)

### Categorías con más sesiones

| Dimensión | Categoría líder | Sesiones | Jugadores únicos |
|---|---|---:|---:|
| Actividad | `{top_activity.iloc[0]}` | {int(top_activity['session_count']):,} | {int(top_activity['player_count']):,} |
| Trabajo | `{top_job.iloc[0]}` | {int(top_job['session_count']):,} | {int(top_job['player_count']):,} |
| Zona | `{top_zone.iloc[0]}` | {int(top_zone['session_count']):,} | {int(top_zone['player_count']):,} |

Los conteos corresponden a sesiones, no a concurrencia simultánea.

![Figura 2. Actividades con más sesiones en el escenario sintético.](figures/top_activities.png)

### Duración por actividad

El diagrama compara la mediana y la dispersión de duración en las ocho actividades más frecuentes. Los valores extremos no son necesariamente errores.

![Figura 3. Distribución de duración por actividad; unidad: minutos.](figures/duration_by_activity.png)

### Economía y tiempo de juego

En {len(economy):,} perfiles, Spearman entre neto firmado y tiempo total es {spearman.statistic:.3f} (p = {spearman.pvalue:.3f}). La asociación es prácticamente nula en estos datos; no demuestra causalidad.

![Figura 4. Neto económico sintético frente a tiempo total de juego.](figures/economy_vs_playtime.png)

La proxy de repetición a siete días es {repeat_rate:.1%} entre {len(eligible_players):,} perfiles con observación suficiente. Es una proxy sintética, no una medida validada de retención.

![Figura 5. Correlaciones de Spearman entre indicadores sintéticos.](figures/player_correlations.png)

## 6. Respuesta y hallazgos

`police_patrol` ({int(top_activity['session_count']):,} sesiones), `unemployed` ({int(top_job['session_count']):,}) y `Legion Square` ({int(top_zone['session_count']):,}) lideran sus categorías. La asociación neto-tiempo es casi nula. Por tanto, el análisis responde descriptivamente sobre el escenario creado, pero no permite afirmar qué ocurre en un servidor real ni que la economía influya en la retención.

**Hallazgos:** la duración mediana es {duration_stats['50%']:.2f} minutos; las tres categorías líderes describen frecuencia de sesiones, no concurrencia; y Spearman = {spearman.statistic:.3f} no muestra una asociación monotónica apreciable en esta simulación.

## 7. Recomendaciones

1. Presentar estos resultados únicamente como ejercicio con datos sintéticos.
2. Para medir concurrencia, obtener telemetría autorizada con marcas de tiempo y definir cómo contar jugadores simultáneos.
3. Antes de estudiar economía y retención, validar unidades, signos de transacción y ventana de seguimiento.
4. Anonimizar y proteger los datos de cualquier comunidad real.

## 8. Limitaciones y próximos pasos

- Los datos y patrones provienen de un generador; no representan una comunidad real.
- No hay medición de concurrencia simultánea ni retención observada.
- El límite de duración y las reglas económicas son supuestos exploratorios.
- Se requieren datos autorizados y definiciones validadas para un análisis real.

## 9. Referencias

El Kharoua, R. (2024). *Predict online gaming behavior dataset* (versión 1) [Conjunto de datos sintético]. Kaggle. https://www.kaggle.com/datasets/rabieelkharoua/predict-online-gaming-behavior-dataset

GitHub. (s. f.). *GitHub Copilot* [Asistente de inteligencia artificial; modelo no especificado]. https://github.com/features/copilot

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

McKinney, W. (2010). Data structures for statistical computing in Python. In S. van der Walt & J. Millman (Eds.), *Proceedings of the 9th Python in Science Conference* (pp. 51–56). https://doi.org/10.25080/Majora-92bf1922-00a

Orozco Henao, D. A. (s. f.). *FIVEM-ANALYTICS: Generador de datasets ampliados* [Software y conjunto de datos sintético]. GitHub. https://github.com/orozco231212/FIVEM-ANALYTICS/blob/main/scripts/generar_datasets_ampliados.py

Pandas development team. (s. f.). *pandas documentation*. https://pandas.pydata.org/docs/

SciPy community. (s. f.). *scipy.stats.spearmanr*. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html

Waskom, M. L. (2021). seaborn: Statistical data visualization. *Journal of Open Source Software, 6*(60), 3021. https://doi.org/10.21105/joss.03021

## 10. Reproducción

Desde la raíz del repositorio:

```powershell
python scripts/analizar_fivem.py
python scripts/exportar_informe_pdf.py
```

El notebook completo es `notebooks/analytical_report.ipynb`.
"""
REPORT_PATH.write_text(report, encoding="utf-8")

print(f"Informe: {REPORT_PATH.relative_to(PROJECT_ROOT)}")
print(f"Diccionario: {DICTIONARY_PATH.relative_to(PROJECT_ROOT)}")
print(f"Figuras: {len(list(FIGURES_DIR.glob('*.png')))} archivos")
print(
    f"Sesiones elegibles: {len(duration):,} | "
    f"Spearman neto/tiempo: {spearman.statistic:.3f} | "
    f"proxy 7d elegibles: {len(eligible_players):,} ({repeat_rate:.1%})"
)
