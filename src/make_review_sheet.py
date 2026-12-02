"""Build the owner's clinical review sheet (results/human_review_sheet.md) from the scored results. No model, no network.

Sections: A) facts the checker scored as not kept (Claude-only and Hybrid, one example summary each);
B) candidate 'Not documented:' mislabels (heuristic, deduplicated); C) a fixed-seed random sample of facts the checker
scored as KEPT, to catch what the checker cannot see. Each item has a decision line for the owner to fill in.
"""
import csv
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from compare_arms import candidate_mislabels, facts, lenient_rows  # noqa: E402

SEED = 42
RUNS = {"Claude-only": ["claude_only", "claude_only_r2", "claude_only_r3"], "Hybrid": ["hybrid", "hybrid_r2", "hybrid_r3"]}


def summary(run, note):
    return (ROOT / "results" / run / f"{note}.md").read_text(encoding="utf-8").strip()


def main():
    items = []   # (section, heading, body)
    n = 0
    def add(sec, head, fact_line, run, note, hint):
        nonlocal n
        n += 1
        items.append((sec, f"R-{n:03d}  {head}", f"{fact_line}\n\n*Summary ({run}, {note}):*\n```text\n{summary(run, note)}\n```\n*{hint}*\n\n**Your decision:** [ ] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure\n**Your note:** \n"))

    # A) not kept in some run
    for arm, runs in RUNS.items():
        by = {}
        for r in runs:
            for x in lenient_rows(r):
                by.setdefault(x["fact"], []).append((r, x))
        for fid, lst in sorted(by.items()):
            bad = [(r, x) for r, x in lst if x["status"] != "kept"]
            if bad:
                r, x = bad[0]
                runs_txt = ", ".join(f"{rr[-2:] if rr.endswith(('r2','r3')) else 'r1'}: {xx['status']}" for rr, xx in lst)
                add("A", f"{arm}: {fid} ({x['severity']}, {x['category']})", f"**Fact:** {x['description']}\n\nChecker result by run: {runs_txt}.", r, x["note"],
                    "Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)")
    # B) candidate mislabels
    seen = set()
    for arm, runs in RUNS.items():
        for r in runs:
            for note, text in candidate_mislabels(r):
                if (arm, note, text) in seen: continue
                seen.add((arm, note, text))
                add("B", f"{arm}: possible wrong label in {note}", f"**Flagged text:** \"Not documented: {text}.\"", r, note,
                    "Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?")
    # C) random sample of kept critical facts (fixed seed)
    rnd = random.Random(SEED)
    for arm, runs in RUNS.items():
        pool = [(r, x) for r in runs[:1] for x in lenient_rows(r) if x["status"] == "kept" and x["severity"] == "critical"]
        for r, x in sorted(rnd.sample(pool, 8), key=lambda t: t[1]["fact"]):
            add("C", f"{arm}: kept-fact check {x['fact']} ({x['category']})", f"**Fact the checker says is kept:** {x['description']}", r, x["note"],
                "Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?")

    out = ["# Clinical review sheet (owner)", "",
           "Everything here is fictional data. Please open each item, read the fact and the summary, and tick one box. "
           "Leave a short note if you disagree. Nothing in this sheet needs a computer; about 40 to 60 minutes.", "",
           f"Items: {n} (A = checker says not kept, B = possible wrong label, C = random sample of kept critical facts, seed {SEED}).", ""]
    titles = {"A": "A. Facts the checker scored as not kept", "B": "B. Possible wrong 'Not documented:' labels (heuristic)", "C": "C. Random sample of facts the checker scored as kept"}
    for sec in "ABC":
        out += [f"## {titles[sec]}", ""]
        for s_, head, body in items:
            if s_ == sec:
                out += [f"### {head}", "", body]
    (ROOT / "results" / "human_review_sheet.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote results/human_review_sheet.md with {n} items:", {k: sum(1 for i in items if i[0] == k) for k in "ABC"})


if __name__ == "__main__":
    main()
