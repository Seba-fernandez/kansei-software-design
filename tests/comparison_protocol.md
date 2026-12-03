# Protocolo de comparación: sin skill vs. con skill

Para que el video sea justo y creíble:

1. **El mismo prompt, palabra por palabra**, en las dos corridas. Va guardado abajo.
2. **Dos sesiones nuevas.** Que la primera (sin skill) no deje contexto en la segunda.
3. **El mismo modelo y la misma configuración** en las dos.
4. **Sin pedir correcciones.** Se filma la primera respuesta de cada una.
5. **Medir, no solo mostrar.** Al final, 3 o más personas puntúan las dos salidas con los pares SD de `examples/sample_ratings.json` (escala 0–100, gap máximo aceptable: 20 puntos). Cargá esos puntajes en un JSON y corré:
   ```bash
   python scripts/evaluate_kansei_matrix.py tests/results.json --plot radar.png
   ```
   El radar con las dos versiones contra el perfil objetivo es el cierre visual del hilo.

## Prompt de prueba

> PLACEHOLDER: definir el pedido concreto. Tiene que ser algo emocional y ambiguo, no técnico. Por ejemplo: "Diseñá la landing de una app de meditación para gente que trabaja de noche. Tiene que sentirse calma pero no adormecida, íntima, artesanal."

## Qué mirar en la comparación

- ¿La respuesta define un **perfil Kansei objetivo** antes de diseñar?
- ¿Traduce las emociones a **decisiones concretas** (espacio/Ma, paleta, tipografía Mincho vs Gothic, ritmo)?
- ¿Explica **por qué** cada decisión genera cada emoción?
- ¿Propone una forma de **validarlo** (escalas SD)?
