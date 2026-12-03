# GA1-220501094-01-AA1-EV08 — Reconocimiento de Tipos de Variables y Tipos de Gráficas para visualización de datos

**Institución:** Servicio Nacional de Aprendizaje (SENA)\
**Programa:** Tecnólogo en Análisis y Desarrollo de Software (GA1-220501094-01-AA1)\
**Evidencia:** GA1-220501094-01-AA1-EV08\
**Aprendiz:** David Alejandro Orozco Henao\
**Fecha:** 26 de noviembre de 2026\

---

## 1. Tipos de variables estadísticas

### 1.1 Definición de variable estadística

Una variable estadística es cualquier característica, atributo o magnitud que puede asumir distintos valores entre los elementos de una población o una muestra, y que se observa, mide o registra dentro de un estudio (American Psychological Association, 2020; Freedman et al., 2007). Su valor varía de un individuo, objeto o suceso a otro, por lo que constituye la unidad básica de análisis en estadística y en ciencia de datos.

### 1.2 Clasificación general: variables cuantitativas y cualitativas

Las variables se clasifican, en primer término, en dos grupos principales:

**Variables cualitativas (categóricas).** Expresan cualidades, atributos o categorías. Sus valores son etiquetas no numéricas, o bien números que funcionan únicamente como identificadores sin significado cuantitativo (Khan Academy, n.d.). Se subdividen en:
- *Nominal:* categorías sin orden jerárquico.
- *Ordinal:* categorías con orden jerárquico, pero sin distancia numérica fija entre niveles.
- *Binaria o dicotómica:* exactamente dos categorías mutuamente excluyentes.

**Variables cuantitativas (numéricas).** Expresan cantidades medidas o contadas mediante números, por lo que admiten operaciones aritméticas y procedimientos estadísticos (Freedman et al., 2007). Se subdividen en:
- *Discreta:* valores numéricos contables, generalmente enteros y finitos.
- *Continua:* cualquier valor dentro de un intervalo, incluidos los decimales, obtenidos mediante medición.

### 1.3 Ejemplo práctico con datos reales

El siguiente conjunto de datos corresponde a un extracto de pedidos de una plataforma de comercio electrónico.

**Tabla 1**

*Clasificación de variables en un dataset de pedidos de comercio electrónico*

| Variable | Tipo | Subtipo | Justificación |
|:---|:---|:---|:---|
| `city` | Cualitativa | Nominal | Nombre de ciudad sin orden jerárquico inherente. |
| `satisfaction_level` | Cualitativa | Ordinal | Niveles ordenados: Bajo, Medio, Alto. |
| `is_returned` | Cualitativa | Binaria / dicotómica | Dos valores mutuamente excluyentes: Sí o No. |
| `quantity` | Cuantitativa | Discreta | Cantidad entera de unidades por pedido. |
| `unit_price` | Cuantitativa | Continua | Precio medido con valores decimales. |

Nota. Las variables identificadoras (por ejemplo, `order_id`) se tratan como nominales únicamente para etiquetar registros; no se analizan como datos cuantitativos (The pandas development team, 2024).

## 2. Tabla de clasificación de tipos de variables

**Tabla 2**

*Clasificación de tipos y subtipos de variables estadísticas*

| Tipo de variable | Subtipo | Descripción | Ejemplo |
|:---|:---|:---|:---|
| Cualitativa | Nominal | Categorías sin orden jerárquico ni valor numérico. | Ciudad del cliente: Bogotá, Medellín, Cali. |
| Cualitativa | Ordinal | Categorías con orden jerárquico, sin distancia numérica fija entre niveles. | Nivel de satisfacción: Bajo, Medio, Alto. |
| Cualitativa | Binaria / dicotómica | Dos categorías mutuamente excluyentes. | ¿Producto devuelto?: Sí / No. |
| Cuantitativa | Discreta | Valores numéricos contables, generalmente enteros. | Cantidad de unidades por pedido: 1, 2, 3. |
| Cuantitativa | Continua | Cualquier valor dentro de un intervalo, con decimales. | Precio unitario: 15.990,50. |

Nota. La clasificación determina qué procedimientos estadísticos y qué tipos de gráfica son adecuados para cada variable (Freedman et al., 2007; Khan Academy, n.d.).

---

## 3. Identificación de tipos de gráficas estadísticas

### 3.1 Gráfico de barras

a) **Tipo de variable o información.** Variables cualitativas (nominal u ordinal) o conteos de variables discretas; compara frecuencias o magnitudes por categoría (Khan Academy, n.d.).\
b) **Cuándo es recomendable usarla.** Cuando se desea comparar categorías discretas, especialmente si el número de categorías es moderado y se busca resaltar diferencias entre ellas.\
c) **Cuándo se debe evitar su uso.** Cuando hay demasiadas categorías (más de 10 o 12), cuando se evalúan tendencias temporales continuas o cuando las diferencias entre categorías son mínimas.

### 3.2 Gráfico circular o de pastel

a) **Tipo de variable o información.** Variable cualitativa nominal; muestra proporciones o porcentajes de partes que conforman un todo (100 %).\
b) **Cuándo es recomendable usarla.** Cuando existen pocas categorías (entre 3 y 6) y el propósito es comunicar la participación relativa de cada categoría sobre el total.\
c) **Cuándo se debe evitar su uso.** Cuando hay muchas categorías, cuando los tamaños de las rebanadas son similares (dificulta la comparación precisa), cuando las partes no suman el 100 % o cuando se requieren juicios cuantitativos exactos.

### 3.3 Gráfico de líneas

