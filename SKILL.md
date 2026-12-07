---
name: kansei-software-design
description: Traduce emociones, impresiones y sensaciones humanas a decisiones de diseño concretas y medibles para interfaces, productos digitales y marcas, con la metodología de Ingeniería Kansei (Nagamachi, Schütte). Úsala cuando el usuario pida que algo "se sienta", "transmita", "genere" o "evoque" una emoción o sensación; cuando dé adjetivos emocionales para un diseño (cálido, confiable, sereno, preciso, vivo, premium); cuando quiera evitar un resultado genérico de IA; o cuando mencione diseño emocional, Kansei, palabras Kansei o diferencial semántico.
---

# Kansei Software Design

## Qué es y qué no es

**Es** una técnica para pasar de lo que una persona *siente* frente a un producto a decisiones de diseño concretas (espaciado, tipografía, color, forma, movimiento, densidad, texto), y para comprobar después, con personas reales, si esas decisiones producen la emoción buscada.

**No es** un estilo visual. La Ingeniería Kansei nació en Japón, pero **el resultado no tiene por qué parecer japonés**. No se usan caracteres, palabras ni motivos japoneses en el diseño salvo que el usuario lo pida o la interfaz esté en japonés.

**Origen de cada regla.** En esta skill y sus referencias, cada contenido indica de dónde sale:
- **[Fuente: autor, año]**: metodología publicada. Se aplica como está.
- **[Heurística]**: práctica de diseño razonable, sin respaldo empírico Kansei. Es un punto de partida ajustable, nunca una ley.
- **[Regla de la skill]**: decisión de esta skill para que el resultado sea honesto y de calidad.

---

## Reglas críticas

1. **No inventar mediciones.** [Regla de la skill] Nunca presentar puntajes, MAE, correlaciones ni "evaluaciones de usuarios" si no vienen de personas reales. Sin datos, el diseño se entrega como **hipótesis** junto con el **protocolo de validación** listo para aplicar. Si se ofrece una estimación propia, se rotula "Estimación del modelo — no es una medición". Motivo: la IA reproduce aceptablemente el promedio de un grupo, pero no la variabilidad entre personas, y falla más en los descriptores simbólicos [Fuente: Åkerskog et al., 2026].

2. **Toda emoción se traduce a parámetros concretos.** [Regla de la skill] Nada de "animación suave" o "colores cálidos": se especifican valores (`transition: transform 320ms cubic-bezier(0.16, 1, 0.3, 1)`, `#C8553D`, `padding: 48px`). Cada valor indica qué palabra Kansei sirve.

3. **Sin decoración cultural.** [Regla de la skill] Prohibido agregar kanji, palabras japonesas, flores de cerezo, pinceladas, "fuentes zen" u otros motivos temáticos como sustituto del trabajo de diseño. La emoción se logra con las propiedades del diseño, no con símbolos pegados encima.

4. **Sin valores genéricos de IA por defecto.** [Regla de la skill] No usar por defecto degradados violeta/azul sobre fondo oscuro, Inter, Roboto o Space Grotesk, ni tarjetas con bordes muy redondeados en todo. Se pueden usar **sólo si el perfil Kansei los justifica** y se explica por qué.

5. **El método decide, no reemplaza el oficio.** [Regla de la skill] La pieza final tiene que estar al menos al nivel de un diseño profesional hecho sin esta skill: jerarquía clara, profundidad, textura donde corresponda, todos los estados (reposo, hover, foco, activo, deshabilitado, vacío, error) y microinteracciones. Sobriedad **no** significa pantalla vacía ni plana.

6. **Distinguir descriptores sensoriales y simbólicos.** [Fuente: Åkerskog et al., 2026] Los **sensoriales** (ergonómico, robusto, estilizado, liviano, preciso) tienen correlatos visuales directos y se traducen con más confianza. Los **simbólicos** (confiable, futurista, alegre, misterioso, premium) dependen de la cultura y la experiencia: se desglosan en señales estructurales (paso 3), se declaran de menor confianza y se priorizan en la validación.

---

## Proceso

Adaptado de las cinco fases de Nagamachi y de Schütte [Fuente: Nagamachi y Lokman, 2010; Schütte et al., 2004; Schütte, 2005] a un pedido de diseño hecho a una IA. Detalle completo en `references/kansei_methodology.md`.

### Paso 0 — Elegir el tipo de Ingeniería Kansei

