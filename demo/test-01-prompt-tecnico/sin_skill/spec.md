# KAGERŌ (陽炎) — Sintetizador y secuenciador modular web

Especificación de UI/UX, token system (CSS + Tailwind) y layout del componente principal.
Método: Ingeniería Kansei, tipo I (descomposición semántica → elementos de diseño) y tipo II (los parámetros se validan contra el perfil emocional objetivo).

---

## 0. Perfil emocional objetivo (Diferencial Semántico)

| Eje (polo negativo ↔ polo objetivo) | Objetivo | Lectura de diseño |
|---|---|---|
| Mundano ↔ **Místico (Yūgen 幽玄)** | **85/100** | Profundidad sugerida, no mostrada. Luz que sale de la oscuridad, bordes que se disuelven, información que aparece al acercarse. |
| Ambiguo ↔ **Preciso** | **90/100** | El eje dominante. Grilla estricta, números tabulares, estados inequívocos, feedback < 100 ms, alineación a 4 px. |
| Mecánico ↔ **Orgánico** | **75/100** | Movimiento con respiración e inercia, formas suavemente irregulares, paleta mineral/vegetal. Moderado: lo orgánico nunca compromete la lectura de un valor. |

**Regla de jerarquía.** Cuando dos ejes entran en conflicto, gana el de mayor puntaje: Preciso (90) > Místico (85) > Orgánico (75). Ejemplo: un knob puede "respirar" (orgánico), pero su valor numérico nunca se anima con easing elástico ni se difumina (preciso).

**Anti-objetivos (lo que debe evitar el usuario sentir):** "gamer/neón" (rompe Yūgen), "skeuomorfismo de madera" (exceso orgánico, baja precisión), "dashboard SaaS" (preciso pero sin misterio).

---

## 1. Traducción Kansei: palabra → propiedad → parámetro

### 1.1 Descomposición semántica (palabras Kansei de segundo nivel)

| Emoción | Sub-palabras Kansei | Propiedades físicas de diseño |
|---|---|---|
| Místico 85 | penumbra, profundo, latente, quieto, lejano | luminancia base muy baja (L* ≈ 6–9), un solo foco de luz, desenfoque y grano, contenido que emerge con fade lento, mucho vacío |
| Preciso 90 | nítido, calibrado, legible, inmediato, alineado | grilla de 4 px, tipografía mono tabular, líneas de 1 px, contraste de texto ≥ 7:1 en valores, respuesta táctil inmediata, ticks de escala |
| Orgánico 75 | respira, fluye, mineral, vivo, imperfecto | animación en loop con período de respiración humana (≈ 4–6 s), curvas con inercia, colores de musgo/ámbar/tinta, radios asimétricos sutiles, forma de onda como "criatura" |

### 1.2 Fórmulas de traducción (intensidad → parámetro)

Se normaliza cada puntaje `k = score / 100` y se mapea linealmente a rangos de diseño validados. Esto hace al sistema reproducible: si mañana se pide Místico 60, se recalculan los tokens.

| Parámetro | Fórmula | Rango (k=0 → k=1) | Valor resultante |
|---|---|---|---|
| Ratio de espacio negativo "Ma" (área vacía / área total de la vista) | `0.25 + 0.35·k_mist` | 25 % → 60 % | **0.55** (55 % vacío) |
| Luminancia del fondo (OKLCH L) | `0.30 − 0.25·k_mist` | 30 % → 5 % | **0.087 → usamos 9 %** |
| Duración de entrada de contenido (reveal) | `200 + 900·k_mist` ms | 200 → 1100 ms | **965 ms ≈ 960 ms** |
| Feedback de interacción (press) | `160 − 120·k_prec` ms | 160 → 40 ms | **52 ms ≈ 50 ms** |
| Paso de grilla base | precisión ≥ 80 → 4 px; si no, 8 px | — | **4 px** |
| Contraste mínimo de valores numéricos | `4.5 + 3·k_prec` : 1 | 4.5 → 7.5 | **7.2 : 1** |
| Período de respiración (idle loop) | `8 − 4·k_org` s | 8 → 4 s | **5 s** |
| Amplitud de respiración (scale) | `0.04·k_org` | 0 → 4 % | **±3 %** |
| Asimetría de radios | `k_org·6` px de diferencia entre esquinas | 0 → 6 px | **≈ 4 px** |
| Overshoot de la curva "orgánica" (y2 del bezier) | `1 + 0.1·k_org` (limitado por precisión) | 1.0 → 1.1 | **1.06** (cap a 1.04 en controles de valor) |
| Grano / ruido de superficie (opacity) | `0.06·k_mist` | 0 → 6 % | **5 %** |
| Saturación máxima (OKLCH C) | `0.20 − 0.10·k_mist` | 0.20 → 0.10 | **≈ 0.11** (colores apagados, salvo 1 acento) |

