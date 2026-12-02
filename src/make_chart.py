"""Draw the main results chart (results/critical_facts_by_arm.png) from the scored CSVs. Needs matplotlib.

One chart, one message: how many of the 95 critical facts each arm kept (strict scoring). Bars start at zero; the two arms
with repeated runs show their lowest-to-highest range as a thin whisker. Grey = rules only (no model); blue = uses Claude.
Colours are labelled directly (no legend needed); values are printed on the bars.
"""
import csv
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ARMS = [("Locked block only (rules)", ["hybrid_locked"], False), ("Rule-based baseline", ["baseline"], False),
        ("Claude, minimal prompt", ["claude_minimal"], True), ("Claude-only (3 runs)", ["claude_only", "claude_only_r2", "claude_only_r3"], True),
        ("Hybrid: rules lock + Claude (3 runs)", ["hybrid", "hybrid_r2", "hybrid_r3"], True)]
INK, MUTED, GRID, GREY, BLUE = "#191919", "#666666", "#e6e6e6", "#9a9a9a", "#257de0"


def crit_kept(run):
    rows = [r for r in csv.DictReader(open(ROOT / "results" / f"{run}_facts.csv", encoding="utf-8")) if r["severity"] == "critical"]
    return sum(r["status"] == "kept" for r in rows), len(rows)


def main():
    data = []
    for name, runs, uses in ARMS:
        vals = [crit_kept(r)[0] for r in runs]; total = crit_kept(runs[0])[1]
        data.append((name, statistics.mean(vals), min(vals), max(vals), total, uses))
    fig, ax = plt.subplots(figsize=(9, 4.2), dpi=200)
    fig.patch.set_facecolor("white"); ax.set_facecolor("white")
    y = list(range(len(data)))
    for i, (name, mean, lo, hi, total, uses) in zip(y, data):
        ax.barh(i, mean, height=0.55, color=BLUE if uses else GREY, edgecolor="white", linewidth=2)
        if hi != lo:
            ax.plot([lo, hi], [i, i], color=INK, linewidth=1.4, solid_capstyle="butt")
            ax.plot([lo, lo], [i - 0.12, i + 0.12], color=INK, linewidth=1.4); ax.plot([hi, hi], [i - 0.12, i + 0.12], color=INK, linewidth=1.4)
        label = f"{mean:.1f}" if hi != lo else f"{int(mean)}"
        ax.text(max(hi, mean) + 1.8, i, f"{label} of {total}" + (f"  (range {lo} to {hi})" if hi != lo else ""), va="center", ha="left", fontsize=9, color=INK)
    ax.set_yticks(y); ax.set_yticklabels([d[0] for d in data], fontsize=9.5, color=INK)
    ax.set_xlim(0, 128); ax.set_xticks([0, 25, 50, 75, 95]); ax.set_xticklabels(["0", "25", "50", "75", "95 (all)"], fontsize=8.5, color=MUTED)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(axis="y", length=0); ax.tick_params(axis="x", length=0)
    ax.set_xlabel("Critical facts kept (out of 95, over 18 synthetic ward notes)", fontsize=9, color=MUTED, labelpad=8)
    fig.suptitle("Critical safety facts kept in the handover summary, by approach", x=0.02, ha="left", fontsize=12.5, color=INK, fontweight="bold", y=0.985, va="top")
    fig.text(0.02, 0.885, "Grey = rules only (no model). Blue = uses Claude Sonnet 5.5. Whisker = lowest to highest of 3 runs. Strict scoring.", fontsize=8.5, color=MUTED, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    out = ROOT / "results" / "critical_facts_by_arm.png"
    fig.savefig(out, facecolor="white"); print("wrote", out)


if __name__ == "__main__":
    main()
