# Kansei Mathematics & Differential Assessment (感性工学の数学的評価)

## 1. Espacio Semántico y Escala Diferencial Semántica (SD)
El **Espacio Semántico** cuantifica la percepción afectiva del usuario mediante escalas análogas visuales o bipolares Diferenciales Semánticas (SD) normalizadas en el rango $[0, 100]$.

### Matriz de Evaluación Emocional
Para un conjunto de $M$ palabras Kansei ($KW_k$) y un conjunto de $N$ prototipos o componentes de interfaz ($P_i$):

$$E = \begin{bmatrix}
e_{1,1} & e_{1,2} & \dots & e_{1,M} \\
e_{2,1} & e_{2,2} & \dots & e_{2,M} \\
\vdots & \vdots & \ddots & \vdots \\
e_{N,1} & e_{N,2} & \dots & e_{N,M}
\end{bmatrix}$$

Donde $e_{i,k} \in [0, 100]$ representa la puntuación asignada al prototipo $i$ frente a la palabra Kansei $k$.

---

## 2. Cálculo de Desviación y Error Medio Absoluto (MAE)
Para medir la discrepancia entre el perfil de diseño objetivo ($H_k$, target deseado) y la percepción simulada o evaluada de la UI ($A_{i,k}$, la evaluación $i$ de $N$), se utiliza el Error Medio Absoluto (*Mean Absolute Error*):

$$MAE_k = \frac{1}{N} \sum_{i=1}^{N} |H_k - A_{i,k}|$$

### Umbrales de Calibración (*Gap Analysis*)
- **$MAE \le 10$**: Alineación perceptual óptima. No se requieren ajustes técnicos adicionales.
- **$10 < MAE \le 20$**: Desviación moderada. Requiere refinamiento en microinteracciones o contraste tipográfico.
- **$MAE > 20$**: Brecha perceptual crítica (*Kansei Gap*). Se debe reestructurar el Espacio de Propiedades (modificar padding *Ma*, curva Bézier o esquema de color).

`scripts/evaluate_kansei_matrix.py` calcula $MAE_k$ por palabra Kansei y clasifica cada una con estos umbrales.

---

## 3. Clasificación de Descriptores por Certeza Perceptual
Los modelos de lenguaje y visión por computadora muestran variaciones sistemáticas de precisión según la naturaleza del descriptor Kansei:

1. **Descriptores Sensoriales / Anclados Visualmente** (*Ergonomic, Sleek, Sturdy, Organic*):
   - **Comportamiento**: Presentan el **MAE más bajo (4.4 – 7.0)**.
   - **Mapeo**: Poseen un correlato matemático directo con curvaturas geométricamente visibles, densidad de cuadrícula y textura superficial.
2. **Descriptores Simbólicos / Afectivos** (*Futuristic, Trustworthy, Cheerful*):
   - **Comportamiento**: Muestran un **MAE más elevado (9.5 – 17.1)** debido a la variabilidad de interpretación cultural y subjetividad individual.
   - **Mapeo**: Requieren calibración de contexto mediante reglas estrictas de jerarquía visual, opacidad y ritmo temporal.