---

## 2. Ma (間) — sistema de espacio negativo

Ma no es "padding generoso": es **intervalo con intención**. El vacío separa los tres "reinos" de la interfaz y deja que la forma de onda (el foco de luz) respire.

### 2.1 Escala de espaciado (base 4 px, progresión ~φ en los saltos grandes)

| Token | px | Uso |
|---|---|---|
| `--ma-0` | 0 | — |
| `--ma-px` | 1 | hairlines |
| `--ma-1` | 4 | separación interna mínima (ticks, label↔valor) |
| `--ma-2` | 8 | gap entre pasos del secuenciador |
| `--ma-3` | 12 | padding de controles |
| `--ma-4` | 16 | gap entre controles hermanos |
| `--ma-5` | 24 | margen lateral de la vista (móvil) |
| `--ma-6` | 40 | separación entre grupos dentro de un reino |
| `--ma-7` | 64 | **Ma mayor**: separación entre reinos |
| `--ma-8` | 104 | Ma ceremonial (pantallas de inicio, vacío alrededor del orbe en desktop) |

### 2.2 Reglas Ma

1. **Ma mayor entre reinos.** Entre "Visión" (visualizador), "Ritmo" (secuenciador) y "Gesto" (controles) siempre hay ≥ `--ma-6` en móvil y `--ma-7` en ≥ 768 px. Nunca separadores con caja; solo vacío + una hairline de 1 px al 6 % de opacidad como máximo.
2. **Ma de 55 %.** En cualquier captura de la vista principal, ≥ 50 % del área debe ser fondo sin contenido. Se verifica en QA con un mapa de píxeles (luminancia > fondo + 3 %).
3. **Un solo foco.** Solo un elemento tiene glow a la vez: el orbe/onda en reposo; el paso activo del secuenciador durante reproducción.
4. **Revelación progresiva (Yūgen).** Parámetros avanzados (envolvente, LFO) se ocultan tras un "umbral" (sheet inferior). Lo oculto se insinúa: una línea de 24 px y la palabra 深 *fuka* (profundo) a 40 % de opacidad.
5. **Densidad diferencial.** La precisión se concentra en islas densas (knob + valor + escala) rodeadas de vacío. Densidad alta dentro, Ma afuera: así coexisten Preciso 90 y Místico 85.

---

## 3. Movimiento — curvas bezier y tiempos

### 3.1 Curvas

| Token | cubic-bezier | Emoción | Uso |
|---|---|---|---|
| `--ease-kiri` (霧 niebla) | `cubic-bezier(0.16, 0.84, 0.24, 1)` | Místico | apariciones, fades, revelación de contenido. Arranque decidido, cola muy larga que "se disuelve". |
| `--ease-hari` (針 aguja) | `cubic-bezier(0.2, 0, 0, 1)` | Preciso | cambios de estado, toggles, valores, selección. Sin overshoot, asentamiento rápido. |
| `--ease-iki` (息 aliento) | `cubic-bezier(0.45, 0.05, 0.35, 1.06)` | Orgánico | respuesta física (press/release, pads que se encienden), leve overshoot de 6 %. |
| `--ease-nami` (波 ola) | `cubic-bezier(0.37, 0, 0.63, 1)` | Orgánico | loops de respiración (simétrica, sinusoidal). |
| `--ease-out-exit` | `cubic-bezier(0.4, 0, 1, 1)` | Preciso | salidas: rápidas, nunca compiten con la entrada. |

**Regla:** ningún valor numérico ni posición de playhead usa `--ease-iki` ni `--ease-nami`. Los valores son lineales o `--ease-hari` (Preciso 90).

### 3.2 Duraciones

| Token | ms | Uso |
|---|---|---|
| `--dur-instant` | 50 | feedback de press (cumple fórmula precisión) |
| `--dur-quick` | 120 | toggles de pasos, cambios de estado |
| `--dur-base` | 240 | hover, foco, cambios de pestaña |
| `--dur-slow` | 480 | apertura de sheet, transición de modo |
| `--dur-reveal` | 960 | entrada de contenido (Yūgen) |
| `--dur-breath` | 5000 | loop de respiración (orgánico) |
| `--stagger` | 60 | escalonado entre elementos hermanos al revelar |

