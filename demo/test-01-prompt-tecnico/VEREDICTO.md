# Veredicto — Prueba 01 de la skill `kansei-software-design`

**Fecha:** 3 de diciembre de 2026
**Versión evaluada:** commit `2115fdc`, la v1 armada desde NotebookLM
**Objetivo de este documento:** registrar qué pasó en la primera prueba, por qué pasó, y qué hay que corregir para que la skill aplique la metodología Kansei real, completa y bien traducida, sin que el modelo la malinterprete.

---

## 1. Resumen

- **La versión sin skill salió más pulida que la versión con skill.** No es un error de etiquetas: se verificó en los archivos de cada corrida.
- **La prueba estuvo contaminada por el prompt.** El prompt ya nombraba "Ingeniería Kansei", "Yūgen", "Ma" y "curva bezier", y traía los puntajes. Con eso, el modelo sin skill ya sabía qué hacer. La prueba midió el prompt, no la skill.
- **La skill empeoró el resultado visual por tres causas propias:**
  1. palabras que el modelo interpreta mal;
  2. reglas sin respaldo bibliográfico;
  3. ninguna exigencia de calidad final.
- **Lo más grave:** la skill permitió que el modelo **inventara mediciones**. Simuló puntajes de evaluadores y calculó un error sobre esos datos inventados. Eso contradice la esencia de la Ingeniería Kansei, que se basa en medir a personas reales.
- **El estado bibliográfico de la skill:** una parte del contenido viene de la metodología Kansei real y otra parte son heurísticas sin fuente. Las dos están mezcladas y el modelo no puede distinguirlas.

---

## 2. Cómo se hizo la prueba

| Aspecto | Detalle |
| :--- | :--- |
| Aislamiento | Dos agentes nuevos, sin acceso a la conversación de desarrollo de la skill. |
| Corrida A (sin skill) | Recibió sólo el prompt. Tenía prohibido leer el repo. |
| Corrida B (con skill) | Recibió el mismo prompt, más la instrucción de leer `SKILL.md` y sus referencias. No recibió el "resultado esperado" de NotebookLM. |
| Entrega pedida a ambos | Spec en Markdown y un HTML autocontenido, a 430×932 px. |
| Grabación | Navegador sin interfaz, 14 s, con clic en play y recorrido del cursor por los controles. |

**Prompt usado (idéntico en las dos corridas):**

> Diseña la especificación completa de UI/UX, el token system de CSS/Tailwind y el layout del componente principal para un sintetizador de audio web y secuenciador modular creativo. Quiero que la interfaz transmita las siguientes emociones en Escala Diferencial Semántica: 'Místico' (Yūgen): 85/100, 'Preciso' (Sensorial / Visual): 90/100, 'Orgánico': 75/100. Aplica la metodología de Ingeniería Kansei para traducir estas emociones a parámetros de código concretos (espacio negativo 'Ma', curva de animaciones bezier, tipografía y paleta de color).

---

## 3. Resultados

| | **A: sin skill ("KAGERŌ")** | **B: con skill ("Umbra Noctis")** |
| :--- | :--- | :--- |
| Impresión general | Rica, con profundidad, cuidada | Austera, plana, menos terminada |
| Elemento central | Orbe que respira y se deforma con el audio real | Visor de onda dentro de una caja |
| Secuenciador | 4 voces × 8 pasos, celdas con brillo verde musgo | 2 filas × 8 pasos, bloques naranja saturado |
| Color | Fondo azul tinta, acento ámbar y musgo, paleta en OKLCH | Negro, bloques `#E64A19` grandes |
| Tipografía | Shippori Mincho + **Inter Tight** + JetBrains Mono | Shippori Mincho + IBM Plex Mono + Zen Kaku Gothic New |
| Caracteres japoneses | **Sí:** kanji como etiquetas (影, 律, 手, 鼓, 沙, 無, 深) | No en la pantalla |
| Método Kansei | Fórmulas lineales propias, puntaje → parámetro | Seis palabras Kansei (agregó tres) y un MAE iterado |
| Mediciones | Plan de validación con encuesta real | **MAE "simulado" con tres lecturas inventadas por el modelo** |
| Reglas de la skill | Usó Inter Tight, que la skill prohíbe | Cumplió las reglas, incluida la paleta con el naranja saturado |

**Lectura:** A ganó en oficio visual y B ganó en procedimiento. Pero el procedimiento de B se apoyó en datos inventados, y su paleta estropeó el resultado. Además, A usó kanji como decoración, lo mismo que la skill llama "cliché japonés decorativo": el vocabulario japonés del prompt alcanzó para empujar al modelo hacia ese cliché.

