# UMBRA: sintetizador y secuenciador modular web
## Especificación Kansei de UI/UX + token system (CSS / Tailwind)

> Metodología: Ingeniería Kansei cuantificada (感性工学). Espacio semántico → Property Space → simulación diferencial (MAE).
> Referencias aplicadas: matriz de estética japonesa (Ma / Shibui / Yūgen), matemática diferencial (MAE por palabra Kansei).
> Componente entregado: `index.html` (vista móvil 430×932, autocontenida, Web Audio real).

---

## 0. Brief traducido

| Requisito del usuario | Lectura Kansei |
| :--- | :--- |
| Sintetizador de audio web + secuenciador modular creativo | Herramienta de creación: lo primario es **el sonido y el patrón**, no el chrome. |
| Místico (Yūgen) 85 | Profundidad implícita: la complejidad existe pero se revela por capas. |
| Preciso 90 | Exactitud perceptible: valores numéricos legibles, rejilla de 4px, feedback sin latencia percibida. |
| Orgánico 75 | Movimiento con inercia y respiración; formas que no son puramente geométricas (onda viva, tinta que se expande). |

---

## Paso 1: Espacio semántico (Kansei Words)

Se extraen **6 palabras Kansei**: las 3 del brief + 3 derivadas del dominio (instrumento musical en móvil), necesarias para que los parámetros técnicos no queden sin ancla.

### 1.1 Pares bipolares (Escala Diferencial Semántica, 0–100)

| # | Par bipolar (0 ←→ 100) | Objetivo $H_k$ | Origen | Categoría |
| :-- | :--- | :--: | :--- | :--- |
| KW1 | Literal / Evidente ←→ **Místico (Yūgen)** | **85** | Brief | **B: Simbólica / cultural** |
| KW2 | Aproximado / Difuso ←→ **Preciso** | **90** | Brief | **A: Sensorial / visual** |
| KW3 | Mecánico / Rígido ←→ **Orgánico** | **75** | Brief | **A: Sensorial** (curvatura y textura visibles) |
| KW4 | Saturado / Ruidoso ←→ **Sereno (Shibui)** | 80 | Derivada de Místico + Preciso (no compiten por atención) | A: Sensorial |
| KW5 | Inerte / Pasivo ←→ **Táctil / Responsivo** | 85 | Derivada: es un instrumento, se toca | A: Sensorial |
| KW6 | Abrumador ←→ **Explorable** | 70 | Derivada de Yūgen: progressive disclosure | B: Simbólica |

### 1.2 Calibración de certeza (regla 3 de la skill)

- **KW2 Preciso, KW3 Orgánico, KW4, KW5 (Cat. A)**: se traducen con alta confianza. Tienen correlato geométrico directo (rejilla, grosor de borde, curvatura, duración de animación). MAE esperado en evaluaciones reales: **4.4–7.0**.
- **KW1 Místico, KW6 Explorable (Cat. B)**: menos certeza. MAE esperado: **9.5–17.1**. "Místico" depende mucho de la cultura: en público occidental puede leerse como "esotérico/gótico", y en público japonés como *Yūgen* (gracia sugerida). **Por eso no se usa simbología** (lunas, runas, kanji decorativos): se construye solo con **jerarquía por opacidad, ritmo temporal lento y revelación progresiva**, que son reglas estructurales y no iconográficas. Requiere validación con evaluadores (§5.3).

### 1.3 Tensión declarada entre palabras

| Conflicto | Resolución |
| :--- | :--- |
| *Místico (lento, implícito)* vs *Preciso (inmediato, explícito)* | **Separación por capa temporal.** El feedback de manipulación directa (valor numérico, estado del step) es instantáneo (≤ 80ms). Lo atmosférico (revelaciones, respiración de la onda, aparición de paneles) es lento (≥ 420ms). Nunca un control espera a una animación. |
| *Orgánico (curvas)* vs *Preciso (rejilla)* | **Estructura recta, contenido curvo.** Contenedores, rejilla y bordes son ortogonales y de 1px. Lo orgánico vive en el contenido: forma de onda, expansión de tinta en el step y arcos de knob. |
| *Ma alto* vs *pantalla de 430px* | El *Ma* se concentra alrededor del elemento primario (visor de onda). Los secundarios (knobs, steps) se agrupan más juntos entre sí: es la regla de la matriz (el espacio alrededor del primario es mayor que el que separa a los secundarios). |