### 3.3 Coreografía de entrada (primer render)

1. 0 ms — fondo con grano; nada más (Ma puro).
2. 120 ms — el orbe aparece desde opacity 0 / blur 24 px con `--ease-kiri` en 960 ms.
3. 480 ms — el título y la hairline superior entran (`--ease-kiri`, translateY 8 → 0).
4. 600 ms + 60 ms × i — filas del secuenciador, escalonadas.
5. 900 ms + 60 ms × i — knobs.
6. Total < 1.6 s. Con `prefers-reduced-motion: reduce` todo aparece en 1 frame y los loops de respiración se detienen.

### 3.4 Microinteracciones

| Elemento | Interacción | Animación |
|---|---|---|
| Paso del secuenciador | tap | scale 0.92 en 50 ms (`--ease-hari`), release a 1 con `--ease-iki` 240 ms; color de relleno en 120 ms |
| Paso activo en playback | tick | glow ámbar que decae en 1 beat (opacity 1 → 0, lineal: el decaimiento es audio, no adorno) |
| Knob | drag vertical / rueda / flechas | rotación sin easing (1:1 con el gesto); el arco de valor se dibuja en tiempo real; el valor numérico es tabular y no anima |
| Botón Play | tap | el triángulo se transforma en cuadrado (`--ease-hari` 240 ms); el anillo exterior empieza a respirar a tempo |
| Orbe / onda | idle | deformación con ruido senoidal suma de 3 armónicos, período 5 s, amplitud ±3 % |
| Orbe / onda | audio | amplitud ligada a RMS real del analizador; la forma pasa de "gota" a onda de osciloscopio |
| Tempo | drag horizontal | valor entero, ticks cada 1 BPM con háptica (`navigator.vibrate(4)` cuando existe) |

---

## 4. Tipografía

| Rol | Familia | Razón Kansei |
|---|---|---|
| Display / nombres de reino | **Shippori Mincho** (500) | Serif mincho japonesa: trazo caligráfico, contraste fino/grueso → Yūgen + orgánico. Solo en tamaños ≥ 20 px y en pocas palabras. |
| UI / labels | **Inter Tight** (400/500), tracking +0.08em en mayúsculas pequeñas | Grotesca neutra y compacta: claridad sin personalidad que compita. |
| Valores / datos | **JetBrains Mono** (400/500), `font-variant-numeric: tabular-nums slashed-zero` | Precisión 90: los números no "bailan" cuando cambian. |

### Escala (ratio 1.25, base 14 px en móvil)

| Token | Tamaño / interlínea | Familia | Uso |
|---|---|---|---|
| `--text-micro` | 10 / 12 px, tracking 0.14em, uppercase | Inter Tight 500 | ticks, unidades |
| `--text-label` | 11 / 16 px, tracking 0.12em, uppercase | Inter Tight 500 | labels de controles |
| `--text-body` | 14 / 20 px | Inter Tight 400 | texto general |
| `--text-value` | 13 / 16 px | JetBrains Mono 500 | valores de knob |
| `--text-data-lg` | 28 / 32 px | JetBrains Mono 400 | BPM |
| `--text-title` | 22 / 28 px, tracking 0.02em | Shippori Mincho 500 | nombre del instrumento |
| `--text-kanji` | 15 / 20 px | Shippori Mincho 400 | glifos de reino (影, 律, 手) |

Reglas: máximo 2 pesos por familia; nunca bold (700) — la jerarquía se hace con luz (opacidad/color), no con peso, porque el peso pesado destruye la penumbra.

---

## 5. Color

Modelo OKLCH (perceptualmente uniforme → precisión en los saltos de luminancia). Hex como fallback.

### 5.1 Primitivos

