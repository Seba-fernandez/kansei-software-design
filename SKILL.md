---
name: kansei-software-design
description: PLACEHOLDER — reemplazar con la descripción final. Debe decir QUÉ hace la skill y CUÁNDO activarla (ej. "Usar cuando el usuario pide diseñar interfaces, marcas o productos digitales con intención emocional, Kansei Engineering, estética japonesa (Ma, Shibui, Wabi-sabi) o evaluación semántica diferencial").
---

# Kansei Software Design

<!-- PEGAR AQUÍ el contenido principal de la skill (instrucciones de NotebookLM). -->

## Referencias

Cargar sólo cuando la tarea lo requiera:

- `references/kansei_mathematics.md` — fórmulas de correlación y escalas de Diferencial Semántico (SD).
- `references/japanese_aesthetic_matrix.md` — guía profunda de Ma, Shibui, Mincho vs Gothic.

## Script opcional

`scripts/evaluate_kansei_matrix.py` calcula perfiles SD, desviaciones contra un perfil objetivo, correlación y radar.

```bash
python scripts/evaluate_kansei_matrix.py examples/sample_ratings.json
python scripts/evaluate_kansei_matrix.py examples/sample_ratings.json --plot radar.png   # requiere matplotlib
```