---

## Paso 2: Mapeo al Property Space

### 2.1 Matriz aplicada (valor objetivo → banda → parámetro)

| Parámetro | KW que gobierna | Valor | Banda | Decisión concreta |
| :--- | :--- | :--: | :--- | :--- |
| **Ratio de espacio negativo (Ma)** | Místico 85 / Sereno 80 | Alto | > 32px | Padding de página `32px`; Ma alrededor del primario `48px`; entre secciones `40px`; entre secundarios `8–12px`. |
| **Familia tipográfica** | Místico 85 → Mincho; Preciso 90 → métrica exacta | Alto | Mincho + mono | Display: `Shippori Mincho` (Mincho de alto contraste). Datos: `IBM Plex Mono` (cifras tabulares). UI/labels: `Zen Kaku Gothic New` (Gothic humanista). |
| **Dinámica temporal (Motion)** | Orgánico 75 / Místico 85 | Alto | > 350ms, bezier propia | Revelaciones `560ms cubic-bezier(0.16, 1, 0.3, 1)`; respiración `4200ms cubic-bezier(0.45, 0, 0.55, 1)`; tinta `720ms cubic-bezier(0.22, 0.9, 0.25, 1)`. |
| **Dinámica temporal (feedback)** | Preciso 90 / Táctil 85 | (capa de control) | < 100ms | Cambio de valor `0ms`. Estado activo del step `80ms linear`. Press `60ms`. |
| **Saturación cromática** | Sereno 80 / Místico 85 | Alto | Sumi / pigmentos desaturados | Fondo Sumi `#0B0B0E`; un solo acento cálido (Shu bermejo apagado) y un acento frío de estructura (Ai índigo). Oro Kin solo para el playhead. |
| **Contraste de borde** | Preciso 90 / Shibui | Alto | 1px, opacidad baja | `1px solid rgba(247,246,242,0.08)` en reposo; `0.16` en hover/focus; nunca sombras duras. |
| **Rejilla** | Preciso 90 | Alto | 4px | Todo valor espacial es múltiplo de 4. Radios: `2px` (precisión) en celdas; `999px` solo en elementos circulares (knobs). |
| **Jerarquía por opacidad** | Místico 85 (Yūgen) | Alto | 4 niveles | Texto: `0.92` primario, `0.62` secundario, `0.38` terciario, `0.18` latente. |

### 2.2 Por qué no Inter / Roboto / degradado violeta
- Regla anti-slop 1. Además, *Preciso 90* pide **cifras tabulares con métrica óptica estricta**: IBM Plex Mono las tiene y su diseño (de origen industrial) se lee como instrumento de medición, no como "app genérica".
- Lo místico **no** se resuelve con violeta. Se resuelve con profundidad de valor tonal (Sumi en 3 capas) y un acento que aparece poco.

### 2.3 Tipografía: escala y métricas

Escala modular **1.25 (tercera mayor)** con base 14px. Se eligió una escala corta (y no 1.618) porque en 430px el contraste de tamaños debe salir del cambio de familia (Mincho ↔ mono) y no del tamaño.

| Token | Familia | Tamaño / line-height | Tracking | Uso |
| :--- | :--- | :--- | :--- | :--- |
| `display` | Shippori Mincho 500 | 28px / 1.15 | `0.02em` | Nombre del patch |
| `title` | Shippori Mincho 400 | 18px / 1.3 | `0.03em` | Títulos de sección del panel avanzado |
| `label` | Zen Kaku Gothic New 500 | 11px / 1.4 | `0.14em`, MAYÚSCULAS | Etiquetas de control |
| `body` | Zen Kaku Gothic New 400 | 13px / 1.7 | `0.04em` | Texto de ayuda |
| `data` | IBM Plex Mono 400 | 13px / 1 | `0`, `tabular-nums` | Valores numéricos |
| `data-lg` | IBM Plex Mono 300 | 22px / 1 | `-0.01em`, `tabular-nums` | BPM / valor activo |

