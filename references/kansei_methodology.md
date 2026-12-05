# Metodología de Ingeniería Kansei

Referencia de la skill `kansei-software-design`. Todo lo que figura acá tiene fuente. Lo que no la tiene está en `emotion_to_property.md`, marcado como heurística.

## 1. Definición

La Ingeniería Kansei es una tecnología de desarrollo de productos orientada al consumidor que traduce sentimientos, impresiones y necesidades no expresadas del usuario a parámetros físicos y especificaciones de diseño. La creó Mitsuo Nagamachi en la Universidad de Hiroshima en la década de 1970; Simon Schütte la adaptó al contexto industrial europeo en la Universidad de Linköping [Nagamachi, 1995; Nagamachi, 2002; Schütte, 2005].

*Kansei* (感性) designa la impresión afectiva y sensorial que una persona forma frente a un producto. Las palabras con que la gente expresa esas impresiones se llaman **palabras Kansei** [Lokman, 2010].

---

## 2. Modelo de Nagamachi (cinco fases)

Formalizado por Nagamachi en publicaciones de 1999, 2001 y 2003, y sintetizado con Anitawati Mohd Lokman [Nagamachi y Lokman, 2010]:

1. **Decisión del dominio:** tipo de producto, segmento de mercado y público.
2. **Dimensión Kansei:** recolección masiva de palabras Kansei (revistas, entrevistas, literatura técnica, paneles de expertos) y reducción con análisis factorial, para hallar las dimensiones psicológicas subyacentes, y con análisis de coeficientes de correlación.
3. **Dimensión de diseño del producto:** identificación y sistematización de los atributos físicos, geométricos, cromáticos y materiales.
4. **Síntesis:** descubrimiento y cuantificación de las relaciones entre palabras Kansei y atributos de diseño.
5. **Validación del concepto:** evaluación de prototipos o simulaciones con usuarios reales para confirmar que el producto evoca la respuesta prevista.

---

## 3. Modelo de Schütte (cinco fases)

[Schütte et al., 2004; Schütte, 2005]

1. **Elección del dominio:** sector, mercado objetivo y conjunto de productos representativos que forman el espacio de muestras.
2. **Espacio semántico:** recolección del universo de términos afectivos del dominio y reducción con análisis factorial o análisis de componentes principales (PCA), hasta quedarse con las palabras Kansei rectoras.
3. **Espacio de propiedades:** desglose de los atributos del producto, distinguiendo los parámetros fijos de plataforma de los parámetros de diseño que pueden variar.
4. **Síntesis:** vínculo matemático entre los puntajes del espacio semántico y los elementos del espacio de propiedades.
5. **Construcción y validación del modelo:** formulación del modelo predictivo y validación estadística (medias, diferencias significativas con ANOVA o con la prueba no paramétrica de Kruskal-Wallis) y prueba del prototipo con consumidores.

### Comparación

| Dimensión | Nagamachi | Schütte |
| :--- | :--- | :--- |
| Origen | Japón, década de 1970; desarrollo ergonómico y psicométrico original | Europa, década de 2000; integración en procesos industriales occidentales |
| Etapas | Dominio → dimensión Kansei → dimensión de diseño → síntesis → validación | Dominio → espacio semántico → espacio de propiedades → síntesis → modelo y validación |
| Técnicas de síntesis | Método KJ (Tipo I), QT1, redes neuronales, lógica difusa, conjuntos aproximados, algoritmos genéticos | QT1, mínimos cuadrados parciales (PLS), aprendizaje automático, ANOVA, Kruskal-Wallis |

---

## 4. Tipos de Ingeniería Kansei y técnicas de síntesis

[Nagamachi y Lokman, 2010]

- **Tipo I — Clasificación por categorías:** técnicas cualitativas y deductivas (método KJ, diagramas de afinidad). Un equipo de expertos desglosa en árbol un concepto central (nivel cero) hasta atributos físicos concretos, sin requerir inicialmente modelos matemáticos.
- **Ingeniería Kansei cuantitativa:** cuestionarios de diferencial semántico procesados con la **Teoría de Cuantificación Tipo I de Hayashi (QT1)**, regresión múltiple, análisis conjunto y análisis factorial. QT1 asigna **puntajes de categoría** a los elementos de diseño para predecir el puntaje continuo de cada palabra Kansei.
- **Sistemas computacionales (tipos II en adelante):** sistemas expertos Kansei (KES, Tipo II), modelado inteligente (Tipo III), KES híbrido (Tipo IV) y variantes posteriores, como la Ingeniería Kansei con conjuntos aproximados. La síntesis usa motores de inferencia, sistemas expertos, lógica difusa, **conjuntos aproximados** (*rough sets*), redes neuronales con retropropagación y algoritmos genéticos.

