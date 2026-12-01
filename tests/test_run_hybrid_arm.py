"""Tests for the hybrid arm runner. A fake client is used throughout: no network, no key, no cost."""
import json
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import run_hybrid_arm as H  # noqa: E402
from budget import budget_for, words  # noqa: E402
from hybrid_lock import lock_items, fit  # noqa: E402


def fake(items, stop="end_turn"):
    block = types.SimpleNamespace(type="text", text=json.dumps({"items": items}))
    r = types.SimpleNamespace(content=[block], usage=types.SimpleNamespace(input_tokens=1500, output_tokens=400), stop_reason=stop, model="claude-sonnet-5-5")
    r.model_dump = lambda mode="json": {"content": [{"type": "text", "text": block.text}]}
    return r


NARR = [{"section": "O", "text": "Latest SpO2 99% RA, HR 76.", "certainty": "confirmed", "source_quote": "x"},
        {"section": "S", "text": "Pending: nothing else", "certainty": "pending", "source_quote": "x"}]


def note(n):
    return (ROOT / f"data/synthetic_notes/{n}.md").read_text(encoding="utf-8")


def test_system_prompt_forbids_touching_the_locked_block_and_states_the_narrative_limit():
    p = H.system_prompt(55)
    assert "Do NOT repeat, change, reword or contradict" in p and "55 words" in p and "{NARRATIVE}" not in p and "{BUDGET}" not in p


def test_assembled_summary_contains_every_locked_item_word_for_word_plus_the_narrative():
    n = note("N16"); b, kept, dropped, locked_text, narrative = H.prepare(n)
    out = H.assemble(kept, NARR)
    for it in kept:
        assert it["text"] in out
    assert "Latest SpO2 99% RA, HR 76." in out and "Pending: nothing else" in out and "Pending: Pending:" not in out


def test_assembly_with_an_empty_narrative_is_the_locked_block_and_stays_within_budget():
    for p in sorted((ROOT / "data/synthetic_notes").glob("N*.md")):
        n = p.read_text(encoding="utf-8"); b, kept, d, locked_text, narrative = H.prepare(n)
        assert words(H.assemble(kept, [])) <= b and narrative >= 30


def test_patch_step_readds_a_locked_item_if_assembly_ever_lost_it():
    n = note("N05"); b, kept, d, t, nar = H.prepare(n)
    gutted = "\n".join(l for l in H.assemble(kept, []).splitlines() if not l.startswith("B:"))
    from hybrid_lock import patch
    assert "Allergies: NKDA." in patch(gutted, kept)


def test_run_writes_files_and_obeys_hard_stops(tmp_path):
    calls = []
    def call(n): calls.append(1); return fake(NARR)
    H.run(["N05", "N16", "N18"], 1, 2, 9.0, call, outroot=tmp_path)
    assert len(calls) == 2 and (tmp_path / "hybrid" / "N05.md").exists()
    raw = json.loads((tmp_path / "raw" / "hybrid" / "N05.json").read_text(encoding="utf-8"))
    assert raw["arm"] == "hybrid" and raw["locked_words"] > 0 and "key" not in json.dumps(raw).lower()
    H.run(["N05"], 1, 5, 5.0, lambda n: fake([], stop="refusal"), outroot=tmp_path / "b")
    assert not (tmp_path / "b" / "hybrid" / "N05.md").exists()


def test_real_run_needs_limits_and_a_key(monkeypatch):
    import pytest
    monkeypatch.setattr(sys, "argv", ["x", "--run"])
    with pytest.raises(SystemExit): H.main()
    monkeypatch.setattr(sys, "argv", ["x", "--run", "--max-calls", "1", "--max-cost", "1"])
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(H.R, "ROOT", Path("/nonexistent"))
    with pytest.raises(SystemExit): H.main()


def test_hybrid_runner_never_reads_answer_keys():
    assert "answer_keys" not in (ROOT / "src/run_hybrid_arm.py").read_text(encoding="utf-8")