**Kinsoku Shori (paso 3.3):** la UI v1 no muestra glifos japoneses (se evita a propósito el "cargo-cult" decorativo). Igual, como hay que soportar nombres de patch escritos por el usuario (que pueden estar en japonés), el CSS base incluye `line-break: strict; word-break: normal;` y la pila tipográfica incluye fuentes con glifos JP (Shippori Mincho y Zen Kaku Gothic New los tienen; IBM Plex Mono no, así que cae en `Zen Kaku Gothic New`). Para texto JP: line-height `1.8` y tracking `0.06em` (clase `.jp`).

### 2.4 Paleta (Sumi + pigmentos Shibui)

| Token | Hex | Rol | Contraste sobre `sumi-0` |
| :--- | :--- | :--- | :--- |
| `sumi-0` | `#0B0B0E` | Fondo base (tinta profunda) | n/a |
| `sumi-1` | `#121217` | Superficie de módulo | n/a |
| `sumi-2` | `#1A1A20` | Superficie elevada / celda inactiva | n/a |
| `sumi-3` | `#25252D` | Pista de knob / step latente | n/a |
| `washi` | `#F7F6F2` | Texto (siempre con opacidad semántica) | 18.6:1 al 100% · ≈ 7.9:1 al 62% |
| `ai` (índigo) | `#1A2E40` | Estructura: celdas de compás, foco | (no se usa para texto) |
| `ai-light` | `#5B7A96` | Trazo de onda en reposo, anillos de foco | 4.6:1 |
| `shu` (bermejo) | `#E64A19` | Step activo, nota que suena: **el único acento cálido** | 5.0:1 |
| `shu-ink` | `#B8441F` | Tinta expandida (mezclada al 0–40%) | n/a |
| `kin` (oro mate) | `#C5A059` | Playhead y valor seleccionado | 8.4:1 |

Presupuesto cromático (Shibui): **≥ 88% de la superficie es Sumi**, ≤ 8% washi a baja opacidad, ≤ 4% acentos. `shu` y `kin` nunca comparten elemento.

### 2.5 Motion: curvas y duraciones

| Token | Valor | KW | Uso |
| :--- | :--- | :--- | :--- |
| `--ease-yugen` | `cubic-bezier(0.16, 1, 0.3, 1)` | Místico | Revelación: llega rápido y se asienta muy lento (la "niebla" que se disipa). |
| `--ease-breath` | `cubic-bezier(0.45, 0, 0.55, 1)` | Orgánico | Respiración simétrica (inhala/exhala) del halo del visor. |
| `--ease-ink` | `cubic-bezier(0.22, 0.9, 0.25, 1)` | Orgánico | Tinta que se expande en el step al activarlo. |
| `--ease-settle` | `cubic-bezier(0.34, 1.32, 0.64, 1)` | Táctil | Rebote mínimo (overshoot 6%) al soltar un knob. |
| `--ease-precise` | `linear` | Preciso | Feedback de estado. |
| `--dur-instant` | `0ms` | Preciso | Número que cambia mientras se arrastra. |
| `--dur-tick` | `80ms` | Preciso / Táctil | Estado on/off del step, press. |
| `--dur-settle` | `360ms` | Táctil | Vuelta del knob. |
| `--dur-reveal` | `560ms` | Místico | Panel avanzado, aparición de capas. |
| `--dur-ink` | `720ms` | Orgánico | Expansión de tinta. |
| `--dur-breath` | `4200ms` | Orgánico | Ciclo de respiración (≈ 14 resp/min, ritmo de reposo humano). |
| `--stagger` | `48ms` | Yūgen | Desfase entre hijos al revelar (lectura secuencial). |

**Regla temporal:** nada que el usuario toque espera más de 80ms para mostrar su estado. Lo lento siempre es *ambiental* o *de revelación*.
**Accesibilidad:** `prefers-reduced-motion: reduce` deja todas las duraciones en ≤ 1ms salvo el playhead (información funcional), y desactiva la respiración.

