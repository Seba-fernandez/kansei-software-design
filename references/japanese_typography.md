# Tipografía japonesa

Referencia de la skill `kansei-software-design`.

> **Cargar sólo si la interfaz tiene texto en japonés.** Para cualquier otro idioma este archivo no aplica, y nada de lo que dice debe trasladarse al diseño (ni fuentes japonesas, ni caracteres, ni motivos).

## 1. Familias

En japonés existen dos grandes familias, equivalentes a serif y sans-serif:

| Estilo | Fuentes (Google Fonts) | Uso |
| :--- | :--- | :--- |
| **Mincho** (明朝), serif de alto contraste | `Shippori Mincho`, `Noto Serif JP`, `Zen Old Mincho` | Editorial, lujo, artesanía, sitios culturales, tono calmo |
| **Gothic** (ゴシック), sans de trazo uniforme | `Zen Kaku Gothic New`, `Noto Sans JP`, `BIZ UDPGothic` | Interfaces funcionales, datos, legibilidad masiva |

**Interfaces bilingües:** definir primero la fuente latina y después la japonesa, para que el texto latino use su propia fuente: `font-family: "Source Sans 3", "Zen Kaku Gothic New", sans-serif;`.

## 2. Métricas

El japonés no separa las palabras con espacios y los kanji son densos:

- **Interlineado (`line-height`):** entre `1.7` y `2.0` (frente a `1.4–1.5` en alfabeto latino), para que los kanji complejos no choquen entre líneas.
- **Interletrado (`letter-spacing`):** entre `0.04em` y `0.08em` en texto de cuerpo.

## 3. Reglas de corte de línea (*kinsoku shori*, 禁則処理)

Incluir en el CSS:

```css
:lang(ja) {
  line-break: strict;
  word-break: normal;
}
```

Esto impide que:
1. **Una línea empiece** (*gyōtō kinsoku*, 行頭禁則) con caracteres pequeños (ぁ, ぃ, っ, ゃ), con signos de puntuación (、, 。) o con paréntesis de cierre (」, 』, 〕, ）).
2. **Una línea termine** (*gyōmatsu kinsoku*, 行末禁則) con paréntesis de apertura (「, 『, 〔, （).
