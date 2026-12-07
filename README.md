# Kansei Software Design — a Claude Skill

A skill that teaches Claude to turn human emotions, impressions and sensations into concrete, measurable design decisions for interfaces, digital products and brands, following **Kansei Engineering** (Nagamachi; Schütte).

Ask for an interface that should *feel* calm, trustworthy, precise or alive, and instead of guessing a "vibe", Claude:

1. **Defines the domain** and the users.
2. **Spans the semantic space**: expands your adjectives into 4–8 Kansei words, written as bipolar pairs on a 7-point Semantic Differential scale with a target value, and tags each one as *sensory* (more reliable) or *symbolic* (culture-dependent).
3. **Breaks the concept down** (Kansei Engineering Type I, category classification): a level-zero concept → sub-concepts → concrete design properties.
4. **Synthesises a design hypothesis**: every Kansei word maps to exact values (spacing, type, colour, shape, depth, motion, density, copy), each with its reason and confidence.
5. **Builds the design** to a professional standard: the method decides, it does not replace craft.
6. **Hands you a validation protocol** to test the design with real people, plus scripts to analyse the answers.

## What it refuses to do

- **Invent measurements.** Without real evaluators, the design is delivered as a hypothesis. Research shows an AI reproduces a group's average reasonably well but not individual variability, and is least accurate on symbolic words (Åkerskog et al., 2026).
- **Decorate with culture.** Kansei Engineering comes from Japan; the output does not have to look Japanese. No kanji, Japanese words or motifs unless you ask for them.
- **Fall back on AI defaults.** No purple gradients, Inter or Roboto by default.

Every rule in the skill is tagged with its origin: **[Fuente]** (published methodology), **[Heurística]** (adjustable design practice) or **[Regla de la skill]**.

## Structure

```
kansei-software-design/
├── SKILL.md                          ← main instructions (Spanish)
├── references/
│   ├── kansei_methodology.md         ← Nagamachi and Schütte phases, KE types, scales, KansAI study, bibliography
│   ├── emotion_to_property.md        ← starting tables emotion → design property (heuristics)
│   ├── evaluation_math.md            ← SD matrix, MAE, QT1, ANOVA / Kruskal-Wallis
│   └── japanese_typography.md        ← only for interfaces with Japanese text
├── scripts/
│   ├── evaluate_kansei_matrix.py     ← compare variants against the target profile
│   └── qt1_synthesis.py              ← Quantification Theory Type I (which property drives which emotion)
├── examples/                         ← fictitious sample data for both scripts
├── tests/comparison_protocol.md      ← with-skill vs without-skill test
└── demo/                             ← test runs and their verdicts
```

## Install

**Any agent (skills CLI)**
```bash
npx skills add seba-fernandez/kansei-software-design
```

**Claude Code, manually**
```bash
git clone https://github.com/seba-fernandez/kansei-software-design ~/.claude/skills/kansei-software-design
```

**Claude.ai**: download [`dist/kansei-software-design.zip`](dist/kansei-software-design.zip) (just the skill, no demos) and upload it in Settings, in the Skills section. Code execution must be enabled.

## Scripts

Python 3.8+, standard library only (`matplotlib` only for the optional radar PNG). Feed them ratings from real people.

```bash
# How close is each variant to the target Kansei profile?
python scripts/evaluate_kansei_matrix.py examples/sample_ratings.json

# Which design property drives each Kansei word? (Hayashi's QT1)
python scripts/qt1_synthesis.py examples/sample_qt1.json
```

## Main sources

- Nagamachi, M. (1995). Kansei Engineering: A new ergonomic consumer-oriented technology for product development. *International Journal of Industrial Ergonomics*, 15(1), 3–11.
- Nagamachi, M. & Lokman, A. M. (2010). *Innovations of Kansei Engineering.* CRC Press.
- Schütte, S., Eklund, J., Axelsson, J. & Nagamachi, M. (2004). Concepts, methods and tools in Kansei engineering. *Theoretical Issues in Ergonomics Science*, 5(3), 214–231.
- Schütte, S. (2005). *Engineering Emotional Values in Product Design.* PhD thesis, Linköping University.
- Åkerskog, S., Frostell, L., Valverde, N., Schütte, S. & Marco-Almagro, L. (2026). Simulating perception: Exploring an AI-assisted approach to Kansei engineering in emotional product design. KEER 2026.

Full bibliography in `references/kansei_methodology.md`. The research corpus was assembled and distilled with NotebookLM.

## License

MIT, see [LICENSE](LICENSE).