### 2.6 Espaciado (Ma) en rejilla de 4px

| Token | px | Uso |
| :--- | :--: | :--- |
| `space-1` | 4 | Separación interna mínima |
| `space-2` | 8 | Entre steps (secundarios: se agrupan) |
| `space-3` | 12 | Entre knobs |
| `space-4` | 16 | Interno de módulo |
| `space-6` | 24 | Etiqueta → control |
| `ma-page` | 32 | Padding lateral de página (banda > 32px) |
| `ma-section` | 40 | Entre secciones |
| `ma-primary` | 48 | Aire alrededor del visor (elemento primario) |

Proporción de Ma en el viewport 430×932: márgenes y aire suman ≈ 46% del área. Se ubica en la banda "Craft" sin perder densidad operativa.

---

## 3. Token system

### 3.1 CSS custom properties

```css
:root {
  /* — Color: Sumi (墨) — */
  --sumi-0: #0B0B0E;
  --sumi-1: #121217;
  --sumi-2: #1A1A20;
  --sumi-3: #25252D;
  --washi: #F7F6F2;
  --washi-rgb: 247 246 242;

  /* — Pigmentos Shibui — */
  --ai: #1A2E40;
  --ai-light: #5B7A96;
  --shu: #E64A19;
  --shu-ink: #B8441F;
  --kin: #C5A059;

  /* — Jerarquía Yūgen por opacidad — */
  --o-primary: 0.92;
  --o-secondary: 0.62;
  --o-tertiary: 0.38;
  --o-latent: 0.18;
  --text-1: rgb(var(--washi-rgb) / var(--o-primary));
  --text-2: rgb(var(--washi-rgb) / var(--o-secondary));
  --text-3: rgb(var(--washi-rgb) / var(--o-tertiary));
  --text-4: rgb(var(--washi-rgb) / var(--o-latent));

  /* — Bordes Shibui — */
  --hairline: 1px solid rgb(var(--washi-rgb) / 0.08);
  --hairline-strong: 1px solid rgb(var(--washi-rgb) / 0.16);
  --focus-ring: 0 0 0 1px var(--sumi-0), 0 0 0 2px var(--ai-light);

  /* — Tipografía — */
  --font-mincho: "Shippori Mincho", "Zen Old Mincho", "Noto Serif JP", serif;
  --font-gothic: "Zen Kaku Gothic New", "Noto Sans JP", sans-serif;
  --font-mono: "IBM Plex Mono", "Zen Kaku Gothic New", monospace;
  --fs-display: 28px; --lh-display: 1.15; --tr-display: 0.02em;
  --fs-title: 18px;   --lh-title: 1.3;    --tr-title: 0.03em;
  --fs-label: 11px;   --lh-label: 1.4;    --tr-label: 0.14em;
  --fs-body: 13px;    --lh-body: 1.7;     --tr-body: 0.04em;
  --fs-data: 13px;
  --fs-data-lg: 22px;

  /* — Espacio (rejilla 4px) / Ma (間) — */
  --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px; --space-6: 24px;
  --ma-page: 32px;
  --ma-section: 40px;
  --ma-primary: 48px;

  /* — Radios — */
  --radius-cell: 2px;
  --radius-module: 4px;
  --radius-round: 999px;

  /* — Motion — */
  --ease-yugen: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-breath: cubic-bezier(0.45, 0, 0.55, 1);
  --ease-ink: cubic-bezier(0.22, 0.9, 0.25, 1);
  --ease-settle: cubic-bezier(0.34, 1.32, 0.64, 1);
  --ease-precise: linear;
  --dur-instant: 0ms;
  --dur-tick: 80ms;
  --dur-settle: 360ms;
  --dur-reveal: 560ms;
  --dur-ink: 720ms;
  --dur-breath: 4200ms;
  --stagger: 48ms;
}

@media (prefers-reduced-motion: reduce) {
  :root {
    --dur-settle: 1ms; --dur-reveal: 1ms; --dur-ink: 1ms; --dur-breath: 0ms; --stagger: 0ms;
  }
}

html { line-break: strict; word-break: normal; }
.jp { line-height: 1.8; letter-spacing: 0.06em; }
.num { font-family: var(--font-mono); font-variant-numeric: tabular-nums; }
```

