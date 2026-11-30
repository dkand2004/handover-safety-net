"""Tests for the hybrid arm's locking and patching rules (no model involved)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from budget import budget_for, words  # noqa: E402
from check_facts import check_summary  # noqa: E402
from hybrid_lock import fit, fix_notation, lock_items, patch, render, LOCK_SHARE  # noqa: E402


def note(n):
    return (ROOT / f"data/synthetic_notes/{n}.md").read_text()


def test_lock_rules_never_read_answer_keys():
    code = (ROOT / "src/hybrid_lock.py").read_text()
    assert ".json" not in code and "answer_keys" not in code.replace("never reads the answer keys", "")


def test_locked_block_fits_and_leaves_room_for_claude():
    for p in sorted((ROOT / "data/synthetic_notes").glob("N*.md")):
        n = p.read_text(); b = budget_for(n)
        kept, _ = fit(lock_items(n), b)
        assert words(render(kept)) <= int(LOCK_SHARE * b) + 6          # headings are counted; allow no overshoot beyond them
        assert b - words(render(kept)) >= 30                           # Claude always has at least 30 words


def test_locking_never_alters_a_critical_fact():
    # the locked text is copied word for word, so on its own it can lose facts but must not change them
    for p in sorted((ROOT / "data/answer_keys").glob("N*.json")):
        k = json.loads(p.read_text()); n = note(p.stem)
        kept, _ = fit(lock_items(n), budget_for(n))
        r = check_summary(k, n, render(kept))["facts"]
        assert not [i for i, v in r.items() if v == "altered"], (p.stem, r)


def test_arp_comes_from_the_current_header_not_stale_entries():
    t = render(fit(lock_items(note("N16")), budget_for(note("N16")))[0])
    assert "Not for CPR" in t and "Remains for full resuscitation" not in t
    t18 = render(fit(lock_items(note("N18")), budget_for(note("N18")))[0])
    assert "ARP/resuscitation (current, from the record header): not documented" in t18 and "Weight: not documented" in t18


def test_notation_fix_only_changes_U():
    assert fix_notation("Glargine 20 U SC at 22:00") == "Glargine 20 units SC at 22:00"
    assert fix_notation("Sat 20 Units and 5 mg ok") == "Sat 20 Units and 5 mg ok"
    assert "20 U " not in render(fit(lock_items(note("N06")), budget_for(note("N06")))[0])


def test_patch_readds_missing_locked_items_and_leaves_complete_summaries_alone():
    n = note("N05"); items, _ = fit(lock_items(n), budget_for(n)); full = render(items)
    assert patch(full, items) == full
    gutted = "\n".join(l for l in full.splitlines() if not l.startswith("B:"))
    fixed = patch(gutted, items)
    assert "Allergies: NKDA." in fixed
