---
name: kansei-software-design
description: Aplica Ingeniería Kansei cuantificada e inteligencia estética japonesa al diseño de software creativo. Úsala cuando el usuario pida "diseño kansei", "mapeo emocional de UI", "evaluación afectiva de software", "traducir emociones a parámetros de UI" o "aplicar estética japonesa en frontend".
---

# Kansei Software Design Engine (感性ソフトウェア設計)

## Overview
Esta skill sistematiza la traducción de emociones e impresiones subjetivas (*Kansei Words*) a parámetros cuantificables de código frontend, microinteracciones, tipografía y composición espacial (*Property Space*). Elimina respuestas genéricas de IA forzando calibraciones matemáticas diferenciales y principios estéticos tradicionales (*Ma*, *Shibui*, *Yūgen*).

---

## CRITICAL RULES (Anti-AI Slop Directive)
1. **PROHIBIDO EL SLOP VISUAL DE IA**: No sugerir degradados morados sobre fondo oscuro por defecto, ni tipografías genéricas como Inter o Roboto salvo indicación explícita.
2. **CERO VAGUEDAD**: Cada adjetivo emocional DEBE traducirse a un parámetro numérico o técnico concreto (ejemplo: no decir "animación suave", especificar `transition: transform 320ms cubic-bezier(0.16, 1, 0.3, 1)`).
3. **CALIBRACIÓN EMPÍRICA OBLIGATORIA**: Tratar los descriptores visuales/sensoriales (ej. *Elegante, Robusto, Delgado*) con mayor grado de certeza que los descriptores simbólicos/afectivos (ej. *Futurista, Confiable, Alegre*), los cuales requieren validación de contexto cultural.

---

## Instructions

### 1. Los Tres Pilares de la Estética Japonesa en Software
Al evaluar o diseñar interfaces, aplicar explícitamente tres conceptos fundamentales:
- **Ma (間 - Espacio de Pausa Cargada)**: El espacio negativo no es vacío inutilizado; es un elemento estructural activo que otorga peso visual a los componentes primarios.
- **Shibui (渋い - Elegancia Sutil y Discreta)**: Priorizar el refinamiento sobre la ornamentación recargada. Funcionalidad clara, tonos acromáticos o de pigmento natural con acentos mínimos.
- **Yūgen (幽玄 - Gracia Profunda e Implícita)**: Revelación progresiva de la complejidad (*progressive disclosure* en UI/UX). Las opciones avanzadas emergen secuencialmente sin saturar la pantalla.

Para decisiones de tipografía (Mincho vs. Gothic), manejo de *Ma* o densidad vs. minimalismo, consultar `references/japanese_aesthetic_matrix.md`.

### 2. Clasificación del Espacio Semántico (Kansei Words - KW)
Dividir las palabras Kansei seleccionadas en dos categorías rigurosas:
- **Categoría A (Sensorial / Anclada Visualmente)**: *Ergonomía, Fluidez, Ligereza, Solidez*. Alta confiabilidad en simulaciones visuales directas.
- **Categoría B (Simbólica / Cultural)**: *Confianza, Vanguardia, Calidez, Exclusividad*. Depende fuertemente de convenciones culturales y requiere reglas tipográficas y cromáticas estrictas.

---

## Steps

### Paso 1: Definición de las Palabras Kansei (Espacio Semántico)
1. Extraer entre 4 y 8 palabras Kansei clave de los requisitos del usuario o del brief del proyecto.
2. Definir los pares bipolares en Escala Diferencial Semántica (ejemplo: *Rígido <---> Fluido*), con un valor objetivo de 0 a 100 para cada par.

### Paso 2: Mapeo al Espacio de Propiedades Técnicas (Property Space)
Traducir cada valor objetivo de la escala diferencial semántica (0–100) a parámetros concretos de código:

| Parámetro UI/UX | Valor Bajo (0–30) | Valor Neutro (31–69) | Valor Alto (70–100) |
| :--- | :--- | :--- | :--- |
| **Ratio de Espacio Negativo (*Ma*)** | Ajustado / Comercial (padding < 12px) | Estándar (padding 16px–24px) | Amplio / Craft (padding > 32px) |
| **Familia Tipográfica** | Gothic / Sans-serif geométrica | Gothic humanista | Mincho (明朝) / Serif de alto contraste |
| **Dinámica Temporal (Motion)** | Instantáneo (< 100ms, linear) | Funcional (200ms, ease-out) | Expresivo / Ritmo orgánico (> 350ms, custom bezier) |
| **Saturación Cromática** | Alta saturación / Comercial | Muted / Tonal neutro | Paleta Sumi (墨) / Tonos naturales desaturados |

### Paso 3: Simulación Diferencial y Radar de Percepción
1. Calcular la puntuación percibida de la UI actual o propuesta frente al objetivo Kansei. Las fórmulas están en `references/kansei_mathematics.md`.
2. Calcular el *MAE* de cada palabra Kansei y actuar según el umbral:
   - **MAE ≤ 10**: alineación óptima, no tocar.
   - **10 < MAE ≤ 20**: refinar microinteracciones o contraste tipográfico.
   - **MAE > 20** (*Kansei Gap*): reestructurar los parámetros según la matriz del Paso 2.
3. Si el parámetro involucra tipografía japonesa o bilingüe, verificar las reglas de prevención de cortes de línea (*kinsoku shori*) y soporte de glifos.

Cuando haya puntuaciones reales de evaluadores, usar el script para calcular medias, MAE por palabra Kansei, distancia y radar:

```bash
python scripts/evaluate_kansei_matrix.py ratings.json --plot radar.png
```

El formato del JSON de entrada está en `examples/sample_ratings.json`.

---

## Examples

### Ejemplo 1: Mapeo Kansei para un Editor de Código Creativo Original
- **Input del Usuario**: *"Quiero un editor de código que se sienta 'Místico', 'Preciso' y 'Sin Esfuerzo' (Effortless)."*
- **Análisis Kansei**:
  - *Místico* (Simbólico / Yūgen) -> Fondo oscuro Sumi-ink (`#0D0D11`), revelación progresiva de inspectores mediante hovering suave (`fade-in` 300ms), jerarquía basada en opacidades (`opacity: 0.6` para secundarios).
  - *Preciso* (Sensorial) -> Tipografía monoespaciada con métricas ópticas estrictas, bordes de 1px con contraste medio, cuadrícula alineada a 4px.
  - *Sin Esfuerzo / Effortless* (Sensorial / Ma) -> Ratio de espacio negativo amplio en paneles laterales, eliminación de botones de acción redundantes, animaciones fluidas (`easing: cubic-bezier(0.16, 1, 0.3, 1)`).

---

## Troubleshooting & Anti-Patterns

### La interfaz se siente como "Cliché Japonés Decorativo" (*Cargo-Cult*)
- **Causa**: Inclusión de íconos o adornos superficiales (flores de cerezo, pinceladas, fuentes 'zen') pegados sobre un layout occidental estándar.
- **Solución**: Eliminar todos los adornos visuales. Aplicar el principio de *Ma* (espaciado activo) y disciplina tipográfica estricta en su lugar.

### Los descriptores emocionales simbólicos no se reflejan en el feedback
- **Causa**: Se intentó transmitir un valor simbólico (*Confianza*) únicamente cambiando el color primario a azul.
- **Solución**: Integrar señales de confianza estructurales: transparencia de datos, microcopia clara, consistencia espacial e interacciones predictivas sin latencia percibida.