Archivos de la prueba: `sin_skill/`, `con_skill/` y `kansei_comparison.mp4`.

---

## 4. Diagnóstico

### 4.1 Palabras que el modelo malinterpreta

El objetivo de la skill es **la técnica**: traducir emociones y sensaciones humanas a parámetros de diseño. La estética japonesa no es el objetivo. Pero la skill está escrita con vocabulario japonés como eje, y el modelo lo convierte en **decoración japonesa**.

| Término en la skill | Cómo lo leyó el modelo | Qué debería significar | Propuesta |
| :--- | :--- | :--- | :--- |
| *Ma* (間) | Más padding, y nombres o kanji japoneses en la interfaz | Espacio negativo con función: separa, jerarquiza, da ritmo | Llamarlo **"espacio negativo funcional"**. *Ma* queda sólo como nota de origen. |
| *Shibui* (渋い) | "Eliminar cosas", hasta llegar a una pantalla plana | Sobriedad **con riqueza en el detalle**: textura, profundidad tonal, materiales | Llamarlo **"sobriedad"** y definir explícitamente lo que *no* es (vacío, pobreza visual). |
| *Yūgen* (幽玄) | Algo "místico", con fondos oscuros | Revelación progresiva de la complejidad | Llamarlo **"revelación progresiva"** (*progressive disclosure*), que es el término estándar en UX. |
| Mincho / Gothic | Usar fuentes japonesas aunque la interfaz sea en español | Serif de alto contraste / sans de trazo uniforme | Hablar de **serif / sans** y mencionar las fuentes japonesas sólo para interfaces en japonés. |
| Paleta "Sumi", "Washi", "Kin" | Nombres japoneses para los tokens de color | Tonos de baja saturación, inspirados en pigmentos naturales | Nombres neutros (`--bg-deep`, `--text-paper`) y la regla de saturación explicada. |
| *Kinsoku shori* | Irrelevante en una interfaz en español; ocupa contexto | Reglas de corte de línea para texto japonés | Mover a una sección **"sólo si la interfaz tiene texto en japonés"**. |
| "Eliminar todos los adornos visuales" (Troubleshooting) | Eliminar toda textura y profundidad | Eliminar ornamento *superficial* y temático | Reescribir: "eliminar ornamento temático; conservar textura, profundidad y detalle". |

**Regla nueva necesaria:** *"No usar caracteres japoneses, kanji, nombres japoneses ni motivos japoneses en el diseño entregado, salvo que el usuario lo pida o la interfaz esté en japonés. La metodología es japonesa; el resultado no tiene por qué parecerlo."*

### 4.2 Contenido sin respaldo bibliográfico

La v1 mezcla metodología verificable con heurísticas que no tienen fuente. El modelo trata las dos como igual de válidas.