a) **Tipo de variable o información.** Variables cuantitativas (continuas o discretas con muchos valores) representadas sobre una variable ordinal o de tiempo; muestra la evolución de un valor a lo largo de una secuencia ordenada.\
b) **Cuándo es recomendable usarla.** Cuando se desea visualizar tendencias, variaciones o patrones temporales, y comparar varias series de datos en un mismo plano.\
c) **Cuándo se debe evitar su uso.** Cuando la variable del eje horizontal es categórica nominal (sin orden), cuando hay demasiadas series que se solapan y dificultan la lectura, o cuando los datos no presentan una secuencia significativa.

### 3.4 Histograma

a) **Tipo de variable o información.** Variable cuantitativa continua (o discreta con amplio rango de valores); muestra la distribución de frecuencias de una única variable numérica.\
b) **Cuándo es recomendable usarla.** Cuando se desea analizar la forma de la distribución (simetría, sesgo, modalidad) y detectar concentración de valores en intervalos.\
c) **Cuándo se debe evitar su uso.** Con variables categóricas, con muestras muy pequeñas donde las barras resultan inestables, o cuando se requiere comparar la distribución entre varias categorías (en ese caso, conviene un diagrama de caja y bigotes).

### 3.5 Gráfico de dispersión (scatter plot)

a) **Tipo de variable o información.** Dos variables cuantitativas; evalúa la relación, asociación o correlación entre dos variables numéricas.\
b) **Cuándo es recomendable usarla.** Cuando se explora si existe relación lineal o no lineal entre dos variables continuas, y para identificar valores atípicos o agrupaciones naturales.\
c) **Cuándo se debe evitar su uso.** Cuando una o ambas variables son categóricas, cuando la nube de puntos no muestra patrón alguno (sin líneas de tendencia pierde utilidad interpretativa) o con muestras excesivamente grandes que generan superposición de puntos.

### 3.6 Diagrama de caja y bigotes (boxplot)

a) **Tipo de variable o información.** Variable cuantitativa continua (o discreta), generalmente comparada entre categorías cualitativas; resume la distribución mediante mediana, cuartiles y valores atípicos.\
b) **Cuándo es recomendable usarla.** Cuando se desea comparar la distribución de una variable numérica entre varios grupos, identificar la dispersión y detectar valores atípicos de forma visual.\
c) **Cuándo se debe evitar su uso.** Con muy pocos datos por grupo (los cuartiles pierden fiabilidad) o cuando se requiere observar la forma detallada de la distribución, caso en el que es preferible un histograma.

### 3.7 Mapa de calor (heatmap) — complementario

a) **Tipo de variable o información.** Múltiples variables cuantitativas, generalmente en forma de matriz de correlación; muestra la intensidad de la relación entre variables mediante colores.\
b) **Cuándo es recomendable usarla.** Cuando se analizan simultáneamente muchas variables numéricas y se busca identificar rápidamente correlaciones fuertes o débiles.\
c) **Cuándo se debe evitar su uso.** Con variables categóricas sin orden, con pocos datos o cuando el lector no está familiarizado con la interpretación de escalas de color.

---

## 4. Tabla de relación entre variables y gráficas

**Tabla 3**

*Relación entre tipos de variables estadísticas y gráficas recomendadas*

| Tipo de variable | Gráfico recomendado | Cuándo utilizarlo | Cuándo evitarlo |
|:---|:---|:---|:---|
| Cualitativa nominal | Gráfico de barras | Cuando se desea comparar categorías. | Cuando hay demasiadas categorías. |
| Cualitativa ordinal | Gráfico de barras ordenado | Cuando se preserva y comunica el orden de los niveles. | Cuando el orden no aporta información relevante. |
| Cualitativa binaria / dicotómica | Gráfico de barras o gráfico circular | Cuando se compara la proporción entre dos categorías. | Cuando se requieren comparaciones con múltiples grupos o variables adicionales. |
| Cuantitativa discreta | Histograma o gráfico de barras | Cuando se analiza la frecuencia de valores enteros con rango reducido. | Cuando el rango de valores es muy amplio o la variable es continua. |
| Cuantitativa continua | Histograma o diagrama de caja y bigotes | Cuando se examina la distribución de una variable numérica. | Cuando los datos son categóricos. |
| Dos variables cuantitativas | Gráfico de dispersión | Cuando se explora la correlación o asociación entre dos variables numéricas. | Cuando existe una variable categórica o no se observa patrón lineal. |
| Cualitativa vs. cuantitativa | Diagrama de caja y bigotes o barras agrupadas | Cuando se compara una variable numérica entre categorías. | Cuando hay demasiadas categorías o subgrupos que dificultan la lectura. |

Nota. La selección de la gráfica depende del tipo de variable y del objetivo del análisis; una gráfica inadecuada puede inducir a interpretaciones erróneas de los datos (Waskom, 2021; Hunter, 2007).

---

## Referencias

American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000

Freedman, D., Pisani, R., & Purves, R. (2007). *Statistics* (4th ed.). W. W. Norton & Company.

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

Khan Academy. (n.d.). Estadística y probabilidad. https://www.khanacademy.org/math/estadistica-probabilidad

McKinney, W. (2010). Data structures for statistical computing in Python. In S. van der Walt & J. Millman (Eds.), *Proceedings of the 9th Python in Science Conference* (pp. 51–56).

The pandas development team. (2024). *pandas: powerful Python data analysis toolkit*. https://pandas.pydata.org/

Plotly Technologies Inc. (n.d.). *Plotly.py documentation*. https://plotly.com/python/

Waskom, M. (2021). seaborn: statistical data visualization. *Journal of Open Source Software, 6*(60), 3021. https://doi.org/10.21105/joss.03021