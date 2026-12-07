#!/usr/bin/env python3
"""
qt1_synthesis.py - Hayashi's Quantification Theory Type I (QT1) for Kansei synthesis.

Links CATEGORICAL design properties (items and their categories, e.g.
corner radius: 0px / 8px / 20px) with CONTINUOUS Kansei scores (mean SD
rating of each design variant, from REAL evaluators).

QT1 is multiple linear regression on dummy variables. For each Kansei word it
reports:
  - category scores: how much each category pushes the score (centred so the
    weighted mean inside each item is 0)
  - range per item: max - min category score (how much the item matters)
  - partial correlation per item: its influence controlling for the others
  - multiple correlation R and R^2 of the model

Requirement: more design variants than model parameters
(1 + sum over items of (categories - 1)), and every category used at least once.

Input JSON (see examples/sample_qt1.json):
{
  "scale": [1, 7],
  "kansei_words": ["impreciso - preciso", "inerte - vivo"],
  "items": {"radio": ["0px", "8px", "20px"], "movimiento": ["rapido", "lento"]},
  "samples": [
    {"id": "V1", "design": {"radio": "0px", "movimiento": "rapido"}, "ratings": [6.1, 3.2]},
    ...
  ]
}

Usage:
  python qt1_synthesis.py data.json
  python qt1_synthesis.py data.json --json
"""
import argparse
import json
import math
import statistics
import sys


def lstsq(X, y):
    """Least squares via normal equations and Gauss-Jordan with partial pivoting."""
    p = len(X[0])
    A = [[sum(r[i] * r[j] for r in X) for j in range(p)] + [sum(r[i] * v for r, v in zip(X, y))]
         for i in range(p)]
    for c in range(p):
        piv = max(range(c, p), key=lambda r: abs(A[r][c]))
        if abs(A[piv][c]) < 1e-10:
            raise ValueError("design is not identifiable (collinear items or unused category)")
        A[c], A[piv] = A[piv], A[c]
        f = A[c][c]
        A[c] = [v / f for v in A[c]]
        for r in range(p):
            if r != c and A[r][c]:
                g = A[r][c]
                A[r] = [a - g * b for a, b in zip(A[r], A[c])]
    return [A[i][p] for i in range(p)]


def residuals(y, cols):
    """Residuals of y regressed on cols (with intercept)."""
    X = [[1.0] + [c[k] for c in cols] for k in range(len(y))]
    b = lstsq(X, y)
    return [v - sum(bi * xi for bi, xi in zip(b, row)) for v, row in zip(y, X)]


def corr(a, b):
    ma, mb = statistics.fmean(a), statistics.fmean(b)
    num = sum((x - ma) * (z - mb) for x, z in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((z - mb) ** 2 for z in b))
    return num / den if den > 1e-12 else float("nan")


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    items, samples, words = data["items"], data["samples"], data["kansei_words"]
    n_params = 1 + sum(len(c) - 1 for c in items.values())
    if len(samples) <= n_params:
        sys.exit(f"{len(samples)} variants for {n_params} parameters: QT1 needs more variants than parameters")
    for s in samples:
        for item, cats in items.items():
            if s["design"].get(item) not in cats:
                sys.exit(f"variant {s.get('id')}: item '{item}' has no valid category")
        if len(s["ratings"]) != len(words):
            sys.exit(f"variant {s.get('id')}: {len(s['ratings'])} ratings, expected {len(words)}")
    for item, cats in items.items():
        used = {s["design"][item] for s in samples}
        missing = [c for c in cats if c not in used]
        if missing:
            sys.exit(f"item '{item}': categories never used in any variant: {missing}")
    return data


def qt1(data, w):
    items, samples = data["items"], data["samples"]
    y = [s["ratings"][w] for s in samples]
    N = len(samples)
    # dummy coding, first category of each item as reference
    X = []
    for s in samples:
        row = [1.0]
        for item, cats in items.items():
            row += [1.0 if s["design"][item] == c else 0.0 for c in cats[1:]]
        X.append(row)
    b = lstsq(X, y)
    # category scores centred within each item (weighted by frequency)
    scores, k = {}, 1
    for item, cats in items.items():
        raw = {cats[0]: 0.0}
        for c in cats[1:]:
            raw[c] = b[k]
            k += 1
        freq = {c: sum(1 for s in samples if s["design"][item] == c) for c in cats}
        centre = sum(raw[c] * freq[c] for c in cats) / N
        scores[item] = {c: raw[c] - centre for c in cats}
    ybar = statistics.fmean(y)
    item_cols = {item: [scores[item][s["design"][item]] for s in samples] for item in items}
    pred = [ybar + sum(item_cols[i][n] for i in items) for n in range(N)]
    R = corr(y, pred)
    partial = {}
    for item in items:
        others = [item_cols[o] for o in items if o != item]
        if others:
            partial[item] = corr(residuals(y, others), residuals(item_cols[item], others))
        else:
            partial[item] = corr(y, item_cols[item])
    return {
        "constant": ybar,
        "category_scores": scores,
        "range": {i: max(v.values()) - min(v.values()) for i, v in scores.items()},
        "partial_correlation": partial,
        "R": R,
        "R2": R * R,
        "n_variants": N,
    }


def bar(v, scale):
    width = 10
    n = min(width, round(abs(v) / scale * width)) if scale else 0
    return ("·" * (width - n) + "█" * n + "|" + " " * width) if v < 0 else (" " * width + "|" + "█" * n + "·" * (width - n))


def print_report(data, results):
    for word, r in zip(data["kansei_words"], results):
        print(f"\n=== {word}  (n={r['n_variants']} variants, constant {r['constant']:.2f}) ===")
        scale = max(abs(v) for cats in r["category_scores"].values() for v in cats.values()) or 1
        lw = max(len(c) for cats in r["category_scores"].values() for c in cats)
        for item in sorted(r["range"], key=lambda i: -r["range"][i]):
            print(f"{item}  range {r['range'][item]:.2f}  partial r {r['partial_correlation'][item]:+.3f}")
            for cat, v in r["category_scores"][item].items():
                print(f"    {cat:<{lw}}  {v:+6.2f}  {bar(v, scale)}")
        print(f"R = {r['R']:.3f}   R² = {r['R2']:.3f}")
    print("\nPositive category score = pushes towards the right pole of the pair.")
    print("Items sorted by range (most influential first).")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", help="JSON with items, variants and mean Kansei ratings from real evaluators")
    ap.add_argument("--json", action="store_true", help="print results as JSON")
    args = ap.parse_args()
    data = load(args.data)
    try:
        results = [qt1(data, w) for w in range(len(data["kansei_words"]))]
    except ValueError as e:
        sys.exit(str(e))
    if args.json:
        print(json.dumps(dict(zip(data["kansei_words"], results)), indent=2, ensure_ascii=False))
    else:
        print_report(data, results)


if __name__ == "__main__":
    main()