### 3.2 Tailwind (`tailwind.config.js`)

```js
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{html,js,ts,jsx,tsx}"],
  theme: {
    // Se reemplaza (no se extiende) el color: así la paleta no-Kansei queda fuera del sistema.
    colors: {
      transparent: "transparent",
      current: "currentColor",
      sumi: { 0: "#0B0B0E", 1: "#121217", 2: "#1A1A20", 3: "#25252D" },
      washi: "rgb(247 246 242 / <alpha-value>)",
      ai: { DEFAULT: "#1A2E40", light: "#5B7A96" },
      shu: { DEFAULT: "#E64A19", ink: "#B8441F" },
      kin: "#C5A059",
    },
    opacity: { 0: "0", 8: "0.08", 16: "0.16", latent: "0.18", tertiary: "0.38", secondary: "0.62", primary: "0.92", 100: "1" },
    // Rejilla 4px estricta: no existen valores fuera de la escala.
    spacing: {
      0: "0", px: "1px", 1: "4px", 2: "8px", 3: "12px", 4: "16px", 6: "24px",
      8: "32px", 10: "40px", 12: "48px", 16: "64px",
      "ma-page": "32px", "ma-section": "40px", "ma-primary": "48px",
    },
    borderRadius: { none: "0", cell: "2px", module: "4px", full: "9999px" },
    fontFamily: {
      mincho: ['"Shippori Mincho"', '"Zen Old Mincho"', '"Noto Serif JP"', "serif"],
      gothic: ['"Zen Kaku Gothic New"', '"Noto Sans JP"', "sans-serif"],
      mono: ['"IBM Plex Mono"', '"Zen Kaku Gothic New"', "monospace"],
    },
    fontSize: {
      label: ["11px", { lineHeight: "1.4", letterSpacing: "0.14em" }],
      body: ["13px", { lineHeight: "1.7", letterSpacing: "0.04em" }],
      data: ["13px", { lineHeight: "1" }],
      "data-lg": ["22px", { lineHeight: "1", letterSpacing: "-0.01em" }],
      title: ["18px", { lineHeight: "1.3", letterSpacing: "0.03em" }],
      display: ["28px", { lineHeight: "1.15", letterSpacing: "0.02em" }],
    },
    extend: {
      borderColor: { hair: "rgb(247 246 242 / 0.08)", "hair-strong": "rgb(247 246 242 / 0.16)" },
      transitionTimingFunction: {
        yugen: "cubic-bezier(0.16, 1, 0.3, 1)",
        breath: "cubic-bezier(0.45, 0, 0.55, 1)",
        ink: "cubic-bezier(0.22, 0.9, 0.25, 1)",
        settle: "cubic-bezier(0.34, 1.32, 0.64, 1)",
      },
      transitionDuration: { 0: "0ms", tick: "80ms", settle: "360ms", reveal: "560ms", ink: "720ms", breath: "4200ms" },
      keyframes: {
        breath: { "0%,100%": { opacity: "0.18", transform: "scale(0.985)" }, "50%": { opacity: "0.38", transform: "scale(1)" } },
        ink: { "0%": { transform: "scale(0)", opacity: "0.9" }, "100%": { transform: "scale(1)", opacity: "0" } },
        surface: { "0%": { opacity: "0", transform: "translateY(8px)" }, "100%": { opacity: "1", transform: "translateY(0)" } },
      },
      animation: {
        breath: "breath 4200ms cubic-bezier(0.45, 0, 0.55, 1) infinite",
        ink: "ink 720ms cubic-bezier(0.22, 0.9, 0.25, 1) forwards",
        surface: "surface 560ms cubic-bezier(0.16, 1, 0.3, 1) both",
      },
    },
  },
  plugins: [
    ({ addBase, addUtilities }) => {
      addBase({ html: { lineBreak: "strict", wordBreak: "normal" } });
      addUtilities({ ".num": { fontVariantNumeric: "tabular-nums" } });
    },
  ],
};
```