| Token | OKLCH | Hex | Nombre / origen |
|---|---|---|---|
| `--sumi-950` | 0.13 0.012 265 | `#07080c` | tinta sumi profunda (fondo exterior) |
| `--sumi-900` | 0.165 0.014 262 | `#0c0e14` | fondo base |
| `--sumi-850` | 0.20 0.016 260 | `#12151d` | superficie 1 |
| `--sumi-800` | 0.24 0.017 258 | `#1a1e28` | superficie 2 / pasos apagados |
| `--sumi-700` | 0.32 0.018 255 | `#2a2f3b` | hairlines fuertes, pistas de knob |
| `--sumi-500` | 0.52 0.016 250 | `#666c7a` | texto terciario |
| `--washi-300` | 0.76 0.012 85 | `#b7b3a8` | texto secundario (papel washi) |
| `--washi-100` | 0.93 0.010 85 | `#ece8de` | texto primario (no blanco puro: más orgánico) |
| `--koke-500` | 0.70 0.10 155 | `#6fb58e` | musgo (koke) — orgánico, estado "vivo/sonando" |
| `--koke-300` | 0.82 0.07 155 | `#a3d3b5` | musgo claro |
| `--kohaku-400` | 0.80 0.12 75 | `#e2b467` | ámbar (kohaku) — acento único, playhead y foco |
| `--ai-500` | 0.55 0.09 265 | `#5d6aa8` | índigo (ai) — profundidad, glow del orbe |
| `--ai-300` | 0.72 0.08 270 | `#9aa2d6` | índigo claro |
| `--shu-400` | 0.66 0.14 35 | `#d77a5c` | bermellón (shu) — solo errores / clip |

### 5.2 Tokens semánticos

| Token | Valor | Notas |
|---|---|---|
| `--color-bg` | `--sumi-900` | L 0.165 ≈ fórmula Místico |
| `--color-bg-deep` | `--sumi-950` | viñeta |
| `--color-surface` | `--sumi-850` | islas de control (con borde, sin sombra) |
| `--color-surface-raised` | `--sumi-800` | pasos apagados |
| `--color-line` | `rgb(236 232 222 / 0.08)` | hairline |
| `--color-line-strong` | `--sumi-700` | pistas y escalas |
| `--color-text` | `--washi-100` | contraste 15.9:1 sobre bg |
| `--color-text-muted` | `--washi-300` | 9.2:1 |
| `--color-text-faint` | `--sumi-500` | 3.8:1 — solo decorativo/unidades, nunca valores |
| `--color-accent` | `--kohaku-400` | 10.1:1 — playhead, foco, valor activo |
| `--color-alive` | `--koke-500` | 7.6:1 — pasos activos, estado play |
| `--color-depth` | `--ai-500` | glow ambiental |
| `--color-danger` | `--shu-400` | clip |
| `--focus-ring` | `0 0 0 1px var(--color-bg), 0 0 0 3px var(--kohaku-400)` | anillo de foco de 2 px, siempre visible con teclado |

**Distribución 80 / 15 / 4 / 1:** 80 % sumi (Ma), 15 % washi (texto/líneas), 4 % koke+ai (vida/profundidad), 1 % kohaku (el punto de luz). El ámbar escaso es lo que vuelve "misteriosa" la luz.

### 5.3 Efectos

| Token | Valor |
|---|---|
| `--glow-depth` | `radial-gradient(closest-side, oklch(0.55 0.09 265 / 0.35), transparent)` |
| `--glow-accent` | `0 0 12px oklch(0.80 0.12 75 / 0.55)` |
| `--glow-alive` | `0 0 10px oklch(0.70 0.10 155 / 0.45)` |
| `--grain-opacity` | `0.05` (SVG feTurbulence, baseFrequency 0.9) |
| `--vignette` | `radial-gradient(120% 80% at 50% 30%, transparent 40%, var(--sumi-950) 100%)` |

### 5.4 Forma

| Token | Valor | Uso |
|---|---|---|
| `--radius-step` | `7px 9px 7px 9px` | pasos: asimetría orgánica imperceptible a simple vista, sentida en conjunto |
| `--radius-island` | `18px 22px 18px 22px` | islas de control |
| `--radius-pill` | `999px` | transporte |
| `--stroke-hair` | `1px` | todas las líneas (precisión) |
| `--stroke-arc` | `2px` | arco de knob |

---

## 6. Token system — implementación

### 6.1 CSS custom properties

