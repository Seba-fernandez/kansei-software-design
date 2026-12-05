#!/usr/bin/env python3
"""
evaluate_kansei_matrix.py - compare design variants against a target Kansei profile.

Input: Semantic Differential (SD) ratings given by REAL evaluators to one or
more design variants on bipolar Kansei word pairs. Do not feed it scores
invented or "simulated" by a language model and report them as measurements.

Per variant and Kansei word it reports:
  - mean and standard deviation across evaluators
  - deviation of the mean from the target (sign = towards which pole)
  - MAE: mean |target - rating| across evaluators
Per variant: overall MAE, Euclidean distance and Pearson r with the target.
Variants are ranked by overall MAE (lower = closer to the target).

There are no normative MAE thresholds in the Kansei Engineering literature,
so nothing is labelled "optimal" or "critical" unless you pass your own
bands with --thresholds LOW HIGH (in scale points). To decide whether two
variants really differ, use ANOVA / Kruskal-Wallis (references/evaluation_math.md).

Input JSON (see examples/sample_ratings.json):
{
  "scale": [1, 7],                    # min, max of the SD scale (default 1-7)
  "pairs": ["evidente - misterioso", ...],   # left pole = min, right pole = max
  "target": [6, 7, ...],              # desired score per pair
  "variants": {
    "A": [[5, 6, ...], [6, 7, ...]],  # one list per evaluator
    "B": [[...]]
  }
}

Usage:
  python evaluate_kansei_matrix.py ratings.json
  python evaluate_kansei_matrix.py ratings.json --thresholds 1 2
  python evaluate_kansei_matrix.py ratings.json --plot radar.png   # needs matplotlib
  python evaluate_kansei_matrix.py ratings.json --json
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
    lo, hi = data.get("scale", [1, 7])
    pairs, target = data["pairs"], data["target"]
    n = len(pairs)
    if len(target) != n:
        sys.exit(f"target has {len(target)} values, expected {n}")
    if any(not lo <= t <= hi for t in target):
        sys.exit(f"target value outside scale {lo}-{hi}")
    for name, rows in data["variants"].items():
        if not rows:
            sys.exit(f"variant {name} has no evaluators")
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
        dev = [m - t for m, t in zip(means, target)]
        mae = [statistics.fmean(abs(t - v) for v in c) for c, t in zip(cols, target)]
        results[name] = {
            "evaluators": len(rows),
            "means": means,
            "sd": [statistics.stdev(c) if len(c) > 1 else 0.0 for c in cols],
            "deviation": dev,
            "mae": mae,
            "mae_overall": statistics.fmean(mae),
            "euclidean_distance": math.sqrt(sum(d * d for d in dev)),
            "pearson_r": pearson(means, target),
        }
    return results


def band(value, thresholds):
    if not thresholds:
        return ""
    low, high = thresholds
    if value <= low:
        return "within"
    if value <= high:
        return "refine"
    return "rework"


def bar(value, lo, hi, width=21):
    pos = round((value - lo) / (hi - lo) * (width - 1))
    return "".join("●" if i == pos else "─" for i in range(width))


def print_report(data, results, lo, hi, thresholds):
    pairs, target = data["pairs"], data["target"]
    w = max(len(p) for p in pairs)
    for name, r in sorted(results.items(), key=lambda kv: kv[1]["mae_overall"]):
        print(f"\n=== Variant {name}  (n={r['evaluators']}) ===")
        print(f"{'pair':<{w}}  {'mean':>5} {'sd':>5} {'target':>6} {'dev':>6} {'MAE':>5}  profile")
        for p, m, s, t, d, e in zip(pairs, r["means"], r["sd"], target, r["deviation"], r["mae"]):
            print(f"{p:<{w}}  {m:5.2f} {s:5.2f} {t:6.2f} {d:+6.2f} {e:5.2f}  {bar(m, lo, hi)}  {band(e, thresholds)}")
        print(f"Overall MAE: {r['mae_overall']:.2f}  {band(r['mae_overall'], thresholds)}")
        print(f"Euclidean distance to target: {r['euclidean_distance']:.2f}")
        print(f"Pearson r with target: {r['pearson_r']:.3f}")
    ranking = sorted(results, key=lambda k: results[k]["mae_overall"])
    print("\nRanking by overall MAE (closest first): " + " > ".join(ranking))
    if thresholds:
        print(f"Bands (user-defined, not a Kansei norm): within <= {thresholds[0]:g} < refine <= {thresholds[1]:g} < rework")
    print("To test whether variants differ significantly, use ANOVA or Kruskal-Wallis (references/evaluation_math.md).")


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
    ap.add_argument("ratings", help="JSON file with SD ratings from real evaluators")
    ap.add_argument("--thresholds", nargs=2, type=float, metavar=("LOW", "HIGH"),
                    help="your own MAE bands in scale points (no normative values exist)")
    ap.add_argument("--plot", metavar="PNG", help="save a radar chart (needs matplotlib)")
    ap.add_argument("--json", action="store_true", help="print results as JSON")
    args = ap.parse_args()
    if args.thresholds and args.thresholds[0] > args.thresholds[1]:
        sys.exit("--thresholds: LOW must be <= HIGH")

    data, lo, hi = load(args.ratings)
    results = evaluate(data)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        print_report(data, results, lo, hi, args.thresholds)
    if args.plot:
        plot(data, results, lo, hi, args.plot)


if __name__ == "__main__":
    main()
