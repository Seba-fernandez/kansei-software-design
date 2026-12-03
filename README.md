# Kansei Software Design — a Claude Skill

A skill that teaches Claude to design software, interfaces and brands through **Kansei Engineering**: the Japanese method that turns emotions and impressions into measurable design parameters.

Instead of "make it look modern", the skill makes Claude:

1. Define a target **Kansei profile** (the emotions the product should produce) on Semantic Differential (SD) scales.
2. Translate that profile into concrete decisions, drawing on Japanese aesthetics: **Ma** (negative space), **Shibui** (quiet restraint), **Mincho vs Gothic** typography.
3. Make the design measurable: rate variants with SD scales and compare them against the target.

## Structure

```
kansei-software-design/
├── SKILL.md                          ← main instructions
├── references/
│   ├── kansei_mathematics.md         ← correlation formulas and SD scales
│   └── japanese_aesthetic_matrix.md  ← Ma, Shibui, Mincho vs Gothic
├── scripts/
│   └── evaluate_kansei_matrix.py     ← SD profiles, deviations, correlation, radar
├── examples/
│   └── sample_ratings.json
└── tests/
    └── comparison_protocol.md        ← with-skill vs without-skill test
```

## Install

**Claude Code**
```bash
git clone https://github.com/seba-fernandez/kansei-software-design ~/.claude/skills/kansei-software-design
```

**Claude.ai**: zip the folder and upload it under Settings → Capabilities → Skills.

## Evaluator script

Python 3.8+, standard library only. `matplotlib` is only needed for the PNG radar.

```bash
python scripts/evaluate_kansei_matrix.py examples/sample_ratings.json
python scripts/evaluate_kansei_matrix.py examples/sample_ratings.json --plot radar.png
python scripts/evaluate_kansei_matrix.py examples/sample_ratings.json --json
```

Per variant it reports the mean and SD per adjective pair, the deviation from the target, the Euclidean distance and the Pearson correlation with the target profile.

## Origin

Built from a curated research corpus on Kansei Engineering, Japanese aesthetics and skill design, distilled with NotebookLM.

## License

MIT, see [LICENSE](LICENSE).