> Nota de traducción: *rough sets* se traduce como **conjuntos aproximados** (también "conjuntos rugosos"). No es "conjuntos rusos".

---

## 5. Sin datos de usuarios: Tipo I

Cuando un proyecto empieza sin datos empíricos de usuarios, la tipología aplicable es la **Tipo I, clasificación por categorías** [Nagamachi y Lokman, 2010]. Funciona como un desglose de arriba hacia abajo:

1. **Concepto de nivel cero:** un concepto estratégico abstracto o propuesta de valor para el producto.
2. **Descomposición jerárquica:** un equipo multidisciplinario lo desglosa en subconceptos de primer, segundo y n-ésimo nivel.
3. **Mapeo a atributos físicos:** las ramas finales se traducen a especificaciones concretas.

Sin datos de consumidores, los especialistas se apoyan en su experiencia, su criterio profesional y herramientas cualitativas como el método KJ o los diagramas de afinidad. Por eso, en esta skill el resultado del Tipo I se entrega siempre como **hipótesis a validar**.

### Caso: Mazda MX-5 (Eunos Roadster)

Desarrollo impulsado por Kenichi Yamamoto (Mazda) con supervisión metodológica de Nagamachi, en la década de 1980 [Nagamachi y Lokman, 2010]:

- **Nivel cero:** "conductor y máquina como uno" (*Jinba Ittai*, la unidad entre jinete y caballo).
- **Subconceptos:** sensación de ajuste (*tight feeling*), sensación directa, sensación de velocidad, comunicación.
- **Traducción física:** la sensación de ajuste se llevó a un deportivo estrictamente biplaza, de 3,98 m de largo y 1,6 m de ancho, con parámetros específicos de la palanca de cambios y del sonido del escape.

---

## 6. Escalas de medición

[Schütte et al., 2004; Schütte y Eklund, 2005; Schütte, 2007; Åkerskog et al., 2026; Sun, Schmidt y Henry, 2024]

| Escala | Uso | Ventajas | Limitaciones |
| :--- | :--- | :--- | :--- |
| **5 puntos** (diferencial semántico clásico) | Estudios japoneses clásicos [Nagamachi, 1995] | Rápida de responder | Resolución limitada; compresión de datos y problemas de validez en poblaciones occidentales [Schütte et al., 2004] |
| **7 puntos** | Validada para Europa [Schütte y Eklund, 2005; Schütte, 2007], basada en la descripción semántica ambiental de Küller (1975) | Discrimina matices finos; alta consistencia y reproducibilidad | Datos ordinales: las pruebas paramétricas requieren verificar supuestos |
| **0–100 continua** (escala visual analógica, deslizador) | Herramientas digitales como KESo y KansAI [Schütte, 2007; Åkerskog et al., 2026] | Máxima resolución; facilita regresión, MAE y entrenamiento de modelos | Si el error de medición crece con la cantidad de opciones, la confiabilidad cae; las escalas de 4 a 7 opciones tienen mejores propiedades psicométricas [Sun, Schmidt y Henry, 2024] |

**Decisión de la skill:** escala de **7 puntos** por defecto. La 0–100 se acepta si el usuario la pide o si los datos ya vienen así, con la advertencia de la tabla.

---

## 7. IA como evaluador simulado: el estudio KansAI

**Cita:** Åkerskog, S., Frostell, L., Valverde, N., Schütte, S. y Marco-Almagro, L. (2026). *Simulating perception: Exploring an AI-assisted approach to Kansei engineering in emotional product design.* KEER 2026, 11th International Conference on Kansei Engineering and Emotion Research, Eugene, Oregón (EE. UU.), 11–12 de agosto de 2026. Universidad de Linköping, Logitech Europe SA y Universitat Politècnica de Catalunya.

**Qué midió:** con qué precisión un modelo de lenguaje multimodal (la API de Claude, dentro de la herramienta web KansAI) simula las evaluaciones emocionales humanas de imágenes de productos, en escala 0–100.
- **Estímulos:** 14 imágenes de ratones de computadora Logitech (9 de calibración, evaluadas por 71 personas; 5 de validación, evaluadas por 30).
- **Palabras Kansei:** ergonómico, robusto, estilizado, orgánico, premium, rápido, alegre, confiable, agarrable, futurista.

