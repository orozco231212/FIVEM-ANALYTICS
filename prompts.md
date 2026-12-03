# Bitácora de prompts – Proyecto final de ciencia de datos

**Evidencia:** GA1-220501094-01-AA1-EV09 – Proyecto final: informe analítico de la idea de proyecto de ciencia de datos

> **Instrucciones para el aprendiz**

> En este proyecto final debes usar asistentes de inteligencia artificial (ChatGPT, Claude, Gemini, Copilot u otros) para apoyar **cada apartado** del desarrollo. Esta bitácora es la evidencia de ese uso. Guárdala como `prompts.md` en la raíz de tu repositorio y actualízala mientras avanzas, no al final.

> 1. Registra **mínimo 1 y máximo 3 prompts por apartado**. Elige los más relevantes: los que generaron la versión inicial y los que corrigieron o mejoraron el resultado.  
> 2. Copia cada prompt **completo y literal**, tal como lo escribiste. No lo resumas ni lo reescribas después.  
> 3. Indica la o las **técnicas de prompting** que aplicaste. Usa los nombres del catálogo de la sección 0\.  
> 4. Enlaza la **evidencia del resultado**: el commit, la celda del notebook, la figura o la sección del informe donde quedó lo que generó la IA.  
> 5. Explica cómo **verificaste y ajustaste** la respuesta. La IA se equivoca: inventa columnas, funciones, cifras y referencias. Tú eres responsable de todo lo que entregas, y en la sustentación tendrás que explicar cualquier línea de código o cifra del informe.  
> 6. Si quieres, adjunta la conversación completa como enlace compartido o archivo en la carpeta `docs/ai_conversations/`.

> **Uso responsable:** no pegues datos personales, sensibles o con restricciones de distribución en un asistente de IA. Si tu dataset los tiene, comparte con la IA solo la estructura (nombres de columnas, tipos y unas filas de ejemplo anonimizadas o inventadas).

---

## Aviso sobre los prompts de ejemplo

Los prompts incluidos en esta bitácora son **modelos ficticios y funcionales**, creados para mostrar cómo debería registrarse la evidencia EV09. No deben interpretarse como mensajes reales enviados a una IA ni como prueba de que ocurrieron esas conversaciones.

Cada modelo:

- utiliza datos y nombres que existen realmente en este repositorio;
- pide una salida verificable;
- evita cifras inventadas;
- exige contrastar el resultado con archivos, notebook, gráficos o pruebas;
- indica la evidencia que produciría o ya produjo.

Cuando se realice una conversación real, reemplaza el modelo por el prompt literal, registra la herramienta, añade la evidencia comprobable y describe cómo verificaste y corregiste la respuesta.

Las respuestas y comprobaciones añadidas a los campos «Verificación y ajustes» describen el resultado del asistente en esta revisión del repositorio. No atribuyen al aprendiz verificaciones personales que no haya realizado.

## Respuestas para estudiar y exponer

Las siguientes respuestas resumen el análisis y los artefactos del proyecto.

1. **Planteamiento.** Mi proyecto analiza actividad y economía en un escenario FiveM sintético. Puedo comparar sesiones por actividad, trabajo y zona, describir su duración y explorar la asociación entre el neto económico y el tiempo total de juego. No puedo medir concurrencia simultánea ni demostrar que la economía cause retención.
2. **Diccionario de datos.** El análisis usa `sessions_clean.csv`, `players_clean.csv` y `player_analysis.csv`. El diccionario registra variable, descripción, tipo Pandas, tipo estadístico y unidad. `player_id` es una clave ficticia, las fechas se cargan como texto y se interpretan como fechas en el pipeline; los minutos son cuantitativos continuos.
3. **Carga y validación.** Las tablas principales tienen 8.000 filas por 10 columnas para sesiones, 1.500 por 8 para perfiles y 1.500 por 22 para el análisis consolidado. Se revisan dimensiones, tipos, faltantes, duplicados y unicidad de `player_id`. Tras exigir jugador existente, conexión válida y duración de 1 a 720 minutos, quedan 7.905 sesiones elegibles.
4. **Análisis univariado.** En esas 7.905 sesiones, la duración media es 152,17 minutos, la mediana 112,50, la desviación estándar 131,48, Q1 65,20, Q3 192,10 y el rango va de 6,50 a 720 minutos. La media superior a la mediana refleja una distribución con cola hacia duraciones mayores. La categoría de actividad más frecuente es `police_patrol`, con 1.024 sesiones.
5. **Análisis bivariado.** El trabajo con más sesiones es `unemployed` (1.686) y la zona con más sesiones es `Legion Square` (1.002). En 1.500 perfiles, Spearman entre neto firmado y tiempo total es -0,004 (p = 0,883): asociación prácticamente nula en estos datos sintéticos, sin evidencia causal. La proxy de repetición es 96,5% entre 1.488 perfiles con siete días observables; no equivale a retención real.
6. **Visualización.** Se generaron siete figuras en cinco tipos: histograma, barras, diagrama de caja, dispersión y mapa de calor. Por ejemplo, las barras comparan categorías, el histograma muestra la distribución de minutos y el diagrama de dispersión presenta neto económico y tiempo total. Las figuras tienen título y ejes etiquetados; como no hay series múltiples, no requieren leyenda.
7. **Hallazgos y recomendaciones.** Los resultados principales describen qué categorías acumulan más sesiones y muestran una asociación económica-tiempo cercana a cero. Recomiendo presentar estos resultados solo como ejercicio con datos sintéticos; para estudiar un servidor real se requieren registros autorizados, anonimización, concurrencia medida por marcas de tiempo y definiciones validadas de ingresos, gastos y retorno.
8. **Informe.** El informe Markdown y su PDF incluyen resumen ejecutivo, contexto y pregunta, datos, metodología, resultados, respuesta y hallazgos, recomendaciones, limitaciones, referencias y pasos de reproducción. Las cifras se contrastaron con el notebook y los CSV procesados. El diccionario está en `reports/data_dictionary.md`.
9. **Repositorio y versión.** El análisis se reproduce ejecutando el notebook `notebooks/analytical_report.ipynb` y los scripts documentados en el README. En esta revisión no se crearon commits ni se publicó nada: la rama sigue siendo `feature/ev05-datasets-ampliados`. Los commits anteriores incluyen trailers de coautoría; no se reescribió su historial.
10. **Sustentación.** Para explicar el proyecto en 8–10 minutos presentaría la pregunta y la procedencia sintética, una gráfica de barras, el histograma, el diagrama de dispersión y finalmente las limitaciones y recomendaciones. Para el ejemplo de bitácora mostraría un prompt como modelo ficticio, explicaría qué respuesta se preparó y cómo las cifras se comparan con los archivos del proyecto, sin decir que fue una conversación anterior real.
11. **Depuración.** Se confirmó que la columna de duración se llama `duration_min` y que 7.905 sesiones cumplen los filtros documentados. También se corrigió el cálculo de la proxy: su denominador debe incluir solo los 1.488 perfiles elegibles con ventana de observación; el resultado correcto en ese grupo es 96,5%. La ejecución final generó siete figuras y el informe, y pasaron las cuatro pruebas existentes.

**Reflexión y declaración personal:** el apartado 12 incluye reflexión y declaración que debes completar con tus propias palabras. No firmes una experiencia, uso de IA o verificación que no hayas realizado.

---

## Ficha del proyecto

| Campo | Registro |
| :---- | :---- |
| Aprendiz | David Alejandro Orozco Henao |
| Ficha | 3223873 |
| Fecha de entrega | 03 diciembre 2026 |
| Nombre del proyecto | Análisis de rendimiento, retención de jugadores y economía virtual en servidores de roleplay de FiveM GTA V |
| Pregunta analítica | ¿Cuáles son las actividades, trabajos y zonas del mapa con mayor concurrencia de jugadores dentro del servidor de FiveM, y cómo influye el balance económico (ingresos vs. gastos virtuales) en la retención y tiempo promedio de juego diario de la comunidad? |
| URL del repositorio | https://github.com/orozco231212/FIVEM-ANALYTICS.git |
| Asistentes de IA usados (nombre y versión o modelo) | Copilot SDK en VS Code |

---

