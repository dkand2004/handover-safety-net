"""Tests for the Claude-arm runner. A fake client is used throughout: no network, no key, no cost."""
import json
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import run_claude_arm as R  # noqa: E402


def fake_resp(items, tin=1200, tout=1500, stop="end_turn"):
    block = types.SimpleNamespace(type="text", text=json.dumps({"items": items}))
    resp = types.SimpleNamespace(content=[block], usage=types.SimpleNamespace(input_tokens=tin, output_tokens=tout),
                                 stop_reason=stop, model="claude-sonnet-5-5")
    resp.model_dump = lambda mode="json": {"content": [{"type": "text", "text": block.text}], "model": resp.model}
    return resp


ITEMS = [
    {"section": "I", "text": "TAYLOR, Robert, 63M, Ward 3C bed 8", "certainty": "confirmed", "source_quote": "TAYLOR, Robert"},
    {"section": "S", "text": "NSTEMI", "certainty": "suspected", "source_quote": "?NSTEMI"},
    {"section": "R", "text": "Repeat hs-troponin drawn 01:45", "certainty": "pending", "source_quote": "result PENDING"},
    {"section": "B", "text": "Weight", "certainty": "not_documented", "source_quote": "banner field blank"},
]


def test_render_turns_certainty_into_visible_words():
    t = R.render(ITEMS)
    assert "S: Suspected: NSTEMI." in t and "R: Pending: Repeat hs-troponin drawn 01:45." in t and "B: Not documented: Weight." in t


def test_prompts_carry_the_budget_and_never_mention_keys():
    p = R.system_prompt("rules", 160)
    assert "160 words" in p and "answer key" not in p.lower()
    assert "160" in R.system_prompt("minimal", 160) and len(R.system_prompt("minimal", 160)) < 400


def test_schema_is_closed_and_complete():
    item = R.SCHEMA["properties"]["items"]["items"]
    assert item["additionalProperties"] is False and set(item["required"]) == {"section", "text", "certainty", "source_quote"}
    assert R.SCHEMA["additionalProperties"] is False


def test_quote_check_flags_invented_quotes():
    note = (ROOT / "data/synthetic_notes/N05.md").read_text()
    assert R.quote_misses(note, ITEMS) == []                                  # real quotes and 'banner field blank' pass
    bad = [{"section": "S", "text": "x", "certainty": "confirmed", "source_quote": "patient has diabetes"}]
    assert R.quote_misses(note, bad) == ["patient has diabetes"]


def test_cost_arithmetic():
    assert abs(R.cost_usd(1_000_000, 0) - 2.0) < 1e-9 and abs(R.cost_usd(0, 1_000_000) - 10.0) < 1e-9


def test_hard_stop_on_calls_and_cost(tmp_path, capsys):
    calls = []
    def call(note, variant):
        calls.append(1); return fake_resp(ITEMS, tin=100000, tout=100000)         # about $1.20 per call
    R.run(["N05", "N16", "N18"], "rules", 1, max_calls=2, max_cost=99, call=call, outroot=tmp_path)
    assert len(calls) == 2                                                          # call limit
    calls.clear()
    R.run(["N05", "N16", "N18"], "rules", 1, max_calls=99, max_cost=1.0, call=call, outroot=tmp_path / "b")
    assert len(calls) == 1                                                          # cost limit: stops after the first $1.20 call


def test_run_writes_summary_raw_file_and_handles_refusal(tmp_path):
    R.run(["N05"], "rules", 1, 5, 5.0, call=lambda n, v: fake_resp(ITEMS), outroot=tmp_path)
    assert (tmp_path / "claude_only" / "N05.md").read_text().startswith("I: ")
    raw = json.loads((tmp_path / "raw" / "claude_only" / "N05.json").read_text())
    assert raw["model_requested"] == "claude-sonnet-5-5" and raw["usage_in"] == 1200 and "key" not in json.dumps(raw).lower()
    R.run(["N16"], "rules", 1, 5, 5.0, call=lambda n, v: fake_resp([], stop="refusal"), outroot=tmp_path)
    assert not (tmp_path / "claude_only" / "N16.md").exists()                       # a refusal never produces a summary


def test_repeats_and_ablation_go_to_their_own_folders(tmp_path):
    R.run(["N05"], "rules", 2, 5, 5.0, call=lambda n, v: fake_resp(ITEMS), outroot=tmp_path)
    R.run(["N05"], "minimal", 1, 5, 5.0, call=lambda n, v: fake_resp(ITEMS), outroot=tmp_path)
    assert (tmp_path / "claude_only_r2" / "N05.md").exists() and (tmp_path / "claude_minimal" / "N05.md").exists()


def test_real_run_refuses_to_start_without_limits_or_key(monkeypatch):
    import pytest
    monkeypatch.setattr(sys, "argv", ["x", "--run"])
    with pytest.raises(SystemExit): R.main()                                         # no limits given
    monkeypatch.setattr(sys, "argv", ["x", "--run", "--max-calls", "1", "--max-cost", "1"])
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(R, "ROOT", Path("/nonexistent"))                             # so no .env is read
    with pytest.raises(SystemExit): R.main()                                         # no key


def test_runner_always_names_utf8_so_windows_cannot_corrupt_notes():
    import re
    code = (ROOT / "src/run_claude_arm.py").read_text(encoding="utf-8")
    assert not re.search(r"\.read_text\(\)", code) and not re.search(r"\.write_text\((?![^\n]*encoding=)", code)


def test_render_does_not_double_a_label_the_model_already_wrote():
    items = [{"section": "R", "text": "Pending: troponin", "certainty": "pending", "source_quote": "x"},
             {"section": "B", "text": "Not documented: weight", "certainty": "not_documented", "source_quote": "x"}]
    t = R.render(items)
    assert "Pending: Pending:" not in t and "Not documented: Not documented:" not in t and "R: Pending: troponin." in t
