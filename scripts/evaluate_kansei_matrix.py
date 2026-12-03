#!/usr/bin/env python3
"""
evaluate_kansei_matrix.py — Kansei / Semantic Differential (SD) evaluator.

Takes SD ratings of one or more design variants on bipolar adjective pairs
(e.g. "frío - cálido") and compares each variant against a target Kansei
profile.

Per variant it reports:
  - mean and standard deviation per adjective pair (across evaluators)
  - deviation from the target (mean - target)
  - MAE per pair: mean |target - rating| across evaluators, classified with
    the gap thresholds of references/kansei_mathematics.md:
      MAE <= 10       optimal alignment
      10 < MAE <= 20  moderate deviation (refine motion / type contrast)
      MAE > 20        critical Kansei Gap (restructure Ma, Bézier, colour)
    (thresholds are 10% and 20% of the scale range, so they also work on
    scales other than 0-100)
  - Euclidean distance to the target profile (lower = closer)
  - Pearson correlation with the target profile (shape similarity)
  - a text radar (always) and a PNG radar (optional, needs matplotlib)

Input JSON:
{
  "scale": [0, 100],                     # min, max of the SD scale
  "pairs": ["frío - cálido", ...],       # left = low, right = high
  "target": [70, 20, ...],               # desired score per pair
  "variants": {
    "A": [[60, 30, ...], [75, 25, ...]], # one list per evaluator
    "B": [[...]]
  }
}

Usage:
  python evaluate_kansei_matrix.py ratings.json
  python evaluate_kansei_matrix.py ratings.json --plot radar.png
  python evaluate_kansei_matrix.py ratings.json --json        # machine-readable
"""
import argparse
import json
import math
import statistics
import sys


def pearson(x, y):
    mx, my = statistics.fmean(x), statistics.fmean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return num / den if den else float("nan")


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    lo, hi = data.get("scale", [0, 100])
    pairs, target = data["pairs"], data["target"]
    n = len(pairs)
    if len(target) != n:
        sys.exit(f"target has {len(target)} values, expected {n}")
    for name, rows in data["variants"].items():
        for i, row in enumerate(rows):
            if len(row) != n:
                sys.exit(f"variant {name}, evaluator {i}: {len(row)} values, expected {n}")
            if any(not lo <= v <= hi for v in row):
                sys.exit(f"variant {name}, evaluator {i}: value outside scale {lo}-{hi}")
    return data, lo, hi


def evaluate(data):
    target = data["target"]
    results = {}
    for name, rows in data["variants"].items():
        cols = list(zip(*rows))
        means = [statistics.fmean(c) for c in cols]
        sds = [statistics.stdev(c) if len(c) > 1 else 0.0 for c in cols]
        dev = [m - t for m, t in zip(means, target)]
        mae = [statistics.fmean(abs(t - v) for v in c) for c, t in zip(cols, target)]
        results[name] = {
            "means": means,
            "sd": sds,
            "deviation": dev,
            "mae": mae,
            "mae_overall": statistics.fmean(mae),
            "euclidean_distance": math.sqrt(sum(d * d for d in dev)),
            "pearson_r": pearson(means, target),
            "evaluators": len(rows),
        }
    return results


def bar(value, lo, hi, width=21):
    pos = round((value - lo) / (hi - lo) * (width - 1))
    return "".join("●" if i == pos else "─" for i in range(width))


def classify(mae, lo, hi):
    span = hi - lo
    if mae <= 0.10 * span:
        return "✓ optimal"
    if mae <= 0.20 * span:
        return "~ moderate"
    return "⚠ KANSEI GAP"


def print_report(data, results, lo, hi):
    pairs, target = data["pairs"], data["target"]
    w = max(len(p) for p in pairs)
    for name, r in sorted(results.items(), key=lambda kv: kv[1]["mae_overall"]):
        print(f"\n=== Variant {name}  (n={r['evaluators']}) ===")
        print(f"{'pair':<{w}}  {'mean':>6} {'sd':>5} {'target':>6} {'dev':>6} {'MAE':>5}  {'profile':<21}  status")
        for p, m, s, t, d, e in zip(pairs, r["means"], r["sd"], target, r["deviation"], r["mae"]):
            print(f"{p:<{w}}  {m:6.1f} {s:5.1f} {t:6.1f} {d:+6.1f} {e:5.1f}  {bar(m, lo, hi)}  {classify(e, lo, hi)}")
        print(f"Overall MAE:                  {r['mae_overall']:.2f}  ({classify(r['mae_overall'], lo, hi)})")
        print(f"Euclidean distance to target: {r['euclidean_distance']:.3f}")
        print(f"Pearson r with target:        {r['pearson_r']:.3f}")
    best = min(results, key=lambda k: results[k]["mae_overall"])
    print(f"\nClosest to target Kansei profile (lowest MAE): {best}")
    print("~ refine microinteractions / type contrast · ⚠ restructure Property Space (SKILL.md, Step 2)")


def plot(data, results, lo, hi, out):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        sys.exit("--plot needs matplotlib: pip install matplotlib")
    pairs = data["pairs"]
    n = len(pairs)
    angles = [i / n * 2 * math.pi for i in range(n)] + [0]
    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw={"polar": True})
    series = {"target": data["target"], **{k: v["means"] for k, v in results.items()}}
    for label, vals in series.items():
        vals = list(vals) + [vals[0]]
        style = {"linestyle": "--", "color": "black"} if label == "target" else {}
        ax.plot(angles, vals, label=label, linewidth=1.5, **style)
        if label != "target":
            ax.fill(angles, vals, alpha=0.08)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(pairs, fontsize=8)
    ax.set_ylim(lo, hi)
    ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.1))
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    print(f"Radar saved to {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ratings", help="JSON file with SD ratings")
    ap.add_argument("--plot", metavar="PNG", help="save a radar chart (needs matplotlib)")
    ap.add_argument("--json", action="store_true", help="print results as JSON")
    args = ap.parse_args()

    data, lo, hi = load(args.ratings)
    results = evaluate(data)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        print_report(data, results, lo, hi)
    if args.plot:
        plot(data, results, lo, hi, args.plot)


if __name__ == "__main__":
    main()