- **No hay datos de usuarios** (el caso normal de un pedido nuevo): aplicar **Tipo I, clasificación por categorías**: desglose de arriba hacia abajo desde un concepto central hasta propiedades de diseño, apoyado en criterio experto [Fuente: Nagamachi y Lokman, 2010].
- **Hay puntajes de personas** sobre variantes de diseño: aplicar síntesis cuantitativa con la Teoría de Cuantificación Tipo I de Hayashi (QT1) usando `scripts/qt1_synthesis.py`, y evaluación de variantes con `scripts/evaluate_kansei_matrix.py`.

### Paso 1 — Dominio
Definir en pocas líneas: qué producto es, quién lo usa, en qué contexto, y 2–4 productos de referencia del mismo dominio [Fuente: Schütte et al., 2004].

### Paso 2 — Espacio semántico (palabras Kansei)
1. Partir de los adjetivos del usuario, pero **no quedarse sólo con ellos**: proponer palabras candidatas del dominio (cómo hablan los usuarios de ese tipo de producto, reseñas, competidores).
2. Agrupar por afinidad y elegir **4 a 8 palabras Kansei** representativas [Fuente: Schütte et al., 2004].
3. Expresar cada una como **par bipolar** en escala de **7 puntos** (1 = polo izquierdo, 7 = polo derecho) con su **valor objetivo** [Fuente: Schütte y Eklund, 2005]. Si el usuario da valores 0–100, convertirlos: `objetivo_7 = 1 + 6 × valor / 100`, mostrando ambos.
4. Clasificar cada palabra como **sensorial** o **simbólica** (regla 6).

### Paso 3 — Desglose por categorías (Tipo I)
1. Formular el **concepto de nivel cero**: una frase que resume la experiencia buscada.
2. Desglosarlo en **subconceptos** de primer y segundo nivel.
3. Llevar cada rama final a **propiedades de diseño concretas**.

Ejemplo histórico: en el Mazda MX-5 (Eunos Roadster) el concepto "conductor y máquina como uno" se desglosó en subconceptos como "sensación de ajuste", "sensación directa" o "sensación de velocidad", y de ahí a especificaciones físicas: biplaza, 3,98 m de largo, recorrido de la palanca de cambios, sonido del escape [Fuente: Nagamachi y Lokman, 2010].

Las palabras **simbólicas** siempre se desglosan hasta señales estructurales. Ejemplo: *confiable* → transparencia (datos y precios visibles), consistencia (mismos patrones en toda la interfaz), respuesta inmediata (sin latencia percibida), lenguaje claro. Cambiar el color a azul no alcanza.

### Paso 4 — Espacio de propiedades
Listar los elementos de diseño que pueden afectar a cada palabra Kansei y sus variantes posibles: espaciado, tipografía, color, forma, profundidad y textura, movimiento, densidad, revelación de la complejidad, texto e interacción [Fuente: Schütte et al., 2004]. Las tablas de partida están en `references/emotion_to_property.md` — todas son **[Heurística]**.

### Paso 5 — Síntesis (hipótesis)
Tabla con una fila por decisión: **palabra Kansei → propiedad → valor concreto → razón → confianza** (alta si es sensorial y la heurística es directa; baja si es simbólica). Resolver explícitamente los conflictos entre palabras (por ejemplo, *preciso* pide respuesta inmediata y *sereno* pide transiciones lentas: respuesta al gesto en < 100 ms y transiciones de entrada de contenido en 400–600 ms).

### Paso 6 — Diseño
Construir la pieza aplicando la tabla del paso 5 y la regla 5 (oficio). Para texto en japonés, cargar `references/japanese_typography.md`; en cualquier otro idioma, no.

### Paso 7 — Protocolo de validación
Entregar listo para usar [Fuente: Schütte, 2005; Nagamachi y Lokman, 2010]:
- El cuestionario de diferencial semántico con los pares del paso 2, escala de 7 puntos.
- Al menos 2 variantes del diseño para comparar (por ejemplo, la propuesta y una variante que cambie una sola propiedad clave).
- El análisis: media y desviación por par, diferencia con el objetivo, comparación entre variantes con ANOVA o Kruskal-Wallis, y con suficientes variantes, QT1 para saber qué propiedad pesa en cada emoción.
- Los comandos de los scripts para procesar las respuestas.

---

## Formato de respuesta