```css
:root {
  /* Ma */
  --ma-px: 1px; --ma-1: 4px; --ma-2: 8px; --ma-3: 12px; --ma-4: 16px;
  --ma-5: 24px; --ma-6: 40px; --ma-7: 64px; --ma-8: 104px;

  /* Primitivos de color */
  --sumi-950: oklch(0.13 0.012 265);  --sumi-900: oklch(0.165 0.014 262);
  --sumi-850: oklch(0.20 0.016 260);  --sumi-800: oklch(0.24 0.017 258);
  --sumi-700: oklch(0.32 0.018 255);  --sumi-500: oklch(0.52 0.016 250);
  --washi-300: oklch(0.76 0.012 85);  --washi-100: oklch(0.93 0.010 85);
  --koke-500: oklch(0.70 0.10 155);   --koke-300: oklch(0.82 0.07 155);
  --kohaku-400: oklch(0.80 0.12 75);
  --ai-500: oklch(0.55 0.09 265);     --ai-300: oklch(0.72 0.08 270);
  --shu-400: oklch(0.66 0.14 35);

  /* Semánticos */
  --color-bg: var(--sumi-900);        --color-bg-deep: var(--sumi-950);
  --color-surface: var(--sumi-850);   --color-surface-raised: var(--sumi-800);
  --color-line: oklch(0.93 0.01 85 / 0.08);
  --color-line-strong: var(--sumi-700);
  --color-text: var(--washi-100);     --color-text-muted: var(--washi-300);
  --color-text-faint: var(--sumi-500);
  --color-accent: var(--kohaku-400);  --color-alive: var(--koke-500);
  --color-depth: var(--ai-500);       --color-danger: var(--shu-400);

  /* Tipografía */
  --font-display: "Shippori Mincho", "Hiragino Mincho ProN", serif;
  --font-ui: "Inter Tight", system-ui, sans-serif;
  --font-data: "JetBrains Mono", ui-monospace, monospace;

  /* Movimiento */
  --ease-kiri: cubic-bezier(0.16, 0.84, 0.24, 1);
  --ease-hari: cubic-bezier(0.2, 0, 0, 1);
  --ease-iki:  cubic-bezier(0.45, 0.05, 0.35, 1.06);
  --ease-nami: cubic-bezier(0.37, 0, 0.63, 1);
  --ease-exit: cubic-bezier(0.4, 0, 1, 1);
  --dur-instant: 50ms; --dur-quick: 120ms; --dur-base: 240ms;
  --dur-slow: 480ms; --dur-reveal: 960ms; --dur-breath: 5000ms; --stagger: 60ms;

  /* Forma */
  --radius-step: 7px 9px 7px 9px;
  --radius-island: 18px 22px 18px 22px;
  --radius-pill: 999px;
}

@media (prefers-reduced-motion: reduce) {
  :root { --dur-reveal: 1ms; --dur-slow: 1ms; --dur-breath: 0ms; --stagger: 0ms; }
}
```

### 6.2 Tailwind (`tailwind.config.js`, v3 — en v4 se copian al bloque `@theme`)

