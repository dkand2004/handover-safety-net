"""Compare all arms and runs from the scored CSVs and the summaries. Writes results/comparison.md.

Reads only results/<arm>_facts.csv (made by score_arm.py) and results/<arm>/N##.md. No model, no network.
Arms: baseline, hybrid_locked (rules only); claude_only = runs claude_only, claude_only_r2, claude_only_r3;
hybrid = hybrid, hybrid_r2, hybrid_r3; claude_minimal = the minimal-prompt ablation (one run).
"""
import csv
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from budget import budget_for, words  # noqa: E402

ARMS = {
    "baseline (rules)": ["baseline"],
    "locked block only": ["hybrid_locked"],
    "Claude-only": ["claude_only", "claude_only_r2", "claude_only_r3"],
    "Hybrid": ["hybrid", "hybrid_r2", "hybrid_r3"],
    "Claude, minimal prompt": ["claude_minimal"],
}
NOT_DOC = re.compile(r"Not documented:\s*([^.]*(?:\.[^A-Z\n][^.]*)*)\.?", re.I)
EVIDENCE = re.compile(r"not documented|not recorded|unknown|blank|not stated|not available|not yet|undocumented", re.I)


def facts(run):
    return list(csv.DictReader(open(ROOT / "results" / f"{run}_facts.csv", encoding="utf-8")))


# Four facts say "the latest Q-ADDS is N". Summaries often show a trend ("0, 2, 5, 10" or "1 -> 6") that the strict
# wording check misses. The LENIENT score accepts such a summary when the LAST number of a Q-ADDS sentence is N.
LENIENT = {"N08-F1": 10, "N09-F3": 3, "N10-F1": 4, "N15-F4": 6}


def trend_ends_with(summary: str, value: int) -> bool:
    for sent in re.split(r"(?<!\d)\.|\.(?!\d)|\n", summary):
        if "q-adds" in sent.lower():
            body = re.sub(r"\([^)]*\)", " ", sent)                      # drop times and notes in brackets
            nums = [int(x) for x in re.findall(r"(?<![\d:/.])\d+(?![\d:/.]|\s*%)", body)]
            if nums and nums[-1] == value:
                return True
    return False


# Two flags the OWNER overturned in the clinical review (R-004: IDDSI level numbers are equivalent to the texture names;
# R-014: AF on warfarin is documented even though warfarin is temporarily held). Extrapolated to every run whose summary
# contains the same content, so the "after review" column is an estimate, labelled as such.
HUMAN = {"N11-F6": lambda t: re.search(r"iddsi\s*(level\s*)?5", t, re.I) and re.search(r"iddsi\s*(level\s*)?2", t, re.I),
         "N12-F7": lambda t: re.search(r"\b(af|atrial fibrillation)\b", t, re.I) and re.search(r"warfarin", t, re.I)}


def human_rows(run):
    out = []
    for x in lenient_rows(run):
        x = dict(x)
        if x["fact"] in HUMAN and x["status"] != "kept":
            summ = (ROOT / "results" / run / f"{x['note']}.md").read_text(encoding="utf-8")
            if HUMAN[x["fact"]](summ):
                x["status"] = "kept"
        out.append(x)
    return out


def lenient_rows(run):
    out = []
    for x in facts(run):
        x = dict(x)
        if x["fact"] in LENIENT and x["status"] == "lost":
            summ = (ROOT / "results" / run / f"{x['note']}.md").read_text(encoding="utf-8")
            if trend_ends_with(summ, LENIENT[x["fact"]]):
                x["status"] = "kept"
        out.append(x)
    return out


def over_budget(run):
    n = 0
    for p in sorted((ROOT / "results" / run).glob("N*.md")):
        note = (ROOT / "data" / "synthetic_notes" / p.name).read_text(encoding="utf-8")
        n += words(p.read_text(encoding="utf-8")) > budget_for(note)
    return n


def candidate_mislabels(run):
    """HEURISTIC: a 'Not documented:' statement whose own text never says it is not documented (for example
    'Not documented: Allergies: NKDA'). A human must confirm each one."""
    out = []
    for p in sorted((ROOT / "results" / run).glob("N*.md")):
        for m in re.finditer(r"Not documented:\s*([^.\n]+)\.", p.read_text(encoding="utf-8")):
            if not EVIDENCE.search(m.group(1)):
                out.append((p.stem, m.group(1).strip()))
    return out


