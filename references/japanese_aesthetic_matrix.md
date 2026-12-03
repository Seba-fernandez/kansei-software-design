# Japanese Digital Aesthetic & Typography Matrix (日本のデジタル美学)

Documentación técnica profunda. Cargar sólo cuando haga falta decidir estética tipográfica, espacial o de color.

## 1. Tipografía: Familias, Nombres Exactos y Uso Tonal

En diseño digital japonés existen dos grandes familias tipográficas equivalentes a Serif y Sans-Serif:

| Estilo Tipográfico | Fuentes Recomendadas (Google Fonts / TypeSquare) | Tono y Dominio de Aplicación |
| :--- | :--- | :--- |
| **Mincho (明朝)** *(Serif de alto contraste)* | `Shippori Mincho`, `Noto Serif JP`, `Zen Old Mincho` | Editorial, lujo, artesanía (*craft*), sitios culturales y estados de calma (*Yūgen*). |
| **Gothic (ゴシック)** *(Sans-serif de trazo uniforme)* | `Zen Kaku Gothic New`, `Noto Sans JP` | Interfaces funcionales (UI), paneles de código, rendimiento y legibilidad masiva. |

**Interfaces bilingües:** `Plus Jakarta Sans` no tiene glifos japoneses; usarla sólo como pareja latina de una Gothic japonesa (ej. `font-family: "Plus Jakarta Sans", "Zen Kaku Gothic New", sans-serif;`).

### Densidad vs. Minimalismo
- **Minimalismo (*Ma*)**: para productos premium / craft.
- **Densidad informativa ordenada**: cuando se busca transmitir transparencia y confianza en aplicaciones complejas.

---

## 2. Métricas Tipográficas y Reglas de Line-Breaking (*Kinsoku Shori*)

El idioma japonés no utiliza espacios entre palabras. Por ello, el ritmo visual depende de reglas tipográficas estrictas:

### Interlineado e Interletrado
- **Line-height (Interlineado)**: Fijar entre `1.7` y `2.0` (frente al `1.4`–`1.5` estándar en inglés). El espacio vertical holgado evita que los kanji complejos colisionen entre sí.
- **Letter-spacing (Interletrado)**: Ajustar entre `0.04em` y `0.08em` para cuerpos de texto. Los bloques de kanji requieren respiración horizontal para mejorar la escaneabilidad.

### Reglas de *Kinsoku Shori* (禁則処理)
Para garantizar la fluidez de lectura, el código CSS DEBE incluir `line-break: strict;` y `word-break: normal;`. Queda estrictamente prohibido que:
1. **Inicio de línea (*Gyōtō kinsoku*, 行頭禁則)**: Un renglón comience con caracteres pequeños (ぁ, ぃ, っ, ゃ), signos de puntuación (、, 。) o paréntesis de cierre (」, 』, 〕, ）).
2. **Fin de línea (*Gyōmatsu kinsoku*, 行末禁則)**: Un renglón termine con paréntesis de apertura (「, 『, 〔, （).

---

## 3. Paletas Cromáticas Tradicionales (*Sumi & Natural Pigments*)

Frente al degradado violeta genérico de la IA, la paleta Kansei se fundamenta en tonos minerales y tintas orgánicas:

```css
:root {
  /* Sumi Ink Palette (墨) */
  --color-sumi-dark: #0B0B0E;       /* Tinta Sumi profunda (Fondos principales) */
  --color-sumi-mid: #1A1A20;        /* Tinta diluida (Paneles y tarjetas) */
  --color-washi-offwhite: #F7F6F2;  /* Papel Washi tradicional (Texto / Fondos claros) */

  /* Pigmentos de Acento Shibui (渋い) */
  --color-vermilion-shu: #E64A19;   /* Rojo Bermejo tradicional (Acentos de estado) */
  --color-indigo-ai: #1A2E40;       /* Índigo profundo (Estructura y bordes) */
  --color-kin-gold: #C5A059;        /* Oro mate/desaturado (Detalles sutiles) */
}
```

---

## 4. Los Tres Pilares: Implementación en Código

### A. Ma (間 - Espacio de Pausa Cargada)
*Ma* no es "espacio en blanco sobrante": es la distancia activa que otorga presencia y ritmo a los componentes.
- **Implementación**: Escalar el padding según el valor objetivo de la matriz del Paso 2 de `SKILL.md` (< 12px comercial, 16–24px estándar, > 32px craft). El espacio alrededor del elemento primario debe ser mayor que el que separa a los secundarios entre sí.

### B. Shibui (渋い - Elegancia Discreta y Sutil)
Un diseño que revela su belleza mediante la moderación y la ausencia de adorno innecesario.
- **Implementación**: Eliminar bordes recargados y sombreados estridentes. Reemplazarlos por bordes finos de 1px con opacidad sutil (`border: 1px solid rgba(255, 255, 255, 0.08)`).

### C. Yūgen (幽玄 - Gracia e Interacción Implícita)
Revelación progresiva de la complejidad (*progressive disclosure*).
- **Implementación**: Paneles de configuración avanzados que emergen suavemente mediante microinteracciones con opacidades moduladas (`transition: opacity 300ms cubic-bezier(0.16, 1, 0.3, 1)`).