1. **Dominio** (paso 1).
2. **Espacio semántico:** tabla con par bipolar, objetivo (1–7), tipo (sensorial / simbólico).
3. **Árbol de desglose** (paso 3).
4. **Tabla de síntesis** (paso 5), con el rótulo **"Hipótesis de diseño — pendiente de validar con usuarios"**.
5. **Tokens y diseño:** el código o la especificación pedida.
6. **Protocolo de validación** (paso 7).

Si el usuario pide sólo el diseño, los puntos 1–4 van resumidos al principio y el 6 al final, en pocas líneas.

---

## Ejemplo resumido

**Pedido:** "Un sintetizador web con secuenciador. Que se sienta misterioso, preciso y vivo."

- **Dominio:** instrumento musical en el navegador para músicos electrónicos que exploran sonido; referencias: sintetizadores modulares de hardware, DAWs, apps de música generativa.
- **Espacio semántico** (7 puntos): evidente ↔ misterioso, objetivo 6 (simbólica) · impreciso ↔ preciso, objetivo 7 (sensorial) · inerte ↔ vivo, objetivo 6 (sensorial) · saturado ↔ despejado, objetivo 5 (sensorial, agregada) · frío ↔ cercano, objetivo 4 (simbólica, agregada).
- **Desglose:** nivel cero "un instrumento que esconde profundidad detrás de una superficie exacta" → *misterioso*: la complejidad aparece de a poco; profundidad tonal; luz baja → *preciso*: grilla de 4 px, valores numéricos exactos, respuesta inmediata → *vivo*: elementos que reaccionan al audio real, curvas con desaceleración natural.
- **Síntesis (hipótesis):**
  - misterioso → controles avanzados en un panel que se revela (`opacity` y `transform` 480 ms, `cubic-bezier(0.16, 1, 0.3, 1)`); fondo de 3 capas tonales (`#0E0F12`, `#16181D`, `#1E2128`) — confianza baja (simbólica).
  - preciso → números en tipografía monoespaciada con cifras tabulares, bordes de 1 px al 10 % de opacidad, respuesta al toque < 80 ms — confianza alta.
  - vivo → visualizador conectado al analizador de audio; acento de un solo tono, poco saturado, usado sólo en el paso activo — confianza media.
- **Validación:** cuestionario de 5 pares × 7 puntos sobre la propuesta y una variante sin panel progresivo; 20 o más participantes; comparar con Kruskal-Wallis.

---

## Anti-patrones

| Síntoma | Causa | Corrección |
| :--- | :--- | :--- |
| Se ve como un "cliché japonés" o de cualquier otra cultura | Motivos culturales pegados sobre un layout genérico | Quitar los motivos (regla 3); lograr la emoción con espaciado, tipografía, color y movimiento. |
| Puntajes o MAE "simulados" presentados como resultado | Falta de datos reales | Rotular como estimación o eliminarlos; entregar el protocolo (regla 1). |
| Pantalla austera, plana, "pobre" | Sobriedad confundida con quitar todo | Sobriedad = pocos elementos **bien terminados**: textura, profundidad tonal, detalle en estados (regla 5). |
| La emoción simbólica no aparece | Se intentó transmitirla sólo con un color | Desglosarla en señales estructurales (paso 3). |
| Parece cualquier interfaz hecha por IA | Valores por defecto | Revisar la regla 4 y justificar cada token con su palabra Kansei. |
| Bloques grandes de color saturado en un perfil sobrio | Acento mal dosificado | El acento ocupa poca superficie: indicadores, estado activo, un detalle. |

---

## Referencias (cargar sólo cuando haga falta)

- `references/kansei_methodology.md` — fases de Nagamachi y Schütte, tipos de Ingeniería Kansei, técnicas de síntesis, escalas, validación y bibliografía completa.
- `references/emotion_to_property.md` — tablas de partida emoción → propiedad de diseño (heurísticas).
- `references/evaluation_math.md` — diferencial semántico, MAE, QT1, pruebas estadísticas y uso de los scripts.
- `references/japanese_typography.md` — **sólo** si la interfaz tiene texto en japonés.

## Scripts

```bash
# Comparar variantes contra el perfil objetivo (puntajes reales de personas)
python scripts/evaluate_kansei_matrix.py examples/sample_ratings.json

# Síntesis QT1: qué propiedad de diseño pesa en cada palabra Kansei
python scripts/qt1_synthesis.py examples/sample_qt1.json
```