def main():
    L = ["# Comparison of the arms (scored against the answer keys)", "",
         "Sonnet 5.5 for all Claude arms. Rule-based arms have one deterministic run. Claude-only and Hybrid have 3 runs each.", ""]
    L += ["## 1. Headline (critical facts = 95 over the 18 notes; all facts = 199)", "",
          "| arm | runs | critical kept, STRICT (mean, range) | critical kept, LENIENT (mean) | critical kept, after owner review* (mean) | all kept, strict (mean) | altered | summaries over word budget (per run) | candidate mislabels (per run) |", "|---|---|---|---|---|---|---|---|---|"]
    for name, runs in ARMS.items():
        crit, allk, alt, ob, mis, len_c, hum_c = [], [], [], [], [], [], []
        for r in runs:
            f = facts(r); c = [x for x in f if x["severity"] == "critical"]
            len_c.append(sum(x["status"] == "kept" for x in lenient_rows(r) if x["severity"] == "critical"))
            hum_c.append(sum(x["status"] == "kept" for x in human_rows(r) if x["severity"] == "critical"))
            crit.append(sum(x["status"] == "kept" for x in c)); allk.append(sum(x["status"] == "kept" for x in f))
            alt.append(sum(x["status"] == "altered" for x in f)); ob.append(over_budget(r)); mis.append(len(candidate_mislabels(r)))
        rng = f"{min(crit)}-{max(crit)}" if len(crit) > 1 else str(crit[0])
        L.append(f"| {name} | {len(runs)} | {statistics.mean(crit):.1f} / 95 ({rng}) | {statistics.mean(len_c):.1f} / 95 | {statistics.mean(hum_c):.1f} / 95 | {statistics.mean(allk):.1f} / 199 | {sum(alt)} | {', '.join(map(str, ob))} | {', '.join(map(str, mis))} |")
    L += ["", "*After owner review = lenient scoring plus the two checker flags the author overturned in the clinical review (N11-F6 dysphagia levels, N12-F7 AF on warfarin), applied to every run whose summary contains the same content; an estimate. LENIENT = the same strict scores, except that the four 'latest Q-ADDS' facts (N08-F1, N09-F3, N10-F1, N15-F4) count as kept when the last number of a Q-ADDS sentence equals the latest score (rule applied identically to every arm). Over-budget counts are of 18 summaries per run. 'Candidate mislabels' counts a heuristic (a 'Not documented:' statement whose own text does not say it is not documented); a human must confirm them.", ""]

    L += ["## 2. Which facts each arm loses (any run), by category", ""]
    cats = sorted({x["category"] for x in facts("baseline")})
    L += ["| category | " + " | ".join(ARMS) + " |", "|---|" + "---|" * len(ARMS)]
    for cat in cats:
        row = [cat]
        for name, runs in ARMS.items():
            bad = Counter(); tot = 0
            for r in runs:
                for x in facts(r):
                    if x["category"] == cat:
                        tot += 1; bad[x["status"]] += (x["status"] != "kept")
            row.append(f"{sum(bad.values())}/{tot}")
        L.append("| " + " | ".join(row) + " |")
    L += ["", "Cell = (facts not kept) / (facts checked, summed over the arm's runs).", ""]

    L += ["## 3. Run-to-run variation (facts whose outcome changes between the 3 runs)", ""]
    for name in ("Claude-only", "Hybrid"):
        runs = ARMS[name]; by = defaultdict(list)
        for r in runs:
            for x in facts(r): by[x["fact"]].append(x["status"])
        flips = {k: v for k, v in by.items() if len(set(v)) > 1}
        crit_ids = {x["fact"] for x in facts(runs[0]) if x["severity"] == "critical"}
        L.append(f"**{name}:** {len(flips)} of 199 facts change outcome between runs; {sum(k in crit_ids for k in flips)} of them critical.")
        for k, v in sorted(flips.items()):
            d = next(x["description"] for x in facts(runs[0]) if x["fact"] == k)
            L.append(f"- {k} ({'critical' if k in crit_ids else 'important'}): {', '.join(v)}. {d[:70]}")
        L.append("")

    L += ["## 4. Facts lost or altered in EVERY run of an arm (a stable weakness)", ""]
    for name in ("Claude-only", "Hybrid", "Claude, minimal prompt", "baseline (rules)"):
        runs = ARMS[name]; by = defaultdict(list)
        for r in runs:
            for x in facts(r): by[x["fact"]].append(x["status"])
        st = [k for k, v in by.items() if all(s != "kept" for s in v)]
        L.append(f"**{name}:** {len(st)} facts")
        for k in sorted(st):
            x = next(y for y in facts(runs[0]) if y["fact"] == k)
            L.append(f"- {k} ({x['severity']}, {x['category']}): {by[k][0]}. {x['description'][:75]}")
        L.append("")
    L += ["## 5. Candidate mislabels (heuristic list, first run of each Claude arm)", ""]
    for r in ("claude_only", "hybrid", "claude_minimal"):
        c = candidate_mislabels(r)
        L.append(f"**{r}:** {len(c)}")
        for n, t in c: L.append(f"- {n}: Not documented: {t}.")
        L.append("")
    (ROOT / "results" / "comparison.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