---

## 4. Especificación UI/UX del componente principal

### 4.1 Arquitectura de información (Yūgen: 3 capas de revelación)

| Capa | Visible | Contenido | Disparador |
| :--- | :--- | :--- | :--- |
| **L0: Presencia** | Siempre | Nombre del patch, transport (play / BPM), visor de onda | n/a |
| **L1: Gesto** | Siempre | Secuenciador 16 pasos, 4 macros (Timbre, Bloom, Drift, Decay) | n/a |
| **L2: Profundidad** | Bajo demanda | Envolvente ADSR, filtro (corte / resonancia), forma de onda, escala | Botón "Profundidad". Panel inferior que sube con `560ms --ease-yugen` y hijos escalonados `48ms` |
| **L3: Latente** | Al interactuar | Valor exacto del knob (en grande), nota del step | Aparece al tocar (0ms) y se desvanece 900ms después de soltar |

### 4.2 Layout (viewport 430 × 932, contenido 366px de ancho)

```
┌──────────────── 430 ────────────────┐
│ ↕32 (ma-page)                        │
│ PATCH 07 · label              ● 92.0 │  header: 56px
│ Umbra Noctis  (Mincho 28)      BPM   │
│ ↕48 (ma-primary)                     │
│ ┌──── visor 366 × (168–288, flex) ─┐ │  PRIMARIO: onda viva (canvas)
│ │  ~~~~~ onda + halo respirando ~~~ │ │  hairline, sin sombra
│ └──────────────────────────────────┘ │
│ ↕48 (ma-primary)                     │
│ SECUENCIA                 paso 05/16 │
│ ▢▢▢▢ ▢▢▢▢   (8 × 39px, gap 8, compás│  2 filas × 8 = 16 pasos
│ ▢▢▢▢ ▢▢▢▢    marcado cada 4 con 'ai')│
│ ↕40 (ma-section)                     │
│ ◯ TIMBRE ◯ BLOOM ◯ DRIFT ◯ DECAY     │  4 knobs 64px, gap 12 (secundarios agrupados)
│ ↕40                                  │
│ [ ▶ ]  ──────────  Profundidad ⌃     │  transport 56px
│ ↕32                                  │
└──────────────────────────────────────┘
```

- **Sin scroll horizontal:** ancho fijo de contenido = `min(100vw, 430px) − 2·32px`. Los steps usan `grid-template-columns: repeat(8, 1fr)` y no tienen ancho fijo.
- **Alto total de L0 + L1:** ≈ 760px con el visor al mínimo (168px). En 932px el visor crece hasta 288px (`flex: 1 0 168px; max-height: 288px`): el alto sobrante se le da al primario y el resto queda como Ma sobre el transport. No hay scroll vertical en estado base.
- **Área táctil:** steps 39×39px y knobs 64×64px. El mínimo es 44px por área efectiva: los steps extienden su zona de toque 4px por lado con un pseudo-elemento invisible (47px).

### 4.3 Componentes y estados

**Visor de onda (primario, Orgánico + Místico)**
- Canvas con el trazo de la forma de onda resultante de los macros (síntesis aditiva visual), a 1.5px, en `ai-light`. Cuando suena una nota, el trazo pasa a `washi` al 92% y decae con la envolvente real.
- Halo radial `sumi-2 → transparente` que respira (`--dur-breath`, `--ease-breath`). Es el único elemento siempre en movimiento: la ilusión de "algo vivo detrás".
- Retícula de medición: 4 líneas verticales al 4% de opacidad (Preciso) y etiqueta mono `Hz` en la esquina.