```js
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{html,js,ts,jsx,tsx,vue,svelte}"],
  theme: {
    spacing: {
      0: "0", px: "1px",
      "ma-1": "4px", "ma-2": "8px", "ma-3": "12px", "ma-4": "16px",
      "ma-5": "24px", "ma-6": "40px", "ma-7": "64px", "ma-8": "104px",
    },
    colors: {
      transparent: "transparent", current: "currentColor",
      sumi:   { 950: "oklch(0.13 0.012 265)", 900: "oklch(0.165 0.014 262)", 850: "oklch(0.20 0.016 260)",
                800: "oklch(0.24 0.017 258)", 700: "oklch(0.32 0.018 255)", 500: "oklch(0.52 0.016 250)" },
      washi:  { 300: "oklch(0.76 0.012 85)", 100: "oklch(0.93 0.010 85)" },
      koke:   { 500: "oklch(0.70 0.10 155)", 300: "oklch(0.82 0.07 155)" },
      kohaku: { 400: "oklch(0.80 0.12 75)" },
      ai:     { 500: "oklch(0.55 0.09 265)", 300: "oklch(0.72 0.08 270)" },
      shu:    { 400: "oklch(0.66 0.14 35)" },
      bg: "var(--color-bg)", surface: "var(--color-surface)",
      line: "var(--color-line)", accent: "var(--color-accent)", alive: "var(--color-alive)",
    },
    fontFamily: {
      display: ['"Shippori Mincho"', '"Hiragino Mincho ProN"', "serif"],
      ui: ['"Inter Tight"', "system-ui", "sans-serif"],
      data: ['"JetBrains Mono"', "ui-monospace", "monospace"],
    },
    fontSize: {
      micro: ["10px", { lineHeight: "12px", letterSpacing: "0.14em" }],
      label: ["11px", { lineHeight: "16px", letterSpacing: "0.12em" }],
      body:  ["14px", { lineHeight: "20px" }],
      value: ["13px", { lineHeight: "16px" }],
      "data-lg": ["28px", { lineHeight: "32px" }],
      title: ["22px", { lineHeight: "28px", letterSpacing: "0.02em" }],
      kanji: ["15px", { lineHeight: "20px" }],
    },
    fontWeight: { normal: "400", medium: "500" }, // sin bold por diseño
    borderRadius: {
      none: "0", step: "7px 9px 7px 9px", island: "18px 22px 18px 22px", pill: "999px",
    },
    extend: {
      transitionTimingFunction: {
        kiri: "cubic-bezier(0.16, 0.84, 0.24, 1)",
        hari: "cubic-bezier(0.2, 0, 0, 1)",
        iki:  "cubic-bezier(0.45, 0.05, 0.35, 1.06)",
        nami: "cubic-bezier(0.37, 0, 0.63, 1)",
        exit: "cubic-bezier(0.4, 0, 1, 1)",
      },
      transitionDuration: { instant: "50ms", quick: "120ms", base: "240ms", slow: "480ms", reveal: "960ms" },
      boxShadow: {
        accent: "0 0 12px oklch(0.80 0.12 75 / 0.55)",
        alive:  "0 0 10px oklch(0.70 0.10 155 / 0.45)",
        focus:  "0 0 0 1px var(--color-bg), 0 0 0 3px oklch(0.80 0.12 75)",
      },
      keyframes: {
        breathe: { "0%,100%": { transform: "scale(1)" }, "50%": { transform: "scale(1.03)" } },
        emerge:  { from: { opacity: "0", transform: "translateY(8px)", filter: "blur(6px)" },
                   to:   { opacity: "1", transform: "none", filter: "none" } },
      },
      animation: {
        breathe: "breathe 5s cubic-bezier(0.37, 0, 0.63, 1) infinite",
        emerge:  "emerge 960ms cubic-bezier(0.16, 0.84, 0.24, 1) both",
      },
    },
  },
};
```

Uso de ejemplo:
```html
<button class="aspect-square rounded-step bg-sumi-800 transition-[transform,background-color] duration-quick ease-hari
               active:scale-[.92] active:duration-instant aria-pressed:bg-koke-500 aria-pressed:shadow-alive
               focus-visible:shadow-focus"></button>
```

---

## 7. Arquitectura de la vista principal

Tres reinos verticales (lectura de arriba a abajo = de lo místico a lo preciso a lo táctil):

