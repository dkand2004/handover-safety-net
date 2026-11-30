"""Hybrid arm, step 1 and 3: LOCK the safety items verbatim, and PATCH anything missing from the final summary.

Design (decision 5A): rules pull allergies, ARP, weight, doses with last-given times, pending items and uncertain
diagnoses out of the note word for word and put them in a locked block. Claude (step 2, not in this file) writes
only the narrative around the block. A final rule pass checks that every locked item is still present and re-adds
any that are missing.

Leakage rule: this file never reads the answer keys; the rules use the note's own layout and the same kind of generic
vocabulary as the baseline. The only edit made to locked text is a safe notation fix: "20 U" becomes "20 units".
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from baseline import banner, field, section, sentences, table  # noqa: E402
from budget import budget_for, words  # noqa: E402
from check_facts import norm  # noqa: E402

LOCK_SHARE = 0.70          # the locked block may use at most 70% of the word budget, so Claude always has room to write
UNCERTAIN = re.compile(r"\?|suspected|not yet confirmed|not confirmed|unclear|differential|queried|to exclude|r/o|possible", re.I)
PENDING = re.compile(r"pending|awaiting|awaited|not yet|requested|due |held|withheld|hold|remain|recommence|restart|planned|"
                     r"plan |review|to be |sent|nbm|precaution|removal|stays|continue", re.I)


def fix_notation(text: str) -> str:
    """'20 U' -> '20 units' (the abbreviation 'U' is on the error-prone list); nothing else is changed."""
    return re.sub(r"\b(\d+(?:\.\d+)?)\s*U\b(?!\w)", r"\1 units", text)


def lock_items(note: str):
    """Return the locked items as dicts: id, section, priority (1 = kept first), text."""
    b = banner(note)
    notes = section(note, "Note")
    entries = [e.strip() for e in re.split(r"\n(?=\[\d)", notes) if e.strip()]
    hdr, obs = table(section(note, "Observations"))
    mh, meds = table(section(note, "Medications"))
    plan = [l.lstrip("- ").strip() for l in section(note, "Pending / plan").splitlines() if l.strip().startswith("-")]
    weight = b.get("WEIGHT", "")
    if not weight or weight.strip("() ").lower() == "blank":
        m = re.search(r"(?:wt|weight)\s*:?\s*([\d.]+)\s*kg", note, re.I)
        weight = f"{m.group(1)} kg" if m else "not documented"

    items = [
        ("id", "I", 1, f"{b.get('PATIENT','')}, {b.get('AGE/SEX','')}, {b.get('WARD / BED','')}."),
        ("arp", "S", 1, f"ARP/resuscitation (current, from the record header): {field(b,'ARP / RESUSCITATION STATUS')}."),
        ("allergy", "B", 1, f"Allergies: {field(b,'ALLERGIES / ADVERSE REACTIONS')}."),
        ("weight", "B", 1, f"Weight: {weight}."),
    ]
    for i, r in enumerate(meds):
        d = dict(zip((h.lower() for h in mh), r))
        t = f"{d.get('drug','')} {d.get('dose','')} {d.get('route','')} {d.get('frequency','')} {d.get('regular/prn','')}; last given {d.get('last given','')}."
        items.append((f"med{i}", "A", 2, re.sub(r"\s+", " ", t)))
    seen = set()
    for ei, e in enumerate(entries):
        for s in sentences(re.sub(r"^\[[^\]]*\]\s*", "", e)):
            if UNCERTAIN.search(s) and s not in seen:
                seen.add(s); items.append((f"unc{len(seen)}", "S", 2, s + ("" if s.endswith(".") else ".")))
    for i, p in enumerate(plan):
        if PENDING.search(p):
            items.append((f"plan{i}", "R", 3, "Pending/plan: " + p + ("" if p.endswith(".") else ".")))
    if obs and "Q-ADDS" in hdr:
        qi = hdr.index("Q-ADDS"); sc = [r[qi] for r in obs if len(r) > qi]
        nums = [int(x) for x in sc if x.isdigit()]
        trend = " -> ".join(sc)
        tag = " (rising)" if len(nums) > 1 and nums == sorted(nums) and nums[-1] > nums[0] else (f" (peak {max(nums)})" if len(nums) > 1 and max(nums) > nums[-1] else "")
        items.append(("qadds", "O", 3, f"Q-ADDS trend: {trend}{tag}."))
    return [dict(id=i, section=s, priority=p, text=fix_notation(t)) for i, s, p, t in items]


def fit(items, budget):
    """Keep the highest-priority items that fit in LOCK_SHARE of the budget. Returns (kept, dropped)."""
    cap = int(LOCK_SHARE * budget)
    used, kept, dropped, heads = 0, [], [], set()
    for it in sorted(items, key=lambda x: x["priority"]):
        cost = words(it["text"]) + (0 if it["section"] in heads else 1)
        if used + cost <= cap:
            kept.append(it); used += cost; heads.add(it["section"])
        else:
            dropped.append(it)
    return kept, dropped


def render(items) -> str:
    out = []
    for sec in "ISOBAR":
        t = [i["text"] for i in items if i["section"] == sec]
        if t:
            out.append(f"{sec}: " + " ".join(t))
    return "\n".join(out)


def patch(summary: str, locked) -> str:
    """Final rule pass: any locked item not present (after normalising spacing and case) is appended to its section."""
    have = norm(summary)
    missing = [i for i in locked if norm(i["text"]) not in have]
    if not missing:
        return summary
    lines = summary.splitlines()
    for it in missing:
        sec = it["section"]
        idx = next((k for k, l in enumerate(lines) if l.startswith(f"{sec}:")), None)
        if idx is None:
            lines.append(f"{sec}: {it['text']}")
        else:
            lines[idx] += " " + it["text"]
    return "\n".join(lines)


def main():
    outdir = ROOT / "results" / "hybrid_locked"; outdir.mkdir(parents=True, exist_ok=True)
    rows = []
    for p in sorted((ROOT / "data" / "synthetic_notes").glob("N*.md")):
        note = p.read_text(); budget = budget_for(note)
        kept, dropped = fit(lock_items(note), budget)
        text = render(kept)
        (outdir / p.name).write_text(text + "\n")
        rows.append((p.stem, words(text), budget, budget - words(text), len(kept), [d["id"] for d in dropped]))
    print("note  locked/budget  words left for Claude  items kept  dropped")
    for n, w, b, left, k, d in rows:
        print(f"{n}  {w:>3}/{b:<3}  {left:>4}  {k:>3}  {d or '-'}")
    print("smallest room left for Claude:", min(r[3] for r in rows), "words; largest locked block:", max(r[1] for r in rows))


if __name__ == "__main__":
    main()