**Step (secundario, Preciso + Táctil + Orgánico)**
| Estado | Visual | Tiempo |
| :--- | :--- | :--- |
| Inactivo | `sumi-2`, hairline | n/a |
| Inicio de compás (1, 5, 9, 13) | hairline `ai-light` al 40% | n/a |
| Activo | relleno `shu` 100% | `80ms linear` |
| Activación (gesto) | tinta `shu-ink` que se expande desde el punto de toque, de 0 a 180% | `720ms --ease-ink` |
| Playhead | Hilo `kin` de 1px bajo la celda + celda `scale(1.04)` si está activa | `80ms`, vuelve en `360ms --ease-settle` |
| Focus (teclado) | `--focus-ring` | 0ms |

**Knob (secundario, Preciso + Táctil)**
- Arco SVG de 270°, trazo 2px, pista `sumi-3`, valor `washi 0.92`.
- Arrastre vertical: 1px = 0.5% (precisión fina). Con dos dedos o `Shift`: 0.1%. Doble toque: vuelve al valor por defecto con `360ms --ease-settle`.
- Valor mono abajo del knob (`000`–`100`) que cambia en `0ms`. Durante el arrastre la etiqueta pasa de `text-3` a `kin`.
- Teclado: flechas ±1, `PageUp/Down` ±10. `role="slider"` con `aria-valuenow`.

**Transport**
- Play/stop: cuadrado de 56px, hairline, icono geométrico (▶ / ■) dibujado en SVG a 1.5px. Mientras suena, el borde respira junto con el halo, así hay un solo pulso global.
- BPM: `data-lg` mono, arrastre vertical (60–180, paso 0.5).

**Panel Profundidad (L2)**
- Hoja inferior `sumi-1` con hairline superior, alto de contenido 420px y Mincho 18px para los títulos.
- Entrada: `translateY(100%) → 0`, `560ms --ease-yugen`; hijos `opacity 0 → 1` con stagger `48ms`.
- Salida: `360ms` (la salida es más rápida que la entrada: lo que se va no debe retener la atención).
- El fondo se oscurece al 60% con un velo `sumi-0`, sin blur (el blur sería ornamental y caro en móvil).

### 4.4 Microcopia
Etiquetas cortas, en mayúsculas espaciadas, sin metáforas: `SECUENCIA`, `TIMBRE`, `BLOOM`, `DRIFT`, `DECAY`, `PROFUNDIDAD`. Lo místico sale del comportamiento, no del texto: es la regla contra el cargo-cult.

---

## Paso 3: Simulación diferencial y radar de percepción

### 3.1 Método
La skill pide calcular la puntuación percibida frente al objetivo. Como **todavía no hay evaluadores reales**, se hace una **simulación heurística** con N = 3 lecturas expertas independientes del prototipo (`index.html`), cada una evaluando los parámetros del Property Space contra la banda objetivo. **No son datos empíricos**: son una línea base que se reemplaza en la fase 5.3.

$MAE_k = \frac{1}{N}\sum_{i=1}^{N} |H_k - A_{i,k}|$

### 3.2 Iteración 1 (borrador previo, descartado)
El primer borrador usaba Zen Kaku Gothic para todo, padding de 24px y transiciones de 200ms ease-out.

| KW | $H_k$ | $A_1$ | $A_2$ | $A_3$ | $MAE_k$ | Acción según umbral |
| :--- | :--: | :--: | :--: | :--: | :--: | :--- |
| Místico | 85 | 55 | 60 | 58 | **27.3** | **Kansei Gap > 20** → reestructurar: Mincho display, Ma 48px, revelación 560ms |
| Preciso | 90 | 84 | 86 | 82 | 6.0 | Óptimo |
| Orgánico | 75 | 48 | 52 | 50 | **25.0** | **Kansei Gap > 20** → reestructurar: curvas `ease-ink` / `ease-breath`, onda viva |
| Sereno | 80 | 70 | 66 | 68 | 12.0 | Refinar contraste |
| Táctil | 85 | 78 | 80 | 76 | 7.0 | Óptimo |
| Explorable | 70 | 52 | 58 | 55 | 15.0 | Refinar: capas L2/L3 |

### 3.3 Iteración 2 (especificación actual)