| Elemento de la v1 | Estado | Problema |
| :--- | :--- | :--- |
| Pasos generales (palabras Kansei → propiedades → síntesis → validación) | ✅ Respaldado (Schütte et al., 2004; Nagamachi) | Está, pero incompleto: ver 4.4. |
| Escala de diferencial semántico | ✅ Respaldado (Osgood, Suci y Tannenbaum, 1957) | La escala clásica es de 5 o 7 puntos con adjetivos bipolares. La de 0–100 es una variante (escala visual analógica): hay que declararla como tal. |
| Tabla 0–100 → padding, fuente, duración, saturación (Paso 2) | ❌ Sin fuente | Es una heurística de autor. La Ingeniería Kansei **no** da valores de padding: la relación entre emociones y propiedades se **obtiene midiendo personas** (fase de síntesis). Así presentada, parece una ley y no lo es. |
| Umbrales de MAE ≤10 / 10–20 / >20 | ❌ Sin fuente | No son estándar en la literatura Kansei. La validación clásica usa correlación (R múltiple, coeficientes parciales) entre lo predicho y lo medido. |
| "Descriptores sensoriales: MAE 4.4–7.0; simbólicos: 9.5–17.1" | ⚠️ Sin verificar | Los adjetivos (*Ergonomic, Sleek, Sturdy, Organic / Futuristic, Trustworthy, Cheerful*) parecen venir de un estudio que audita si modelos de visión y lenguaje coinciden al juzgar las cualidades afectivas de las formas. El candidato encontrado es [arXiv 2608.25876](https://arxiv.org/pdf/2608.25876), pero su número de identificación es inusual y hay que verificarlo. Además, esas cifras miden **qué tan bien una IA predice el juicio humano**, no cómo diseñar. Si se conservan, tienen que llevar la cita exacta y la aclaración de qué miden. |
| Paleta `#E64A19` ("bermellón tradicional") | ❌ Incorrecto | Es el Deep Orange 700 de Material Design, no un pigmento tradicional. Usado en bloques grandes contradice la regla de sobriedad de la propia skill. |
| `cubic-bezier(0.16, 1, 0.3, 1)` | ⚠️ Heurística | Es la curva *ease-out-expo* de uso común en la web. Sirve, pero no sale de la Ingeniería Kansei. |
| Interlineado 1.7–2.0 y letter-spacing para japonés | ✅ Práctica tipográfica japonesa extendida | Correcto, pero sólo aplica a texto en japonés. |

### 4.3 La skill dejó que el modelo inventara datos

La corrida B escribió en su spec que **"simuló 3 lecturas"** e iteró el diseño hasta bajar el MAE de 27 a 8 o menos. Esos números no existen: los generó el mismo modelo que diseñó. Es el error más serio, porque:

- presenta como medición lo que es una opinión del modelo;
- contradice el principio central de la Ingeniería Kansei, que es una **tecnología de ergonomía orientada al consumidor**: el Kansei se mide en personas, no se supone;
- si se publica así, cualquiera que conozca la disciplina lo señala.

**Regla nueva necesaria:** *"Nunca presentar puntajes, MAE o correlaciones como medidos si no vienen de evaluadores reales. Sin datos, entregar el diseño como **hipótesis** y el **protocolo de medición** listo para aplicar."*

### 4.4 Lo que falta de la metodología real

La v1 tiene la forma de la metodología, pero no su contenido técnico. Lo que falta, según la bibliografía:

1. **Elección del dominio:** definir el producto, el usuario objetivo y los productos de referencia (Schütte).
2. **Recolección de palabras Kansei:** juntar *muchas* palabras del dominio desde revistas, reseñas, entrevistas y competidores, y no quedarse con las 3 que trae el usuario.
3. **Reducción del espacio semántico:** agrupar las palabras con diagrama de afinidad o con análisis factorial o de clusters, y quedarse con las representativas.
4. **Espacio de propiedades:** listar los elementos de diseño (ítems) y sus variantes (categorías) que pueden afectar cada palabra Kansei.
5. **Síntesis:** vincular los dos espacios con datos. Las técnicas documentadas son regresión y Teoría de Cuantificación Tipo I (Hayashi), mínimos cuadrados parciales (Lokman la usó en sitios web), conjuntos aproximados, lógica difusa y algoritmos genéticos.
6. **Validación:** comprobar que el modelo predice bien con evaluadores nuevos, y si no, volver a los pasos 3–5.
7. **Tipos de Ingeniería Kansei** (Nagamachi): clasificación por categorías (tipo I), sistemas expertos (II), híbrido (III), modelos matemáticos (IV), entornos virtuales (V) y colaborativa (VI). La skill debería decir cuál aplica a cada pedido. Con un brief sin datos, lo realista es el **tipo I: desglose por categorías**, que va de un concepto emocional a subconceptos y de ahí a propiedades de diseño.
8. **Validez cultural:** el mismo color o la misma forma producen Kansei distinto según la cultura. Si la interfaz no está en japonés, tiene que poder medirse con evaluadores de la cultura destino.

### 4.5 No hay exigencia de calidad final

La skill concentra el esfuerzo del modelo en el procedimiento (tablas, MAE, palabras Kansei) y no pide nada sobre el oficio visual. Resultado: B cumplió el método y entregó una interfaz menos terminada que A.

**Regla nueva necesaria:** *"El método Kansei decide; no reemplaza el oficio. La interfaz final tiene que tener al menos el nivel de terminación de un diseño profesional sin la skill: jerarquía clara, profundidad, textura, estados y microinteracciones."*

---

## 5. Qué conviene conservar

- **El enfoque central:** cada adjetivo emocional se traduce a un parámetro concreto y medible ("no decir 'animación suave', especificar 320 ms y la curva").
- **La distinción entre descriptores sensoriales y simbólicos:** los sensoriales (liviano, sólido) se anclan con facilidad a propiedades visibles; los simbólicos (confiable, futurista) dependen de la cultura. Es una idea útil, aunque las cifras de MAE haya que verificarlas.
- **La regla anti-genérico:** sin gradiente violeta ni Inter por defecto. En la prueba funcionó.
- **El anti-patrón del "cliché decorativo":** está bien pensado; sólo hay que evitar que la misma skill lo provoque con su vocabulario.
- **El script de evaluación:** es correcto para analizar puntajes **reales**. Hay que cambiar sus umbrales por los que salgan de la bibliografía, o declararlos ajustables.

---

## 6. Recomendaciones para la v2

### 6.1 Principios de escritura

1. **Vocabulario neutral primero:** "espacio negativo funcional", "sobriedad", "revelación progresiva". El término japonés va sólo como nota de origen, entre paréntesis y una vez.
2. **Cada regla, con su fuente.** Marcar cada contenido como **[Bibliografía: autor, año]** o como **[Heurística del autor]**. El modelo tiene que saber qué es ley y qué es sugerencia ajustable.
3. **Prohibiciones explícitas:** nada de caracteres ni motivos japoneses en el diseño (salvo pedido), nada de datos simulados presentados como medidos, nada de bloques grandes de color saturado si el perfil pide sobriedad.
4. **Definir por la negativa** los términos que se malinterpretan, por ejemplo: "sobriedad NO significa vacío ni plano".
5. **Separar lo condicional:** el material de tipografía japonesa y *kinsoku* va en una referencia aparte, cargada sólo si hay texto en japonés.

### 6.2 Estructura propuesta

```
SKILL.md
  1. Qué es y qué no es (técnica emocional → diseño; no estética japonesa)
  2. Reglas críticas (anti-genérico, no inventar datos, no decoración cultural, oficio)
  3. Proceso (según Schütte / Nagamachi), adaptado a un pedido de diseño:
     3.1 Dominio y usuario
     3.2 Palabras Kansei: ampliar, agrupar, elegir
     3.3 Desglose por categorías (tipo I): emoción → subconceptos → propiedades
     3.4 Propuesta de diseño como HIPÓTESIS
     3.5 Protocolo de validación con personas (DS + análisis)
  4. Ejemplo completo (en español, sin kanji)
  5. Anti-patrones
references/
  kansei_methodology.md      ← Schütte, Nagamachi (tipos I–VI), Osgood, QT1, PLS, validación
  emotion_to_property.md     ← tablas de traducción, CADA FILA con fuente o marcada como heurística
  japanese_typography.md     ← sólo para interfaces en japonés (Mincho/Gothic, kinsoku, métricas)
  evaluation_math.md         ← DS, análisis factorial, QT1/regresión, correlación; los umbrales MAE con fuente o como ajustables
```

### 6.3 La `description` del frontmatter

La actual sólo se activa con frases técnicas ("diseño kansei", "mapeo emocional de UI"). Un usuario real escribe "quiero que se sienta cálido y confiable". Propuesta:

> *Traduce emociones y sensaciones humanas a decisiones de diseño concretas y medibles, con la metodología de Ingeniería Kansei (Nagamachi, Schütte). Úsala cuando el usuario pida que una interfaz, producto o marca "se sienta", "transmita" o "genere" una emoción o sensación, cuando dé adjetivos emocionales para un diseño, o cuando mencione diseño emocional, Kansei o diferencial semántico.*

---

## 7. Bibliografía para cargar en NotebookLM

Prioridad alta: fuentes primarias de la metodología. Verificar en cada PDF los datos de edición; los marcados con ✔ se confirmaron en búsquedas para este informe.

**Ingeniería Kansei: núcleo**
1. Nagamachi, M. (1995). *Kansei Engineering: A new ergonomic consumer-oriented technology for product development.* International Journal of Industrial Ergonomics, 15(1), 3–11.
2. Nagamachi, M. (2002). *Kansei engineering as a powerful consumer-oriented technology for product development.* Applied Ergonomics, 33(3), 289–294.
3. Nagamachi, M. y Lokman, A. M. (2011). *Innovations of Kansei Engineering.* CRC Press. Es el libro más completo: tipos I–VI, métodos y casos.
4. ✔ Schütte, S., Eklund, J., Axelsson, J. y Nagamachi, M. (2004). *Concepts, methods and tools in Kansei engineering.* Theoretical Issues in Ergonomics Science, 5(3), 214–231. Es el marco de pasos: dominio → espacio semántico → espacio de propiedades → síntesis → validación.
5. Schütte, S. (2005). *Engineering Emotional Values in Product Design: Kansei Engineering in Development.* Tesis doctoral, Universidad de Linköping.

**Aplicación a interfaces y web**
6. ✔ Lokman, A. M. (2010). *Design & Emotion: The Kansei Engineering Methodology.* Malaysian Journal of Computing, 1(1). [PDF en el repositorio de la UiTM](https://ir.uitm.edu.my/11102/1/11102.pdf)
7. ✔ Lokman, A. M., Noor, N. L. M. y Nagamachi, M. (2009). *ExpertKanseiWeb: A tool to design Kansei website.* Lecture Notes in Business Information Processing (Springer). Usa mínimos cuadrados parciales para pasar de emociones a guías de diseño web. [PDF](https://typeset.io/pdf/expertkanseiweb-a-tool-to-design-kansei-website-1trg56qti5.pdf)
8. ✔ Caso reciente de Kansei aplicado a un sitio web: [arXiv 2405.03223](https://arxiv.org/abs/2405.03223)

**Medición de la emoción**
9. Osgood, C. E., Suci, G. J. y Tannenbaum, P. H. (1957). *The Measurement of Meaning.* University of Illinois Press. Es el origen del diferencial semántico.
10. Russell, J. A. (1980). *A circumplex model of affect.* Journal of Personality and Social Psychology, 39(6), 1161–1178. Propone el modelo de valencia y activación, útil para ubicar las palabras Kansei.
11. Desmet, P. (2003). *Measuring emotion: Development and application of an instrument to measure emotional responses to products* (PrEmo). En *Funology*, Kluwer.

**Diseño emocional (marco complementario)**
12. Norman, D. A. (2004). *Emotional Design: Why We Love (or Hate) Everyday Things.* Basic Books. Distingue tres niveles: visceral, conductual y reflexivo.
13. Jordan, P. W. (2000). *Designing Pleasurable Products.* Taylor & Francis.

**IA y Kansei (sólo si se conservan las cifras de MAE)**
14. ⚠️ El estudio de donde salen las cifras 4.4–7.0 / 9.5–17.1. Candidato: [arXiv 2608.25876](https://arxiv.org/pdf/2608.25876). Verificar autoría, fecha y que las cifras coincidan.
15. ✔ Koike et al. (2024). Comparación de evaluaciones de expresiones sensoriales hechas por modelos de lenguaje frente a evaluaciones humanas. Kwansei Gakuin. [PDF](https://ist.ksc.kwansei.ac.jp/~nagata/data/HIP2024-55.pdf)

**Para las tablas de parámetros (heurísticas, no Kansei)**
16. Guías de movimiento y espaciado de sistemas de diseño publicados (Material Design, Apple Human Interface Guidelines). Sirven como fuente de las heurísticas de duración y espaciado, citadas como tales.

---

## 8. Prompt sugerido para NotebookLM

> Con las fuentes cargadas, reescribí la skill `kansei-software-design` siguiendo estas reglas:
> 1. El objetivo es la técnica de traducir emociones y sensaciones humanas a decisiones de diseño de interfaces. No es reproducir estética japonesa.
> 2. Usá vocabulario neutral en español ("espacio negativo funcional", "sobriedad", "revelación progresiva"). Si mencionás un término japonés, que sea una sola vez y como origen del concepto.
> 3. Cada afirmación, regla, tabla o cifra tiene que indicar su fuente con autor y año. Si no hay fuente en el corpus, marcala como [Heurística] y no la presentes como ley.
> 4. Describí el proceso completo de Ingeniería Kansei según Schütte y Nagamachi: dominio, recolección y reducción de palabras Kansei, espacio de propiedades, síntesis (QT1, PLS u otras) y validación. Indicá qué tipo de Ingeniería Kansei (I–VI) aplica cuando no hay datos de usuarios.
> 5. Incluí la regla: sin evaluadores reales, el diseño se entrega como hipótesis, junto con el protocolo de medición. Nunca se simulan puntajes.
> 6. Separá en un documento aparte todo lo que sólo aplica a texto en japonés.
> 7. Para cada término que pueda malinterpretarse, definí también lo que NO significa.

---

## 9. Próxima prueba (02)

- **Prompt sin vocabulario técnico**, como lo escribiría cualquier persona. Por ejemplo: *"Diseñá un sintetizador web con secuenciador. Quiero que se sienta misterioso, preciso y vivo. Entregá el componente principal como un único archivo HTML."*
- **Chats nuevos en claude.ai:** uno con la skill subida y activada, otro sin ella. En el chat con skill, no pedir que la use, para comprobar que se activa sola.
- **Medición real:** que 3 o más personas puntúen las dos salidas con los pares de diferencial semántico, y correr `scripts/evaluate_kansei_matrix.py` con esos datos.
- **Títulos del video según el resultado:** "sin skill = slop" sólo si la diferencia lo justifica. Si no, "sin skill" / "con skill Kansei".
