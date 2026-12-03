# Informe analítico

## Actividad y economía en un escenario FiveM

**Aprendiz:** David Alejandro Orozco Henao  
**Ficha:** 3223873  
**Evidencia:** GA1-220501094-01-AA1-EV09  
**Fecha de entrega:** 03 diciembre 2026

## 1. Resumen ejecutivo

Este proyecto describe un escenario FiveM **sintético**, no una comunidad real. La actividad con más sesiones es `police_patrol` (1,024), el trabajo más frecuente es `unemployed` (1,686) y la zona con más sesiones es `Legion Square` (1,002). De 7,905 sesiones elegibles, la duración mediana es 112.50 minutos. La relación entre neto económico y tiempo total es prácticamente nula (Spearman = -0.004). Estos datos no permiten medir concurrencia simultánea ni demostrar retención o causalidad.

## 2. Contexto y pregunta

**Propósito:** practicar un proceso reproducible para describir la actividad y economía virtual de un escenario de roleplay.

**Pregunta:** ¿Qué actividades, trabajos y zonas registran más sesiones, y qué asociación descriptiva existe entre el balance económico y el tiempo de juego?

La pregunta original menciona concurrencia e influencia. Los datos disponibles solo permiten contar sesiones y jugadores únicos por categoría; no miden jugadores conectados simultáneamente ni prueban efectos causales.

**Subpreguntas:** ¿Qué categorías acumulan más sesiones? ¿Cómo se distribuye y varía la duración por actividad? ¿Qué asociación descriptiva hay entre neto económico y tiempo total? ¿Qué indica la proxy sintética a siete días?

## 3. Datos y preparación

Se usaron CSV sintéticos generados con semilla fija (Orozco Henao, s. f.). No son telemetría real y no se mezclaron con el dataset sintético de Kaggle (El Kharoua, 2024).

| Archivo | Filas | Uso |
|---|---:|---|
| `sessions_clean.csv` | 8,000 | Sesiones, duración, actividad y zona |
| `players_clean.csv` | 1,500 | Perfiles sintéticos y trabajos |
| `player_analysis.csv` | 1,500 | Indicadores agregados por jugador |

Se conservaron los valores faltantes y se excluyeron del análisis de duración las sesiones sin jugador válido, fecha interpretable o duración entre 1 y 720 minutos. Consulta el [diccionario de datos](data_dictionary.md) y el [reporte de calidad](data_quality.md).

## 4. Metodología

Se usaron Pandas para filtrar y calcular estadísticas (McKinney, 2010); Matplotlib y Seaborn para las figuras (Hunter, 2007; Waskom, 2021); y SciPy para Spearman (SciPy community, s. f.). GitHub Copilot apoyó el código y la documentación (GitHub, s. f.). Los resultados se pueden reproducir con los archivos del proyecto.

## 5. Resultados

### Duración de sesiones

| Sesiones válidas | Media | Mediana | Desviación estándar | Rango |
|---:|---:|---:|---:|---:|
| 7,905 | 152.17 min | 112.50 min | 131.48 min | 6.50–720.00 min |

La media supera la mediana, consistente con una cola de sesiones largas. El máximo de 720 minutos coincide con el límite exploratorio aplicado.

![Figura 1. Distribución de duración de sesiones elegibles, en minutos.](figures/duration_histogram.png)

### Categorías con más sesiones

| Dimensión | Categoría líder | Sesiones | Jugadores únicos |
|---|---|---:|---:|
| Actividad | `police_patrol` | 1,024 | 751 |
| Trabajo | `unemployed` | 1,686 | 316 |
| Zona | `Legion Square` | 1,002 | 740 |

Los conteos corresponden a sesiones, no a concurrencia simultánea.

![Figura 2. Actividades con más sesiones en el escenario sintético.](figures/top_activities.png)

### Duración por actividad

El diagrama compara la mediana y la dispersión de duración en las ocho actividades más frecuentes. Los valores extremos no son necesariamente errores.

![Figura 3. Distribución de duración por actividad; unidad: minutos.](figures/duration_by_activity.png)

### Economía y tiempo de juego

En 1,500 perfiles, Spearman entre neto firmado y tiempo total es -0.004 (p = 0.883). La asociación es prácticamente nula en estos datos; no demuestra causalidad.

![Figura 4. Neto económico sintético frente a tiempo total de juego.](figures/economy_vs_playtime.png)

La proxy de repetición a siete días es 96.5% entre 1,488 perfiles con observación suficiente. Es una proxy sintética, no una medida validada de retención.

![Figura 5. Correlaciones de Spearman entre indicadores sintéticos.](figures/player_correlations.png)

## 6. Respuesta y hallazgos

`police_patrol` (1,024 sesiones), `unemployed` (1,686) y `Legion Square` (1,002) lideran sus categorías. La asociación neto-tiempo es casi nula. Por tanto, el análisis responde descriptivamente sobre el escenario creado, pero no permite afirmar qué ocurre en un servidor real ni que la economía influya en la retención.

**Hallazgos:** la duración mediana es 112.50 minutos; las tres categorías líderes describen frecuencia de sesiones, no concurrencia; y Spearman = -0.004 no muestra una asociación monotónica apreciable en esta simulación.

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