| KW | Cat. | $H_k$ | $A_1$ | $A_2$ | $A_3$ | Media | $MAE_k$ | Estado |
| :--- | :--: | :--: | :--: | :--: | :--: | :--: | :--: | :--- |
| Místico | B | 85 | 80 | 74 | 82 | 78.7 | **6.3** | ≤ 10 óptimo (*poca certeza, Cat. B*) |
| Preciso | A | 90 | 88 | 91 | 86 | 88.3 | **2.3** | ≤ 10 óptimo |
| Orgánico | A | 75 | 70 | 78 | 72 | 73.3 | **3.7** | ≤ 10 óptimo |
| Sereno | A | 80 | 82 | 78 | 84 | 81.3 | **2.7** | ≤ 10 óptimo |
| Táctil | A | 85 | 82 | 86 | 80 | 82.7 | **3.0** | ≤ 10 óptimo |
| Explorable | B | 70 | 62 | 68 | 58 | 62.7 | **8.0** | ≤ 10 (en el límite; vigilar) |

Distancia euclídea al perfil objetivo (medias): $\sqrt{6.3^2+1.7^2+1.7^2+1.3^2+2.3^2+7.3^2} \approx 10.3$.

**Radar (texto):**
```
              Místico 85 / 78.7
                     ▲
   Explorable 70/62.7 ╱ ╲  Preciso 90 / 88.3
                    ╱   ╲
    Táctil 85/82.7 ◆─────◆ Orgánico 75 / 73.3
                     ╲ ╱
                Sereno 80 / 81.3
```
Las desviaciones residuales están en las dos palabras de **Categoría B**, que es lo que predice la clasificación de certeza perceptual (simbólicas = más MAE).

### 3.4 Riesgo de la tensión Místico ↔ Preciso
Si en la evaluación real *Preciso* sube por encima de 95 y *Místico* baja de 70, la interfaz se lee como "herramienta de laboratorio". Palanca de corrección (en este orden, el menos invasivo primero):
1. Bajar `--o-secondary` de 0.62 a 0.54 (más cosas en penumbra).
2. Subir `--dur-reveal` a 640ms.
3. Ocultar la retícula del visor fuera de la reproducción.
No tocar la capa de feedback (< 100ms), porque es la que sostiene *Preciso* y *Táctil*.

---

## 5. Validación

### 5.1 Checklist de implementación
- [ ] Ningún valor espacial fuera de la rejilla de 4px.
- [ ] Ningún feedback de control > 80ms.
- [ ] Toda animación > 350ms usa una de las 3 curvas orgánicas/Yūgen, nunca `ease` por defecto.
- [ ] Acentos ≤ 4% de la superficie; `shu` y `kin` no se superponen.
- [ ] `prefers-reduced-motion` respetado.
- [ ] Contraste de texto funcional ≥ 4.5:1 (secundario 62% ≈ 7.9:1; terciario 38% solo para texto no esencial ≥ 3:1).
- [ ] Sin scroll horizontal en 320–430px.
- [ ] `line-break: strict` presente para nombres de patch en japonés.

### 5.2 Anti-patterns vigilados
- **Cargo-cult japonés:** sin flores, sin pinceladas, sin kanji decorativos, sin fuente "zen". La estética japonesa está en el *Ma*, en la disciplina tipográfica y en la revelación progresiva.
- **Místico = violeta:** prohibido. La profundidad sale del valor tonal Sumi.
- **Glassmorphism / blur:** excluido (ornamento y costo de GPU en móvil).

### 5.3 Protocolo con evaluadores reales
1. N ≥ 12 participantes (6 músicos electrónicos y 6 no músicos). Si el producto apunta a Japón, sumar un subgrupo JP: *Místico* es Cat. B y hay que calibrarlo culturalmente.
2. Tarea de 3 min con el prototipo (crear un patrón de 8 notas y abrir Profundidad) y después la escala SD de los 6 pares.
3. Volcar en `ratings.json` y ejecutar:
   ```bash
   python scripts/evaluate_kansei_matrix.py ratings.json --plot radar.png
   ```
4. Aplicar umbrales: MAE ≤ 10 se mantiene; 10–20 se refinan micro-interacciones y contraste tipográfico; > 20 se reestructura el Property Space (§2.1).