**Resultados (MAE en escala 0–100):**
- V1 sin calibración: 14,15 · V2 con perfiles demográficos: 13,27 · V3a calibrada con medias humanas: 9,95 · V4 calibrada con medias y pocos ejemplos individuales: 8,34.
- En V4, descriptores sensoriales directos (ergonómico, robusto, estilizado): MAE entre 4,46 y 5,55. Descriptores simbólicos (alegre, confiable, futurista): MAE entre 9,59 y 17,14.
- El modelo **no reprodujo la variabilidad entre personas**: sus respuestas se agruparon alrededor de la media del grupo.

**Cómo lo usa la skill:**
- Una estimación de la IA sirve como chequeo rápido en la ideación, nunca como medición.
- Los descriptores simbólicos se tratan con menor confianza y se priorizan en la validación con personas.
- Estos MAE son resultados de **un experimento con ratones de computadora**: no son umbrales universales.

---

## 8. Umbrales de error

**En la literatura de Ingeniería Kansei no existen fuentes que fijen umbrales de MAE (≤ 10, 10–20, > 20) como norma.** El MAE es un indicador continuo de discrepancia en modelos de regresión, `MAE = (1/n) Σ |yᵢ − ŷᵢ|`, sin tramos de validez establecidos [síntesis del corpus de la skill, 2026].

**Decisión de la skill:** los scripts informan el MAE y ordenan las variantes, pero no califican el resultado como "óptimo" o "crítico" salvo que el usuario defina sus propios umbrales (`--thresholds`).

---

## 9. Bibliografía

- Åkerskog, S., Frostell, L., Valverde, N., Schütte, S. y Marco-Almagro, L. (2026). *Simulating perception: Exploring an AI-assisted approach to Kansei engineering in emotional product design.* KEER 2026.
- Hayashi, C. (1950). On the quantification of qualitative data from the mathematico-statistical point of view. *Annals of the Institute of Statistical Mathematics*, 2, 35–47. (Origen de la Teoría de Cuantificación.)
- Küller, R. (1975). *Semantisk miljöbeskrivning (SMB).* Psykologiförlaget.
- Lokman, A. M. (2010). Design & Emotion: The Kansei Engineering Methodology. *Malaysian Journal of Computing*, 1(1).
- Lokman, A. M., Noor, N. L. M. y Nagamachi, M. (2009). ExpertKanseiWeb: A tool to design Kansei website. *Lecture Notes in Business Information Processing*, Springer.
- Nagamachi, M. (1995). Kansei Engineering: A new ergonomic consumer-oriented technology for product development. *International Journal of Industrial Ergonomics*, 15(1), 3–11.
- Nagamachi, M. (2002). Kansei engineering as a powerful consumer-oriented technology for product development. *Applied Ergonomics*, 33(3), 289–294.
- Nagamachi, M. y Lokman, A. M. (2010). *Innovations of Kansei Engineering.* CRC Press.
- Osgood, C. E., Suci, G. J. y Tannenbaum, P. H. (1957). *The Measurement of Meaning.* University of Illinois Press.
- Schütte, S. (2005). *Engineering Emotional Values in Product Design: Kansei Engineering in Development.* Tesis doctoral, Universidad de Linköping.
- Schütte, S. (2007). Trabajos sobre la herramienta KESo y escalas para contextos europeos (Universidad de Linköping).
- Schütte, S. y Eklund, J. (2005). Design of rocker switches for work-vehicles: An application of Kansei Engineering. *Applied Ergonomics*, 36(5), 557–567.
- Schütte, S., Eklund, J., Axelsson, J. y Nagamachi, M. (2004). Concepts, methods and tools in Kansei engineering. *Theoretical Issues in Ergonomics Science*, 5(3), 214–231.
- Sun, S., Schmidt, K. y Henry, T. (2024). Estudio psicométrico sobre el número de opciones de respuesta, la dependencia del error de medición y la confiabilidad de escalas discretas frente a continuas.

> Las fuentes Åkerskog et al. (2026), Schütte (2007) y Sun et al. (2024) se tomaron de la síntesis del corpus de NotebookLM del autor. Los datos completos de edición (revista, páginas) de Schütte (2007) y Sun et al. (2024) quedan por completar desde los PDF originales.
