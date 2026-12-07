# Evaluación y matemática Kansei

Referencia de la skill `kansei-software-design` para el paso 7 (validación) y para la síntesis cuantitativa cuando hay datos de personas.

## 1. Matriz de evaluación

Para M palabras Kansei y N variantes de diseño, cada evaluador puntúa cada variante en cada par bipolar. El promedio entre evaluadores forma la matriz [Osgood et al., 1957; Schütte et al., 2004]:

$$E = \begin{bmatrix}
e_{1,1} & \dots & e_{1,M} \\
\vdots & \ddots & \vdots \\
e_{N,1} & \dots & e_{N,M}
\end{bmatrix}$$

donde $e_{i,k}$ es el puntaje medio de la variante $i$ en la palabra Kansei $k$, en escala de 7 puntos por defecto (ver `kansei_methodology.md`, sección 6).

## 2. Diferencia con el perfil objetivo

Para cada palabra Kansei $k$ con objetivo $H_k$ y puntajes individuales $A_{j,k}$ de $n$ evaluadores:

- **Desvío de la media:** $\bar{A}_k - H_k$. El signo indica hacia qué polo se pasó el diseño.
- **Error absoluto medio:** $MAE_k = \frac{1}{n}\sum_{j=1}^{n} |H_k - A_{j,k}|$. Mide cuánto se aleja cada persona del objetivo, en promedio. Con mucha dispersión entre personas, el MAE puede ser alto aunque la media coincida con el objetivo.
- **Desviación estándar** de los puntajes: cuánto acuerdo hay entre evaluadores.

**No hay umbrales normativos de MAE** en la literatura Kansei (ver `kansei_methodology.md`, sección 8). Para decidir si una diferencia es real, usar las pruebas de la sección 4, no un corte fijo.

## 3. Síntesis cuantitativa: Teoría de Cuantificación Tipo I (QT1)

QT1 [Hayashi, 1950] es la técnica estándar de la Ingeniería Kansei para vincular propiedades de diseño **categóricas** con puntajes Kansei **continuos** [Nagamachi y Lokman, 2010; Schütte et al., 2004]. Es una regresión lineal múltiple sobre variables ficticias (*dummy*):

$$\hat{y} = \bar{y} + \sum_{i=1}^{I} \sum_{c=1}^{C_i} a_{ic}\, \delta_{ic}$$

- $i$ recorre los **ítems** de diseño (por ejemplo: radio de borde, familia tipográfica, saturación del acento).
- $c$ recorre las **categorías** de cada ítem (por ejemplo: radio 0 px, 8 px o 20 px).
- $\delta_{ic} = 1$ si la variante tiene la categoría $c$ del ítem $i$, y 0 si no.
- $a_{ic}$ es el **puntaje de categoría**: cuánto suma o resta esa categoría al puntaje Kansei, centrado para que su media ponderada dentro de cada ítem sea 0.

Resultados que se leen:
- **Puntajes de categoría:** qué variante de cada propiedad empuja la emoción hacia cada polo.
- **Rango** de cada ítem (máximo − mínimo de sus puntajes): cuánto influye esa propiedad.
- **Coeficiente de correlación parcial** de cada ítem: su influencia descontando los demás ítems.
- **Coeficiente de correlación múltiple** $R$ y $R^2$: qué parte de la variación de la emoción explican las propiedades.

**Requisito:** más variantes evaluadas que parámetros del modelo (1 + Σ(categorías − 1)). Con pocas variantes, QT1 no es confiable: diseñar las variantes cruzando categorías (por ejemplo, con un diseño ortogonal) [Schütte, 2005].

## 4. Validación estadística

[Schütte, 2005; Schütte et al., 2004]

- **Comparar variantes** en una palabra Kansei: ANOVA de un factor si los datos son aproximadamente normales; si no, o con escala ordinal de 7 puntos y pocos evaluadores, la prueba no paramétrica de **Kruskal-Wallis**.
- **Con dos variantes:** prueba t o Mann-Whitney (o sus versiones pareadas si las mismas personas evalúan ambas).
- **Tamaño de muestra:** como referencia, el estudio KansAI usó 71 personas para calibrar y 30 para validar [Åkerskog et al., 2026]. Para un estudio exploratorio de interfaz, 20 o más evaluadores por variante es un mínimo razonable [Heurística].

## 5. Scripts

### `scripts/evaluate_kansei_matrix.py` — comparar variantes contra el objetivo

```bash
python scripts/evaluate_kansei_matrix.py ratings.json
python scripts/evaluate_kansei_matrix.py ratings.json --thresholds 1 2   # bandas propias, en puntos de la escala
python scripts/evaluate_kansei_matrix.py ratings.json --plot radar.png   # requiere matplotlib
```

Entrada (`examples/sample_ratings.json`): `scale`, `pairs`, `target` y, por variante, una lista de puntajes por evaluador. Salida: media, desviación estándar, desvío y MAE por palabra; MAE global, distancia euclidiana y correlación de Pearson con el objetivo; variantes ordenadas por MAE.

### `scripts/qt1_synthesis.py` — QT1

```bash
python scripts/qt1_synthesis.py data.json
python scripts/qt1_synthesis.py data.json --json
```

Entrada (`examples/sample_qt1.json`): `items` (ítems de diseño y sus categorías), `samples` (cada variante con su categoría por ítem) y `ratings` (puntaje medio de cada variante por palabra Kansei). Salida por palabra Kansei: puntajes de categoría, rango, correlación parcial por ítem, R y R².