```
┌──────────────────────────── 430 ────────────────────────────┐
│ ma-5                                                        │
│  KAGERŌ 陽炎               ● 120.0 BPM          [≡]          │  ← Cabecera (56 px)
│ ─────────────────── hairline 8 % ───────────────────         │
│                     ma-6                                    │
│  影 VISIÓN                                        osc · sine │
│            ╭───────────────────────────╮                    │
│            │    orbe / onda (canvas)   │  ← foco de luz     │  ← Reino 1: Visión (≈ 220 px)
│            ╰───────────────────────────╯                    │
│                     ma-6                                    │
│  律 RITMO                            paso 03 / 08  · swing 12%│
│  KO  ▢ ▣ ▢ ▢ ▣ ▢ ▢ ▢                                        │
│  SA  ▢ ▢ ▣ ▢ ▢ ▢ ▣ ▢                                        │  ← Reino 2: Ritmo (4 voces × 8 pasos)
│  TE  ▣ ▢ ▣ ▢ ▣ ▢ ▣ ▢                                        │
│  MU  ▢ ▢ ▢ ▣ ▢ ▢ ▢ ▣                                        │
│      ▲ playhead ámbar                                        │
│                     ma-6                                    │
│  手 GESTO                                                    │
│   ◯ CUTOFF   ◯ RESO   ◯ DECAY   ◯ SPACE                     │  ← Reino 3: Gesto (knobs)
│   1.84k Hz   0.42     380 ms    36 %                         │
│                     ma-5                                    │
│   ┌─ transporte ─────────────────────────────────┐          │
│   │  ◁◁    ( ▶ )    BPM ◂ 120 ▸     深 ⌃          │          │  ← Transporte fijo (thumb zone)
│   └──────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

### 7.1 Medidas móviles (430 × 932)

- Contenedor: `max-width: 430px` (en desktop se centra hasta 560 px con Ma ceremonial alrededor), padding lateral `--ma-5` (24 px) → ancho útil **382 px**.
- Secuenciador: columna de label 32 px + gap 8 + 8 columnas `1fr` con gap 8 → paso ≈ 36 px (target táctil 36 × 36, área tocable ampliada a 44 × 44 con pseudo-elemento).
- Knobs: 4 columnas, diámetro 56 px, valor debajo.
- Transporte: altura 72 px, `position: sticky; bottom: max(16px, env(safe-area-inset-bottom))`, en la zona del pulgar.
- Sin scroll horizontal: `overflow-x: clip` en `body`, todas las grillas en `minmax(0,1fr)`.

### 7.2 Componentes

| Componente | Anatomía | Estados | Accesibilidad |
|---|---|---|---|
| **Orbe (Visión)** | canvas 2D + capa de glow índigo + etiqueta de forma de onda | idle (respira), sounding (sigue RMS), muted | `role="img"` con `aria-label` dinámico ("Onda sinusoidal, nivel −12 dB") |
| **Paso** | botón cuadrado, radio orgánico, indicador interno | off, on, playing (playhead), on+playing, focus | `aria-pressed`, `aria-label="Voz Ko, paso 3"`, navegación con flechas dentro de la grilla (roving tabindex) |
| **Knob** | arco de pista 270°, arco de valor, punto indicador, label, valor mono | rest, hover (arco más brillante), dragging (valor en ámbar), focus | `role="slider"`, `aria-valuemin/max/now/valuetext`, flechas ±1 %, Shift ±10 %, Home/End |
| **Play** | círculo 56 px, icono morph | stopped, playing (anillo respira a tempo) | `aria-pressed`, tecla Espacio global |
| **Tempo** | valor mono grande, flechas | rest, editing | `role="spinbutton"` |
| **Umbral 深** | handle + etiqueta | cerrado, abierto (sheet con ADSR/LFO) | `aria-expanded` |

### 7.3 Voces (motor de audio, Web Audio API)

| Voz | Kanji | Síntesis |
|---|---|---|
| KO (鼓 tambor) | 鼓 | seno con pitch envelope 140 → 45 Hz |
| SA (沙 arena) | 沙 | ruido blanco por bandpass 3–6 kHz, decay corto |
| TE (手 mano) | 手 | triángulo + filtro, nota de escala pentatónica *in* (D, Eb, G, A, Bb) |
| MU (無 vacío) | 無 | dos sierras desafinadas ±7 cents, drone corto |

Cadena maestra: voces → filtro lowpass (CUTOFF, RESO) → mezcla dry / convolver (SPACE, impulso generado procedural) → analizador → salida. DECAY escala las envolventes de las voces.

---

## 8. Validación Kansei (tipo II)

Protocolo para comprobar que el resultado alcanza el perfil:

1. **Encuesta SD** con 7 pares de adjetivos (escala 1–7, convertida a 0–100), n ≥ 20, sobre 3 variantes A/B: tokens nominales, Ma reducido (35 %), curvas lineales.
2. **Métricas objetivas** automatizables en CI:
   - Ratio de Ma de la captura 430×932 ≥ 50 %.
   - Contraste de todo texto con clase `.value` ≥ 7:1.
   - Latencia tap → cambio visual ≤ 1 frame + 50 ms (Performance API).
   - Ningún `transition-timing-function` con overshoot en elementos `[role=slider] .value`.
3. **Tolerancia:** objetivo ±7 puntos. Si "Preciso" < 83 → subir contraste de valores y reducir `--dur-base`. Si "Místico" < 78 → aumentar Ma y bajar L del fondo 0.01. Si "Orgánico" < 68 → aumentar amplitud de respiración a 4 % y el overshoot de `--ease-iki` a 1.08.

---

## 9. Checklist de handoff

- [ ] Tokens importados como CSS vars y en Tailwind (sección 6).
- [ ] Fuentes con `display=swap` y fallbacks métricos.
- [ ] `prefers-reduced-motion` respetado (loops apagados, reveal instantáneo).
- [ ] AudioContext iniciado solo tras gesto del usuario (política de autoplay).
- [ ] Todos los controles operables por teclado con foco ámbar visible.
- [ ] Sin scroll horizontal a 320 px de ancho.
- [ ] Implementación de referencia: `index.html` en esta misma carpeta.