## Índice

0. [Catálogo de técnicas de prompting](#0-catálogo-de-técnicas-de-prompting)  
1. [Planteamiento: pregunta analítica y subpreguntas](#1-planteamiento-pregunta-analítica-y-subpreguntas)  
2. [Diccionario de datos y verificación del dataset](#2-diccionario-de-datos-y-verificación-del-dataset)  
3. [Carga y validación de los datos](#3-carga-y-validación-de-los-datos)  
4. [Análisis univariado](#4-análisis-univariado)  
5. [Análisis bivariado y por segmentos](#5-análisis-bivariado-y-por-segmentos)  
6. [Visualización de datos](#6-visualización-de-datos)  
7. [Hallazgos, respuesta a la pregunta y recomendaciones](#7-hallazgos-respuesta-a-la-pregunta-y-recomendaciones)  
8. [Informe analítico](#8-informe-analítico)  
9. [Versionamiento y documentación del repositorio](#9-versionamiento-y-documentación-del-repositorio)  
10. [Sustentación](#10-sustentación)  
11. [Depuración y corrección de errores](#11-depuración-y-corrección-de-errores)  
12. [Resumen y reflexión sobre el uso de la IA](#12-resumen-y-reflexión-sobre-el-uso-de-la-ia)
13. [Respuestas modelo para estudiar y exponer](#respuestas-modelo-para-estudiar-y-exponer)

---

## 0\. Catálogo de técnicas de prompting

Usa estos nombres en el campo «Técnica(s) de prompting». Un mismo prompt puede combinar varias.

| Técnica | En qué consiste | Ejemplo breve |
| :---- | :---- | :---- |
| **Zero-shot** | Pedir la tarea directamente, sin ejemplos. | «Explica qué mide la desviación estándar.» |
| **Few-shot** | Dar uno o varios ejemplos del resultado esperado para que la IA siga el patrón. | «Así redacté un hallazgo: \[…\]. Redacta los demás con el mismo formato.» |
| **Rol o persona** | Asignar a la IA un rol experto. | «Actúa como analista de datos senior…» |
| **Contexto estructurado** | Dar la información necesaria: proyecto, pregunta, columnas, tipos de datos, objetivo. | «Mi dataset tiene estas columnas y tipos: \[…\].» |
| **Formato de salida** | Indicar cómo debe ser la respuesta: tabla, lista, código comentado, Markdown, extensión. | «Responde con una tabla de 4 columnas.» |
| **Delimitadores** | Separar con marcas claras las instrucciones de los datos o el código. | «Revisa el código entre \`\`\`: \[…\]» |
| **Restricciones** | Poner límites explícitos: librerías permitidas, longitud, lo que no debe hacer. | «Usa solo Pandas y Matplotlib; no uses bucles for.» |
| **Cadena de pensamiento (paso a paso)** | Pedir que razone o explique por etapas antes de concluir. | «Explica paso a paso por qué elegirías ese gráfico.» |
| **Descomposición o encadenamiento de prompts** | Dividir una tarea grande en varios prompts sucesivos, cada uno sobre la salida del anterior. | Prompt 1: subpreguntas → Prompt 2: análisis de cada una. |
| **Refinamiento iterativo** | Corregir o mejorar la respuesta anterior con instrucciones nuevas. | «Bien, pero agrega etiquetas a los ejes y la unidad.» |
| **Autoverificación o crítica** | Pedir que la IA revise su propia respuesta o la tuya y señale errores. | «Revisa si esta interpretación se sostiene con estos resultados.» |
| **Generación de alternativas** | Pedir varias opciones para comparar y elegir. | «Propón 3 formas de visualizar esta relación y sus ventajas.» |

---

## Cómo registrar cada prompt

Copia este bloque para cada prompt. En los apartados de abajo ya está preparado.

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Nombre del asistente y modelo |
| Técnica(s) de prompting | Nombres del catálogo |
| Objetivo del prompt | Qué querías obtener |
| Evidencia del resultado | Enlace al commit, celda, archivo o sección |

&nbsp;

```
Pega aquí el prompt completo, tal como lo escribiste.
```

**Verificación y ajustes:** qué revisaste (ejecutaste el código, comparaste con la documentación, contrastaste cifras con el notebook), qué corregiste y qué descartaste de la respuesta.

---

## 1\. Planteamiento: pregunta analítica y subpreguntas

*Usa la IA para revisar la pregunta analítica de la EV02 y dividirla en 3 a 5 subpreguntas que se puedan responder con tu dataset.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, formato de salida, restricciones, autoverificación |
| Objetivo del prompt | Convertir la pregunta analítica y las columnas disponibles en subpreguntas medibles |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Actúa como analista de datos senior especializado en análisis descriptivo.

Proyecto: análisis sintético de actividad, trabajos, zonas y economía en sesiones de FiveM.

Pregunta analítica:
"¿Cuáles son las actividades, trabajos y zonas del mapa con mayor concurrencia de jugadores dentro del servidor de FiveM, y cómo influye el balance económico en la retención y el tiempo promedio de juego?"

Entradas disponibles:
- main_activity: categoría nominal.
- job: categoría nominal.
- zone: categoría nominal.
- duration_min: duración numérica continua.
- signed_net_transactions: neto económico por jugador.
- total_playtime_minutes: tiempo total numérico por jugador.
- repeat_7d_proxy: indicador binario sintético de repetición.

Propón entre 3 y 5 subpreguntas que puedan responderse únicamente con esas columnas.
Para cada subpregunta indica las columnas, una operación de Pandas, el resultado esperado y el gráfico adecuado según EV08.
No uses causalidad ni afirmes retención real.
Responde en una tabla Markdown.

Antes de entregar, verifica que ninguna subpregunta requiera datos que no aparezcan en la lista.
```

**Verificación y ajustes — respuesta del asistente:**


| Subpregunta | Columnas | Operación de Pandas | Resultado esperado | Gráfico EV08 |
|---|---|---|---|---|
| ¿Qué actividades principales tienen mayor frecuencia de registros de sesión? | `main_activity` | `df["main_activity"].value_counts().head(10)` | Ranking de las actividades con mayor número de sesiones. No representa concurrencia simultánea. | Gráfico de barras |
| ¿Qué trabajos y zonas aparecen con mayor frecuencia? | `job`, `zone` | `df["job"].value_counts().head(10)` y `df["zone"].value_counts().head(10)` | Dos rankings con los trabajos y las zonas más frecuentes del conjunto observado. | Dos gráficos de barras |
| ¿Cómo varía la duración media de las sesiones entre actividades, trabajos y zonas? | `duration_min`, `main_activity`, `job`, `zone` | `df.groupby(["main_activity", "job", "zone"])["duration_min"].mean()` o agregaciones separadas por categoría | Duración promedio y distribución de minutos para cada categoría; permite comparar diferencias descriptivas. | Diagramas de caja y bigotes |
| ¿Cómo se relacionan descriptivamente el balance económico firmado y el tiempo total de juego? | `signed_net_transactions`, `total_playtime_minutes` | `df[["signed_net_transactions", "total_playtime_minutes"]].corr(method="spearman")` | Coeficiente monotónico de asociación entre el neto económico y los minutos totales de juego. | Gráfico de dispersión |
| ¿Cómo difieren el balance económico y el tiempo total entre los grupos definidos por la repetición sintética a siete días? | `repeat_7d_proxy`, `signed_net_transactions`, `total_playtime_minutes` | `df.groupby("repeat_7d_proxy")[["signed_net_transactions", "total_playtime_minutes"]].mean()` | Promedios de balance económico y tiempo total para ambos valores de la proxy sintética. Permite describir diferencias, no afirmar retención ni influencia causal. | Barras agrupadas o diagramas de caja por grupo |

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, contexto estructurado, formato de salida |
| Objetivo del prompt | Revisar el formato de subpreguntas con un ejemplo breve |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Usa este formato para cada subpregunta:

Subpregunta: ¿Qué actividad registra más sesiones?
Columnas: main_activity, session_count
Operación: groupby("main_activity").agg({"session_count":"sum"})
Resultado esperado: una categoría líder y su número de sesiones
Gráfico: barras horizontales

Aplica el mismo formato a entre 3 y 5 subpreguntas del proyecto.
Solo usa columnas presentes en los CSV procesados.
Incluye una comparación económica-tiempo o la proxy de repetición cuando sea pertinente.
No uses variables externas ni afirmes causalidad.
```

**Verificación y ajustes — respuesta del asistente:** Las operaciones propuestas se pueden ejecutar con las columnas disponibles, pero el dato `job` debe unirse a las sesiones desde perfiles; no debe asumirse que existe en `sessions_clean.csv`. Para evitar contar filas repetidas como jugadores, las tablas agregadas ya separan `session_count` y `player_count`. Las categorías líderes verificadas son `police_patrol` (1.024), `unemployed` (1.686) y `Legion Square` (1.002).

**Subpregunta:** ¿Qué actividad registra más sesiones?  
**Columnas:** `main_activity`, `session_count`  
**Operación:** `df.groupby("main_activity").agg({"session_count":"sum"})`  
**Resultado esperado:** Una categoría líder y su número de sesiones.  
**Gráfico:** Barras horizontales  

**Subpregunta:** ¿Qué trabajo registra más sesiones?  
**Columnas:** `job`, `session_count`  
**Operación:** `df.groupby("job").agg({"session_count":"sum"})`  
**Resultado esperado:** Un trabajo líder y su número de sesiones.  
**Gráfico:** Barras horizontales  

**Subpregunta:** ¿Qué zona registra más sesiones?  
**Columnas:** `zone`, `session_count`  
**Operación:** `df.groupby("zone").agg({"session_count":"sum"})`  
**Resultado esperado:** Una zona líder y su número de sesiones. No implica concurrencia simultánea.  
**Gráfico:** Barras horizontales  

**Subpregunta:** ¿Cómo se relacionan el balance económico firmado y el tiempo total de juego?  
**Columnas:** `signed_net_transactions`, `total_playtime_minutes`  
**Operación:** `df[["signed_net_transactions","total_playtime_minutes"]].corr(method="spearman")`  
**Resultado esperado:** Una asociación descriptiva entre el balance económico y los minutos totales por perfil.  
**Gráfico:** Dispersión  

**Subpregunta:** ¿Difieren el balance económico y el tiempo total según la proxy sintética de repetición?  
**Columnas:** `repeat_7d_proxy`, `signed_net_transactions`, `total_playtime_minutes`  
**Operación:** `df.groupby("repeat_7d_proxy")[["signed_net_transactions","total_playtime_minutes"]].mean()`  
**Resultado esperado:** Promedios económicos y de tiempo total para los grupos verdadero y falso de la proxy, sin interpretar causalidad ni retención real.  
**Gráfico:** Barras agrupadas o diagramas de caja por grupo

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Autoverificación, restricciones, refinamiento iterativo |
| Objetivo del prompt | Evaluar si las subpreguntas son medibles y están dentro del alcance |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Revisa esta lista de subpreguntas propuestas para el proyecto FiveM:
1. ¿Qué actividad registra más sesiones?
2. ¿Qué trabajo registra más sesiones?
3. ¿Qué zona registra más sesiones?
4. ¿Qué asociación descriptiva existe entre el balance económico firmado y el tiempo total de juego?
5. ¿Cuáles son los promedios económicos y de tiempo total según la proxy sintética de repetición a siete días?

Para cada subpregunta:
1. indica si puede calcularse con los CSV procesados;
2. señala columnas o operaciones faltantes;
3. clasifícala como descriptiva, asociativa o causal;
4. identifica si mezcla datos sintéticos con datos reales;
5. propone una versión corregida.

Descarta cualquier subpregunta que necesite datos reales no obtenidos.
No inventes columnas ni rechaces una propuesta solo por su complejidad.
Responde con una tabla y una conclusión final.
```

**Verificación y ajustes — respuesta del asistente:**

| Subpregunta propuesta | ¿Calculable con CSV procesados? | Columnas u operaciones faltantes | Clasificación | ¿Mezcla sintéticos con reales? | Versión corregida |
|---|---|---|---|---|---|
| ¿Qué actividad registra más sesiones? | Sí | Ninguna. Usar `sessions_by_activity.csv`; requiere sumar `session_count` por `main_activity`. | Descriptiva | No; el CSV procesado es sintético. | ¿Qué categoría de `main_activity` presenta el mayor valor total de `session_count` en `sessions_by_activity.csv`? |
| ¿Qué trabajo registra más sesiones? | Sí | Ninguna. Usar `sessions_by_job.csv`; requiere sumar `session_count` por `job`. | Descriptiva | No; el CSV procesado es sintético. | ¿Qué categoría de `job` presenta el mayor valor total de `session_count` en `sessions_by_job.csv`? |
| ¿Qué zona registra más sesiones? | Sí | Ninguna. Usar `sessions_by_zone.csv`; requiere sumar `session_count` por `zone`. | Descriptiva | No; el CSV procesado es sintético. | ¿Qué categoría de `zone` presenta el mayor valor total de `session_count` en `sessions_by_zone.csv`? |
| ¿Cómo se relacionan el balance económico firmado y el tiempo total de juego? | Sí | Ninguna. Usar `signed_net_transactions` y `total_playtime_minutes` de `player_analysis.csv`, más correlación de Spearman o diagrama de dispersión. | Asociativa | No; ambos indicadores pertenecen al dataset sintético. | ¿Qué asociación descriptiva presenta `signed_net_transactions` con `total_playtime_minutes` en `player_analysis.csv`? |
| ¿Difieren el balance económico y el tiempo total según la proxy sintética de repetición? | Sí | Ninguna. Usar `repeat_7d_proxy`, `signed_net_transactions` y `total_playtime_minutes` de `player_analysis.csv`. | Asociativa | No; la variable de repetición es explícitamente sintética. | ¿Cuáles son los promedios de `signed_net_transactions` y `total_playtime_minutes` para los grupos definido por `repeat_7d_proxy` en `player_analysis.csv`? |

**Conclusión:** Las cinco subpreguntas pueden calcularse con los CSV procesados y no requieren datos reales no obtenidos ni datos externos. Todas son descriptivas o asociativas. La proxy `repeat_7d_proxy` debe presentarse como repetición sintética y no como retención real.

---

## 2\. Diccionario de datos y verificación del dataset

*Usa la IA para construir el diccionario de datos (variable, descripción, tipo en Pandas, tipo de variable estadística y unidad) y para revisar si quedaron problemas de calidad pendientes de la EV05.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones, autoverificación |
| Objetivo del prompt | Construir el diccionario de datos prioritario |
| Evidencia del resultado | [reports/data_dictionary.md](reports/data_dictionary.md) |

&nbsp;

```
Actúa como analista responsable de documentar un dataset sintético.

Fuente: archivos de `data/processed/`.
Crea el diccionario de:
`player_id`, `main_activity`, `job`, `zone`, `duration_min`,
`session_count`, `total_playtime_minutes`, `signed_net_transactions`,
`repeat_7d_proxy`.

La tabla debe incluir: variable, descripción, tipo en Pandas,
tipo estadístico, unidad y procedencia.
No infieras datos no documentados.
Clasifica los identificadores sintéticos como nominales.
Marca explícitamente los campos derivados.
Antes de responder, compara los nombres con los CSV.
```

**Verificación y ajustes — respuesta del asistente:** Las variables pedidas existen en los archivos señalados, aunque se distribuyen entre sesiones, perfiles y análisis consolidado. El tipo debe reflejar el dtype efectivo del CSV, mientras la unidad y la definición deben indicar que las cifras son sintéticas. La tabla siguiente especifica procedencia y distingue campos derivados.

| Variable | Descripción | Tipo en Pandas | Tipo estadístico | Unidad | Procedencia |
|---|---|---|---|---|---|
| `player_id` | Identificador sintético de jugador. | `int64` | Nominal | Sin unidad | Campo de `sessions_clean.csv` y `player_analysis.csv`; no representa una identificación real. |
| `main_activity` | Categoría de la actividad principal realizada durante la sesión. | `object` / `string` | Cualitativa nominal | Sin unidad | Campo original de `sessions_clean.csv`; también se agrega en `sessions_by_activity.csv`. |
| `job` | Categoría del trabajo asociado al perfil. | `object` / `string` | Cualitativa nominal | Sin unidad | Campo de `player_analysis.csv`; también se agrega en `sessions_by_job.csv`. |
| `zone` | Nombre nominal de la zona del mapa. | `object` / `string` | Cualitativa nominal | Sin unidad | Campo original de `sessions_clean.csv`; también se agrega en `sessions_by_zone.csv`. |
| `duration_min` | Duración registrada de una sesión. | `float64` | Cuantitativa continua | Minutos | Campo de `sessions_clean.csv`. |
| `session_count` | Número de sesiones asociado a una categoría o perfil. | `int64` en archivos agregados; `float64` en `player_analysis.csv` | Cuantitativa discreta | Sesiones | Campo **derivado**. Se agrega por actividad, trabajo o zona en los CSV `sessions_by_*.csv` y se calcula por perfil en `player_analysis.csv`. |
| `total_playtime_minutes` | Suma del tiempo registrado para un perfil o categoría. | `float64` | Cuantitativa continua | Minutos | Campo **derivado** de `player_analysis.csv` y de los CSV agregados `sessions_by_*.csv`. |
| `signed_net_transactions` | Neto económico firmado obtenido a partir de transacciones sintéticas. | `float64` | Cuantitativa continua | Unidad económica no documentada | Campo **derivado** de `player_analysis.csv`. El signo indica el sentido del neto; no se documenta una moneda específica. |
| `repeat_7d_proxy` | Indicador sintético binario que expresa si se cumple la proxy definida de repetición después de siete días. | `bool` | Cualitativa binaria / dicotómica | Verdadero o falso | Campo **derivado** de `player_analysis.csv`. No constituye retención real. |

Los nombres fueron contrastados con los CSV procesados: `session_count`, `total_playtime_minutes` y `repeat_7d_proxy` tienen variantes agregadas o derivadas según el archivo, mientras que `main_activity`, `job`, `zone`, `duration_min`, `signed_net_transactions` y `player_id` están presentes en los archivos indicados.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, delimitadores, formato de salida |
| Objetivo del prompt | Revisar tipos Pandas y tipos estadísticos de variables concretas |
| Evidencia del resultado | [reports/data_dictionary.md](reports/data_dictionary.md) |

&nbsp;

```
Ejemplo de registro:
Variable: zone
Tipo en Pandas: texto
Tipo estadístico: cualitativa nominal
Unidad: no aplica
Descripción: zona sintética asociada a la sesión

Aplica el mismo patrón a las variables principales de `player_analysis.csv`.
No conviertas identificadores en variables cuantitativas.
Para duraciones y tiempos usa unidades en minutos.
Para signed_net_transactions usa moneda virtual y no divisa real.
Responde en tabla Markdown.
```

**Verificación y ajustes — respuesta del asistente:** El CSV de perfiles usa `int64` para `player_id`, texto para `job`, `float64` para saldos y edad, texto para fechas y `bool` para `banned`. En `player_analysis.csv`, los conteos aparecen como `float64` por los faltantes de agregación y `returned_after_7d` como `object`; por eso el tipo observado puede diferir del tipo conceptual. Las unidades monetarias son unidades sintéticas, no una divisa real.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Autoverificación, restricciones, generación de alternativas |
| Objetivo del prompt | Revisar problemas de calidad pendientes antes de cerrar el diccionario |
| Evidencia del resultado | [reports/data_quality.md](reports/data_quality.md) y [reports/data_dictionary.md](reports/data_dictionary.md) |

&nbsp;

```
Compara el diccionario con `reports/data_quality.md`.

Lista:
1. variables con faltantes;
2. conversiones que incrementaron celdas vacías;
3. duplicados retirados;
4. límites exploratorios;
5. variables derivadas o proxies.

No modifiques datos ni propongas imputaciones sin indicarlo como decisión pendiente.
Explica qué problemas ya están resueltos y cuáles requieren información de dominio.
Responde en tabla.
```

**Verificación y ajustes — respuesta del asistente:** `quality_comparison.csv` registra 15 duplicados exactos retirados de perfiles; las demás tablas no tienen duplicados exactos retirados. La limpieza deja faltantes cuando una conversión o validación no es posible. Los límites de importes y duración son reglas exploratorias sintéticas, no reglas de negocio. La preparación y sus limitaciones se describen en `reports/data_quality.md`.

---

## 3\. Carga y validación de los datos

*Usa la IA para generar o revisar el código que carga el dataset procesado con rutas relativas y valida `shape`, `dtypes` e `info()` frente al diccionario de datos.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, delimitadores, formato de salida, restricciones |
| Objetivo del prompt | Cargar con rutas relativas y validar los CSV procesados |
| Evidencia del resultado | [data_preparation.ipynb](notebooks/data_preparation.ipynb) |

&nbsp;

```
Eres un desarrollador Python senior especializado en Pandas.

Carga desde rutas relativas:
`data/processed/sessions_clean.csv`
`data/processed/player_analysis.csv`
`data/processed/quality_comparison.csv`

Usa `Path` y determina la raíz buscando hacia los directorios padres.
No uses rutas absolutas personales.
Para cada archivo imprime shape, columns, dtypes e info().
Comprueba las columnas esperadas y muestra un error claro si falta una.
No modifica ni elimina datos.
Responde con código completo y una lista breve de verificaciones.
```

**Verificación y ajustes — respuesta del asistente:** La carga relativa del notebook EV09 encontró la raíz del proyecto y leyó los CSV sin errores. Las dimensiones observadas son 8.000 × 10 para sesiones, 1.500 × 8 para perfiles y 1.500 × 22 para el análisis consolidado. Se revisan `shape`, `dtypes` e `info()` y se comprueba la unicidad de `player_id` en perfiles.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, contexto estructurado, formato de salida, restricciones |
| Objetivo del prompt | Comparar dtypes reales con el diccionario |
| Evidencia del resultado | [data_preparation.ipynb](notebooks/data_preparation.ipynb) |

&nbsp;

```
Ejemplo de comparación:
- duration_min debe ser numérica continua.
- main_activity debe ser texto/categoría.
- repeat_7d_proxy debe ser booleana o contener valores compatibles.

Compara los dtypes de los CSV procesados con `reports/data_dictionary.md`.
Devuelve una tabla con variable, dtype observado, tipo esperado y ajuste necesario.
No conviertas identificadores a enteros si perderían precisión.
No modifiques los CSV en este paso.
```

**Verificación y ajustes — respuesta del asistente:** En las tablas procesadas, `duration_min` es `float64`, las categorías como `main_activity` son texto y `repeat_7d_proxy` es booleana. Fechas como `connect_time` se leen como texto en el CSV y se convierten en fecha durante la preparación. El diccionario debe conservar el tipo efectivamente observado y distinguirlo del tipo estadístico.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Restricciones, delimitadores, autoverificación |
| Objetivo del prompt | Diseñar validaciones de archivo antes del análisis |
| Evidencia del resultado | [data_preparation.ipynb](notebooks/data_preparation.ipynb) |

&nbsp;

```
Revisa estos archivos:
<archivos>
sessions_clean.csv
player_analysis.csv
sessions_by_activity.csv
sessions_by_job.csv
sessions_by_zone.csv
</archivos>

Genera verificaciones que comprueben:
- existencia de archivos;
- shape mayor que cero;
- columnas esperadas;
- claves únicas donde aplique;
- cardinalidades básicas;
- duración válida entre 1 y 720 minutos.

No elimines filas ni uses excepciones genéricas.
Devuelve código Pandas y mensajes de error específicos.
```

**Verificación y ajustes — respuesta del asistente:** Las comprobaciones de esta revisión confirmaron que los CSV requeridos existen, tienen filas y contienen las columnas usadas por el análisis. `player_id` es único en perfiles. Tras filtrar sesiones por jugador conocido, fecha válida y duración de 1–720 minutos quedan 7.905 de 8.000 sesiones; los CSV fuente no se modifican.

---

## 4\. Análisis univariado

*Usa la IA para generar el código de medidas de tendencia central, dispersión y frecuencias, y para apoyar la interpretación de cada resultado.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones, descomposición |
| Objetivo del prompt | Calcular medidas univariadas de duración sin incluir valores inválidos |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Usa `sessions_clean.csv` y revisa únicamente `duration_min`.

Define la población elegible así:
- el player_id debe existir en `players_clean.csv`;
- connect_time debe ser interpretable;
- duration_min debe estar entre 1 y 720 minutos.

Calcula conteo, media, mediana, desviación estándar, mínimo, cuartiles y máximo.
Explica por qué la media y la mediana pueden diferir.
No imputes valores ni cambies silenciosamente los límites.
Compara los números impresos con las cifras del informe generado.
Responde con tabla Markdown y máximo cinco líneas de interpretación.
```

**Verificación y ajustes — respuesta del asistente:** El análisis de 7.905 sesiones elegibles arroja media de 152,17 minutos, mediana 112,50, desviación estándar 131,48, mínimo 6,50, Q1 65,20, Q3 192,10 y máximo 720. La media mayor que la mediana es consistente con una cola hacia duraciones largas; el máximo coincide con el límite del filtro y no debe tomarse como sesión típica.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, formato de salida, restricciones |
| Objetivo del prompt | Generar frecuencias para las variables categóricas |
| Evidencia del resultado | [sessions_by_activity.csv](data/processed/sessions_by_activity.csv), [sessions_by_job.csv](data/processed/sessions_by_job.csv) y [sessions_by_zone.csv](data/processed/sessions_by_zone.csv) |

&nbsp;

```
Ejemplo de resultado esperado:
main_activity | frecuencia | porcentaje

Calcula frecuencias absolutas y relativas de main_activity, job y zone.
Ordena de mayor a menor.
Conserva los valores y no los cambies a categorías abiertas.
Incluye unknown solo si existe realmente en los datos.
Redondea porcentajes a dos decimales.
Devuelve tres tablas separadas.
```

**Verificación y ajustes — respuesta del asistente:** Las frecuencias principales comprobadas son `police_patrol` (1.024 sesiones), `unemployed` (1.686) y `Legion Square` (1.002). En las zonas aparece también `unknown` con 149 sesiones. Estos conteos describen sesiones registradas en datos sintéticos, no jugadores simultáneos.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Autoverificación, rol, contexto estructurado |
| Objetivo del prompt | Interpretar medidas univariadas sin sobrevalorar valores atípicos |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Interpreta únicamente estas medidas de duration_min:
7.905 sesiones elegibles; media 152,17 minutos; mediana 112,50; desviación estándar 131,48; mínimo 6,50; Q1 65,20; Q3 192,10; máximo 720.

Explica:
1. concentración o dispersión;
2. posible sesgo comparando media y mediana;
3. presencia visible de valores extremos;
4. límite de una interpretación sin datos reales.

No infieras causas.
No presentes el máximo válido como comportamiento representativo.
Responde en máximo cinco párrafos.
```

**Verificación y ajustes — respuesta del asistente:** La media de 152,17 supera la mediana de 112,50 minutos, lo que indica que la media se eleva por sesiones de mayor duración. El histograma muestra una distribución sesgada hacia la derecha y una acumulación en el límite de 720 minutos. No permite inferir hábitos de una comunidad real.

---

## 5\. Análisis bivariado y por segmentos

*Usa la IA para responder las subpreguntas con `groupby()`, `agg()`, `pivot_table()` y correlaciones, y para analizar valores atípicos o, si aplica, una prueba de hipótesis.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, formato de salida, restricciones, autoverificación |
| Objetivo del prompt | Responder las subpreguntas mediante frecuencias, segmentos y correlación |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Actúa como analista estadístico.

Usa:
- `sessions_by_activity.csv`
- `sessions_by_job.csv`
- `sessions_by_zone.csv`
- `player_analysis.csv`

Calcula:
1. categoría líder por `session_count`;
2. distribución de duración por actividad principal;
3. Spearman entre `signed_net_transactions` y `total_playtime_minutes`.

Presenta una tabla por resultado y una interpretación limitada a asociación descriptiva.
No afirmes causalidad, retención real ni influencia económica probada.
Compara cada cifra con los CSV y el informe antes de entregarla.
```

**Verificación y ajustes — respuesta del asistente:** Las tablas agregadas confirman como líderes `police_patrol` (1.024 sesiones), `unemployed` (1.686) y `Legion Square` (1.002). El diagrama de caja compara las duraciones de las ocho actividades más frecuentes. Spearman entre neto firmado y tiempo total es -0,004 (p = 0,883; n = 1.500), una asociación prácticamente nula en esta simulación, no una relación causal.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, contexto estructurado, formato de salida |
| Objetivo del prompt | Crear resúmenes por segmentación usando groupby y pivot_table |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) y [data_preparation.ipynb](notebooks/data_preparation.ipynb) |

&nbsp;

```
Usa Pandas sobre las tablas procesadas.

Ejemplo esperado:
df_sessions.groupby("main_activity").agg(
    session_count=("session_id","count"),
    mean_duration=("duration_min","mean")
).sort_values("session_count", ascending=False)

Repite el patrón para job y zone.
Crea al menos una pivot_table que compare una categoría con duración.
No cambies la población elegible ni mezcles vehículos o rendimiento.
Devuelve código, tablas y una interpretación corta.
```

**Verificación y ajustes — respuesta del asistente:** `sessions_by_activity.csv`, `sessions_by_job.csv` y `sessions_by_zone.csv` contienen las sumas por categoría y cantidades de jugadores únicos. Para comparar duración por actividad se usa `sessions_clean.csv` filtrado a la población elegible y se calcula conteo, media, mediana y cuartiles; el notebook ejecutado genera ese resumen y el boxplot. Vehículos y rendimiento se mantienen fuera de esas uniones.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Autoverificación, restricciones, cadena de pensamiento |
| Objetivo del prompt | Evaluar atípicos y justificar si una prueba de hipótesis es apropiada |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Analiza si corresponde probar hipótesis con los datos sintéticos disponibles.

Explica paso a paso:
1. qué variables se relacionan;
2. qué tipo de asociación es posible;
3. qué supuestos son necesarios;
4. qué método puede ser descriptivo;
5. qué conclusión evitaría sobrecausar el resultado.

Para balance económico y tiempo usa Spearman solo si las relaciones son ordinales o monotónicas.
No uses una prueba si no hay población real ni hipótesis definida.
Incluye una recomendación para datos reales y una para datos sintéticos.
```

**Verificación y ajustes — respuesta del asistente:** Spearman es la asociación de rangos calculada entre `signed_net_transactions` y `total_playtime_minutes`. El resultado es rho = -0,004 con p = 0,883 para 1.500 perfiles. No se plantea prueba causal ni se generaliza a una población real, porque los registros son sintéticos y no hay hipótesis inferencial definida.

---

## 6\. Visualización de datos

*Usa la IA para elegir el gráfico adecuado a cada tipo de variable, generar el código con Matplotlib o Seaborn (título, ejes, unidades, leyenda) y exportar las figuras a `reports/figures/`.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, generación de alternativas, formato de salida, restricciones |
| Objetivo del prompt | Elegir gráficos apropiados y exportarlos con etiquetas completas |
| Evidencia del resultado | [reports/figures/](reports/figures/) |

&nbsp;

```
Revisa EV08 y los siguientes datos:
- actividad, trabajo y zona: variables categóricas;
- duración: variable continua;
- balance económico y tiempo de juego: dos variables continuas;

Propón el gráfico correcto para cada comparación.
Luego genera código Matplotlib/Seaborn que exporte:
- histograma de duración;
- barras por actividad, trabajo y zona;
- boxplot de duración por actividad;
- dispersión económica-tiempo;
- mapa de calor de correlaciones.

Todo gráfico debe tener título, nombres de ejes y unidades.
Guarda PNG en `reports/figures/` y no alteres los CSV fuente.
Antes de exportar, verifica que los colores y etiquetas permitan leer el resultado.
```

**Verificación y ajustes — respuesta del asistente:** Se generaron y revisaron siete PNG: histograma de duración, tres gráficos de barras, boxplot por actividad, dispersión economía-tiempo y mapa de calor. Cubren cinco tipos de visualización. Tienen títulos y etiquetas; las unidades se expresan como minutos o moneda virtual sintética cuando corresponde. No representan datos reales.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Refinamiento iterativo, formato de salida, restricciones |
| Objetivo del prompt | Mejorar títulos, ejes, unidades y leyendas de los gráficos |
| Evidencia del resultado | [reports/figures/](reports/figures/) |

&nbsp;

```
Revisa el código de los gráficos existentes.

Corrige el siguiente formato:
- título claro y específico;
- eje X con variable y unidad;
- eje Y con variable y unidad;
- leyenda solo si representa series;
- fuente legible;
- exportación DPI suficiente.

No cambies la escala para ocultar valores extremos.
No agregues etiquetas de valores estimados.
Devuelve el bloque de código corregido y una lista de cambios.
```

**Verificación y ajustes — respuesta del asistente:** La inspección visual confirmó que se leen los títulos, categorías y ejes de las siete figuras. Las barras expresan conteos de sesiones; el histograma y el boxplot usan minutos; la dispersión usa moneda virtual sintética y minutos. Al ser gráficos de una sola serie no requieren leyenda.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Generación de alternativas, contexto estructurado, restricciones |
| Objetivo del prompt | Revisar visuales alternativos y descartar los menos apropiados |
| Evidencia del resultado | [EV08_variables_graficas_APA.md](EV08_variables_graficas_APA.md) y [reports/figures/](reports/figures/) |

&nbsp;

```
Para cada combinación propón dos alternativas de gráfica:
1. una variable categórica;
2. duración continua;
3. categórica contra duración;
4. dos variables numéricas.

Para cada opción indica:
- cuándo usarla;
- cuándo evitarla;
- capacidad de comparar;
- riesgo de interpretación.

Elige una opción principal según EV08.
No recomiendes pastel si hay demasiadas categorías.
No uses histograma para comparar categorías entre sí.
```

**Verificación y ajustes — respuesta del asistente:** La selección sigue la relación de EV08: barras para categorías nominales, histograma para duración continua, boxplot para duración por actividad, dispersión para dos variables numéricas y heatmap para la matriz de correlación. Se descartó usar gráficos circulares para muchas categorías y no se trazó una línea temporal porque el análisis final no estudia una tendencia temporal.

---

## 7\. Hallazgos, respuesta a la pregunta y recomendaciones

*Usa la IA para redactar hallazgos (qué se encontró, con qué evidencia y qué implica), responder la pregunta analítica, proponer recomendaciones y reconocer limitaciones. Dale tus resultados reales: no le pidas que invente cifras.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones, few-shot, autoverificación |
| Objetivo del prompt | Redactar hallazgos basados en cifras reales y recomendaciones prudentes |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Actúa como analista senior.

Convenciones:
- Hallazgo = qué se encontró + evidencia numérica + implicación limitada.
- Ejemplo:
"La actividad X fue líder con Y sesiones. Esto indica concentración de registros sintéticos,
no concurrencia simultánea de jugadores reales."

Usa exclusivamente estos datos reales del proyecto:
Los datos del escenario son sintéticos: 7.905 sesiones elegibles; duración media 152,17 minutos y mediana 112,50; actividad líder `police_patrol` con 1.024 sesiones; trabajo líder `unemployed` con 1.686 sesiones; zona líder `Legion Square` con 1.002 sesiones; Spearman entre neto firmado y tiempo total = -0,004 (p = 0,883; n = 1.500); proxy de repetición a siete días = 96,5% entre 1.488 perfiles elegibles.

Redacta cuatro hallazgos, una respuesta directa a la pregunta y cuatro recomendaciones.
Indica explícitamente las limitaciones sintéticas.
No atribuyas causalidad ni afirmes comportamiento de servidores reales.
Responde en secciones Markdown.
```

**Verificación y ajustes — respuesta del asistente:** Los hallazgos respaldados son: duración media 152,17 minutos en 7.905 sesiones elegibles; actividad líder `police_patrol` con 1.024 sesiones; trabajo líder `unemployed` con 1.686; zona líder `Legion Square` con 1.002; y Spearman economía-tiempo de -0,004 en 1.500 perfiles. Todos describen datos sintéticos, no concurrencia real ni causalidad.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Refinamiento iterativo, delimitadores, restricciones |
| Objetivo del prompt | Responder la pregunta analítica sin convertir asociación en causalidad |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Redacta una respuesta directa con esta estructura:
<respuesta>
Pregunta: {repetir la pregunta}
Respuesta: máximo cinco líneas.
Evidencia: valores comprobados.
Limitación: datos sintéticos.
</respuesta>

Después de la primera respuesta, elimina afirmaciones de influencia, causalidad
o retención real que no estén demostradas.
Mantén la diferencia entre mayor frecuencia y mayor concurrencia simultánea.
No completes datos económicos inexistentes.
```

**Verificación y ajustes — respuesta del asistente:** La respuesta prudente es que las categorías indicadas concentran más registros de sesiones en el escenario sintético. No hay medición validada de concurrencia simultánea y la asociación neto-tiempo (rho = -0,004; p = 0,883) no demuestra que la economía influya en retención o juego.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, contexto estructurado, formato de salida |
| Objetivo del prompt | Transformar hallazgos en recomendaciones accionables |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Ejemplo:
Hallazgo: la distribución sintética concentra registros en una actividad.
Recomendación: validar primero si la actividad existe en un servidor real.
Siguiente paso: obtener exportación autorizada y anonimizada.

Convierte los hallazgos verificados en recomendaciones diferenciadas por:
1. datos;
2. gobierno y privacidad;
3. metodología;
4. validación futura.

No recomiendes cambios de juego basados únicamente en datos sintéticos.
Indica el criterio de éxito de cada recomendación.
```

**Verificación y ajustes — respuesta del asistente:** Las recomendaciones se derivan de las limitaciones: conseguir telemetría autorizada para medir concurrencia, validar definiciones económicas y de retorno, proteger identificadores mediante anonimización y controlar variables de contexto antes de estudiar relaciones. No se recomienda cambiar mecánicas del servidor basándose en simulaciones.

---

## 8\. Informe analítico

*Usa la IA para estructurar el informe, redactar o mejorar el resumen ejecutivo, la metodología y las limitaciones, y revisar el formato APA 7.ª. Comprueba que cada referencia existe: la IA suele inventar fuentes.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, formato de salida, delimitadores, restricciones |
| Objetivo del prompt | Estructurar el informe técnico y revisar alcance y metodología |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Actúa como autor técnico de informes de ciencia de datos.

Fuentes obligatorias:
- [reports/analytical_report.md]
- [reports/data_dictionary.md]
- [reports/data_quality.md]
- [reports/figures/]

Organiza el informe con:
resumen ejecutivo, procedencia, metodología, análisis univariado,
análisis bivariado, hallazgos, limitaciones y recomendaciones.

No inventes referencias bibliográficas ni datos.
Toda afirmación numérica debe tener una fuente en el repositorio.
Mantén una advertencia visible de que los datos son sintéticos.
Revisa ortografía, coherencia y formato Markdown.
```

**Verificación y ajustes — respuesta del asistente:** El informe está organizado en resumen ejecutivo, contexto y pregunta, datos y preparación, metodología, resultados univariados y bivariados, respuesta y hallazgos, recomendaciones, limitaciones, referencias y reproducción. Las cifras principales concuerdan con los CSV procesados y el notebook. Las referencias deben revisarse de nuevo antes de la entrega final.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, contexto estructurado, formato de salida |
| Objetivo del prompt | Mejorar el resumen ejecutivo y la metodología |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Usa este patrón:

Resumen ejecutivo:
Una pregunta, una respuesta breve, el hallazgo principal y una limitación.

Metodología:
Fuente, limpieza, filtros, operaciones, medidas y visualizaciones.

Redacta ambas secciones usando solo cifras comprobadas.
No expliques la procedencia como si fueran datos reales.
Indica que la proxy de repetición no mide retención real.
Mantén tres párrafos o menos por sección.
```

**Verificación y ajustes — respuesta del asistente:** El resumen comunica la pregunta, resultados destacados y limitación sintética. La metodología especifica Pandas, Seaborn/Matplotlib, SciPy, filtros y Spearman. La duración usa 7.905 sesiones elegibles; la asociación usa 1.500 perfiles completos y la proxy a siete días usa solo 1.488 perfiles elegibles.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Restricciones, autoverificación, formato de salida |
| Objetivo del prompt | Revisar referencias y formato APA 7 antes de publicar |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) y referencias del informe |

&nbsp;

```
Revisa todas las referencias externas del informe.

Para cada referencia verifica:
- autor real;
- año;
- título;
- URL o DOI;
- formato APA 7;
- correspondencia entre cita y lista.

No inventes fuentes.
Marca una referencia como pendiente si no puedes comprobarla.
Si se cita una IA, usa el nombre del asistente, versión o fecha disponibles
y una URL oficial.
Devuelve una tabla: referencia, estado, cambio necesario.
```

**Verificación y ajustes — respuesta del asistente:** El informe incluye referencias para Kaggle, Pandas, SciPy, Matplotlib, Seaborn, el generador del proyecto y el asistente de IA. El formato es una base APA 7; el aprendiz debe confirmar las fuentes y que la referencia del asistente refleje la herramienta que realmente utilizó, sin atribuirse verificaciones no realizadas.

---

## 9\. Versionamiento y documentación del repositorio

*Usa la IA para redactar el README (descripción, resultados, estructura e instrucciones de ejecución), revisar `requirements.txt` y `.gitignore`, o resolver dudas de Git (ramas, fusiones, etiqueta `v1.0.0`).*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones, autoverificación |
| Objetivo del prompt | Revisar README, requirements, gitignore y el estado del repositorio |
| Evidencia del resultado | [.gitignore](.gitignore), [README.md](README.md) y [requirements.txt](requirements.txt) |

&nbsp;

```
Actúa como responsable técnico de un repositorio de ciencia de datos.

Revisa README, requirements.txt y .gitignore.
Confirma que la documentación describe datos sintéticos.
Comprueba que las dependencias usadas aparecen en requirements.txt.
Verifica que entornos, datos reales y PDF local estén excluidos.
No publiques identificadores, datos privados ni archivos de entorno.
No uses git reset ni git checkout --.
Devuelve una lista de cambios y una lista de comprobaciones.
```

**Verificación y ajustes — respuesta del asistente:** `requirements.txt` contiene Pandas, NumPy, ipykernel, Matplotlib, Seaborn, SciPy y ReportLab, que usa el exportador PDF. Git confirma que el PDF de entrega no está ignorado; la regla de `.gitignore` excluye el PDF local de fundamentos. El estado continúa con cambios locales sin commit.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, formato de salida, restricciones |
| Objetivo del prompt | Redactar una sección clara de ejecución y estructura |
| Evidencia del resultado | [README.md](README.md) |

&nbsp;

```
Usa este esquema:
1. descripción y alcance;
2. fuentes sintéticas;
3. estructura de carpetas;
4. creación del entorno;
5. ejecución del Notebook;
6. ejecución del análisis;
7. pruebas;
8. privacidad y datos reales.

Escribe comandos compatibles con Windows PowerShell.
No uses rutas personales.
No afirmes que los datos sintéticos representan servidores reales.
Responde en Markdown listo para pegar.
```

**Verificación y ajustes — respuesta del asistente:** Las instrucciones del README usan comandos de PowerShell desde la raíz, rutas relativas del repositorio y pasos de entorno, ejecución de análisis y exportación PDF. La ejecución validada en esta revisión usó `.venv-1`; el usuario debe confirmar su propio kernel de VS Code antes de presentar la evidencia.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Autoverificación, contexto estructurado, restricciones |
| Objetivo del prompt | Revisar un flujo seguro de ramas y commits |
| Evidencia del resultado | Estado final de Git del repositorio |

&nbsp;

```
Revisa el flujo Git descrito por el proyecto.

Antes de recomendar comandos:
1. ejecuta o indica qué consultar con git status;
2. identifica cambios sin confirmar;
3. excluye PDF, entornos y datos reales;
4. describe el commit por cambios coherentes;
5. evita reset, checkout destructivo y force push.

Sugiere nombres de rama y mensajes descriptivos solo si correspondan
al trabajo realizado.
No publiques datos privados ni fuerces archivos ignorados.
```

**Verificación y ajustes — respuesta del asistente:** No se creó ni publicó ninguna rama o commit. El repositorio permanece en `feature/ev05-datasets-ampliados`, con cambios locales pendientes. Los commits existentes muestran trailers de coautoría; no se reescribió el historial. La rama `feature/analytical-report` indicada por la guía queda como tarea de Git posterior a la revisión.

---

## 10\. Sustentación

*Usa la IA para estructurar la presentación de 8 a 10 minutos, escoger las visualizaciones clave o practicar con preguntas que podría hacerte el instructor.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, formato de salida, restricciones, refinamiento iterativo |
| Objetivo del prompt | Preparar una presentación breve basada únicamente en resultados comprobables |
| Evidencia del resultado | [reports/analytical_report.md](reports/analytical_report.md) y [reports/figures/](reports/figures/) |

&nbsp;

```
Actúa como instructor de sustentaciones de ciencia de datos.

Diseña una presentación de 8 a 10 minutos con 6 a 8 diapositivas.
Usa solamente estos resultados verificables:
- actividad líder;
- trabajo líder;
- zona líder;
- duración mediana;
- asociación económica-tiempo;
- limitación sintética.

Incluye para cada diapositiva: objetivo, contenido máximo, visual clave y idea oral.
Responde primero con el guion y luego con cinco preguntas difíciles que podría hacer el evaluador.
No agregues cifras que no aparezcan en el informe.
```

**Verificación y ajustes — respuesta del asistente:** Para una exposición de 8–10 minutos puede organizarse en seis partes: problema y alcance sintético; pregunta y fuentes; preparación y filtros; resultados por categorías; duración y asociación económica; limitaciones y recomendaciones. Cifras clave: mediana 112,50 minutos, `police_patrol` 1.024 sesiones, `unemployed` 1.686, `Legion Square` 1.002 y Spearman -0,004. El aprendiz debe ensayar oralmente antes de presentarla.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Few-shot, refinamiento iterativo, formato de salida |
| Objetivo del prompt | Priorizar las visualizaciones clave de la presentación |
| Evidencia del resultado | [reports/figures/](reports/figures/) |

&nbsp;

```
Clasifica estas figuras por relevancia:
- duration_histogram;
- top_activities;
- top_jobs;
- top_zones;
- duration_by_activity;
- economy_vs_playtime;
- player_correlations.

Para cada una indica:
tipo de variable;
pregunta que responde;
una frase de interpretación;
qué limitación debe mencionarse.

Selecciona máximo cuatro figuras para una presentación de 8–10 minutos.
No priorices una figura si no muestra un hallazgo claro.
```

**Verificación y ajustes — respuesta del asistente:** Para la presentación priorizaría las barras de actividad, trabajo y zona, el histograma de duración y la dispersión economía-tiempo. Si el tiempo es corto, las tres barras pueden resumirse en una sola diapositiva; la dispersión permite explicar que rho = -0,004 no respalda una asociación monotónica apreciable. Todas las figuras muestran datos sintéticos.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, generación de alternativas |
| Objetivo del prompt | Ensayar preguntas difíciles del evaluador |
| Evidencia del resultado | Respuestas ensayadas en preparación personal |

&nbsp;

```
Actúa como evaluador exigente de un proyecto de ciencia de datos.

Formula diez preguntas sobre:
- procedencia sintética;
- calidad y limpieza;
- elección de gráficos;
- interpretación de correlación;
- uso de proxies;
- privacidad;
- reproducibilidad;
- limitaciones.

Para cada pregunta proporciona una respuesta modelo de dos a tres líneas.
Exige explicación de cada cifra y de cada línea relevante.
No aceptes respuestas que presenten datos sintéticos como reales.
```

**Verificación y ajustes — respuesta del asistente:** Preguntas probables del evaluador: ¿por qué los datos son sintéticos?, ¿qué significa que queden 7.905 sesiones?, ¿por qué Spearman?, ¿qué limitación tiene `repeat_7d_proxy`?, ¿por qué las barras no miden concurrencia? Las respuestas deben explicar, respectivamente, procedencia simulada; filtros de jugador, fecha y duración; asociación monotónica descriptiva; proxy no validada de retención; y conteos de sesiones sin marcas simultáneas. El aprendiz debe practicar sus respuestas.

---

## 11\. Depuración y corrección de errores

*Registra aquí los prompts con los que resolviste errores de ejecución o resultados incorrectos. Incluye el mensaje de error y el código afectado dentro del prompt.*

**Prompt 1:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Rol, contexto estructurado, delimitadores, restricciones, encadenamiento |
| Objetivo del prompt | Diagnosticar un error sin borrar datos ni proponer cambios a ciegas |
| Evidencia del resultado | [scripts/analizar_fivem.py](scripts/analizar_fivem.py) |

&nbsp;

```
Eres un ingeniero Python senior.

Síntoma:
`KeyError: sessions_clean.csv no contiene duration_minutes`

Código afectado:
"""
duration = pd.to_numeric(sessions["duration_minutes"], errors="coerce").dropna()
"""

Explica la causa probable consultando el encabezado real de `sessions_clean.csv`.
Propón el cambio mínimo.
Indica cómo verificarlo con una ejecución.
No borres archivos ni uses soluciones alternativas basadas en suposiciones.
```

**Verificación y ajustes — respuesta del asistente:** El CSV contiene la columna `duration_min`, no `duration_minutes`. El análisis actual usa el nombre real y filtra jugador existente, conexión válida y duración de 1–720 minutos. La ejecución comprobada generó el informe y siete figuras; quedaron 7.905 sesiones elegibles. El error escrito en el prompt describe el caso de ejemplo y no se afirma como un registro histórico de ejecución.

**Prompt 2:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Contexto estructurado, delimitadores, restricciones |
| Objetivo del prompt | Diagnosticar estadísticas con valores fuera del rango válido |
| Evidencia del resultado | [scripts/analizar_fivem.py](scripts/analizar_fivem.py) y [reports/analytical_report.md](reports/analytical_report.md) |

&nbsp;

```
Síntoma: las estadísticas de duration_min incluyen mínimo negativo y máximo superior a 720.

Código problemático:
"""
duration = pd.to_numeric(sessions["duration_min"], errors="coerce").dropna()
"""

Explica cómo el rango válido debe aplicarse a los datos elegibles.
Propón el filtro mínimo:
duration_min >= 1 y <= 720,
player_id existente y connect_time válido.

No elimines filas del CSV fuente.
Indica cómo ejecutar y comparar el nuevo número de observaciones.
No asumas que 720 es un límite real fuera de esta simulación.
```

**Verificación y ajustes — respuesta del asistente:** El filtro de duración se aplica a una copia analítica después de seleccionar jugadores conocidos y fechas de conexión válidas; no elimina filas de `sessions_clean.csv`. El reporte coincide con 7.905 sesiones elegibles, mínimo 6,50 y máximo 720 minutos.

**Prompt 3:**

| Campo | Registro |
| :---- | :---- |
| Herramienta y versión | Ejemplo: Copilot SDK en VS Code |
| Técnica(s) de prompting | Refinamiento iterativo, autoverificación, formato de salida |
| Objetivo del prompt | Revisar errores de ejecución después de cada corrección |
| Evidencia del resultado | Ejecución de [scripts/analizar_fivem.py](scripts/analizar_fivem.py) |

&nbsp;

```
Después de aplicar una corrección:
1. ejecuta el script completo;
2. registra el comando usado;
3. captura el primer error si aparece;
4. compara el error anterior con el nuevo;
5. verifica conteos, figuras y texto generado;
6. vuelve a ejecutar las pruebas.

No declares que se corrigió sin una ejecución exitosa.
No borres archivos para ocultar un error.
Responde con una lista: error, causa, cambio, prueba y estado.
```

**Verificación y ajustes — respuesta del asistente:** En esta revisión se ejecutaron correctamente `scripts/analizar_fivem.py` y el exportador PDF; el notebook se ejecutó completo, se generaron siete figuras y las cuatro pruebas existentes pasaron. También se corrigió el denominador de la proxy a siete días: 1.488 perfiles elegibles y 96,5%. No se crearon commits ni se publicó el repositorio.

---

## 12\. Resumen y reflexión sobre el uso de la IA

### 12.1 Técnicas usadas por apartado

La matriz siguiente clasifica las técnicas incluidas en los **modelos ficticios** anteriores; no demuestra que el aprendiz las haya aplicado. Sustitúyela por las técnicas que realmente utilizaste antes de entregar la evidencia.

| Apartado | Zero-shot | Few-shot | Rol | Contexto | Formato | Delimitadores | Restricciones | Paso a paso | Encadenamiento | Iterativo | Autoverificación | Alternativas |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1\. Planteamiento |  |  | X | X | X |  | X |  | X | X | X |  |
| 2\. Diccionario de datos |  |  |  | X | X | X | X |  |  | X | X |  |
| 3\. Carga y validación |  |  |  | X | X | X | X |  | X | X | X |  |
| 4\. Análisis univariado | X |  |  | X | X | X | X |  | X | X | X |  |
| 5\. Análisis bivariado | X |  |  | X | X | X | X |  | X | X | X |  |
| 6\. Visualización | X |  |  | X | X | X | X |  | X | X | X | X |
| 7\. Hallazgos |  |  | X | X | X | X | X |  | X | X | X |  |
| 8\. Informe |  |  | X | X | X | X | X |  | X | X | X |  |
| 9\. Repositorio |  |  |  | X | X | X | X |  | X | X | X |  |
| 10\. Sustentación |  |  | X | X | X |  | X |  | X | X | X |  |
| 11\. Depuración |  |  | X | X | X | X | X |  | X | X | X |  |

### 12.2 Errores de la IA que detectaste

Los casos de esta tabla son ejemplos hipotéticos, no errores observados en conversaciones reales.

| Apartado | Qué respondió mal la IA | Cómo lo detectaste | Cómo lo corregiste |
| :---- | :---- | :---- | :---- |
| Carga y validación (ejemplo) | Un modelo ficticio podría sugerir `duration_minutes`, pero el CSV real usa `duration_min`. | Revisar el encabezado de `sessions_clean.csv` y ejecutar el script. | Cambiar el nombre de la columna y agregar validación del rango. |
| Informe analítico (ejemplo) | Un modelo ficticio podría publicar cifras negativas o mayores que 720 minutos. | Contrastar las estadísticas con las reglas de elegibilidad del Notebook. | Filtrar por jugador válido, fecha interpretable y duración entre 1 y 720 minutos. |

### 12.3 Reflexión final

Los siguientes textos son ejemplos de reflexión, no experiencias personales verificadas. Reescríbelos con tu experiencia antes de entregar:

1. **Ejemplo:** la IA puede apoyar documentación, visualización y depuración si se le entregan límites explícitos y se verifica su resultado.
2. **Ejemplo:** el contexto estructurado, las restricciones y el formato de salida pueden ayudar a evitar afirmaciones que excedan los datos.
3. **Ejemplo:** se pueden describir decisiones como conservar la procedencia sintética, aplicar reglas de elegibilidad y presentar correlaciones como asociaciones descriptivas.
4. **Ejemplo:** una reflexión puede explicar cómo se delimitaron las entradas y se comprobaron cifras y archivos antes de aceptar una respuesta.

### 12.4 Conversaciones completas (opcional)

| Apartado | Enlace o archivo |
| :---- | :---- |
| Esta versión | Solo contiene modelos ficticios; no registra conversaciones reales. |

### 12.5 Declaración de uso responsable

**Borrador para completar personalmente antes de entregar:** confirma que los prompts literales registrados corresponden a conversaciones reales; que no compartiste datos personales, sensibles o restringidos; y que revisaste el código, las cifras, las fuentes y las conclusiones. No firmes esta declaración mientras la bitácora conserve modelos ficticios como si fueran evidencia real.

**Nombre del aprendiz:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Fecha:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

> En las referencias del informe, cita en APA 7.ª el asistente y el modelo realmente utilizados. Si la interfaz no indica el modelo, no lo inventes: señala que no se especifica y reemplaza cualquier ejemplo por la referencia que corresponda a tu uso real.