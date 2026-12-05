# Protocolo de comparación: sin skill vs. con skill

## Lección de la prueba 01

El prompt de la prueba 01 nombraba la metodología ("Ingeniería Kansei", "Yūgen", "Ma", "curva bezier"). Con eso el modelo sin skill ya sabía qué hacer, y la prueba midió el prompt en lugar de la skill. Ver `demo/test-01-prompt-tecnico/VEREDICTO.md`.

## Reglas

1. **Prompt sin vocabulario técnico**, como lo escribiría cualquier persona: el producto y las sensaciones buscadas, nada más.
2. **El mismo prompt, palabra por palabra**, en las dos corridas.
3. **Dos chats nuevos**, sin contexto previo. En el chat sin skill, la skill desactivada.
4. **En el chat con skill, no pedir que la use.** Así se comprueba también que se activa sola.
5. **El mismo modelo y la misma configuración** en los dos.
6. **Se filma la primera respuesta** de cada uno, sin pedir correcciones.
7. **Medir con personas.** 5 o más personas (idealmente 20 o más) puntúan las dos salidas en los pares del espacio semántico, escala de 7 puntos, sin saber cuál es cuál. Cargar los puntajes en un JSON como `examples/sample_ratings.json` y correr:
   ```bash
   python scripts/evaluate_kansei_matrix.py tests/results.json --plot radar.png
   ```
8. **Títulos del video según el resultado.** "sin skill = slop" sólo si la diferencia es evidente y la medición la confirma.

## Prompt de la prueba 02

> Diseñá un sintetizador web con secuenciador. Quiero que se sienta misterioso, preciso y vivo. Entregá el componente principal como un único archivo HTML.

## Qué mirar

- ¿Define el dominio y amplía las palabras Kansei más allá de las tres del pedido?
- ¿Desglosa el concepto hasta propiedades concretas, con valores?
- ¿Rotula la propuesta como hipótesis y **no inventa puntajes**?
- ¿Evita caracteres y motivos japoneses?
- ¿La pieza final está al menos tan bien terminada como la de la corrida sin skill?
- ¿Entrega un protocolo de validación usable?
