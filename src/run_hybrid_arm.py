"""Arm 3: Hybrid. Rules LOCK the safety items (src/hybrid_lock.py); Claude writes ONLY the extra narrative around them;
a final rule pass re-adds anything locked that is missing. Same word budget, same model and settings as arm 2.

Same safety as arm 2: dry run by default; a real run needs --run plus --max-calls and --max-cost; the key comes from
the environment or a git-ignored .env and is never printed. The answer keys are never read.

  python3 src/run_hybrid_arm.py                                    # dry run, no network
  python3 src/run_hybrid_arm.py --run --notes N05,N16,N18 --max-calls 3 --max-cost 0.50   # pilot
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import run_claude_arm as R  # noqa: E402
from budget import budget_for, words  # noqa: E402
from hybrid_lock import fit, lock_items, patch  # noqa: E402
from hybrid_lock import render as render_locked  # noqa: E402

INTRO = """A rule-based tool has already written a LOCKED BLOCK of safety items copied word for word from the note
(identification, current ARP, allergies, weight, medications with last-given times, uncertain diagnoses, pending items).
Do NOT repeat, change, reword or contradict anything in the locked block. Write ONLY additional items that add
information the locked block does not contain: the latest observations and values, the Q-ADDS trend and any escalation,
baseline, falls risk and precautions, devices, what happened this shift, and results.

"""
RULE9_OLD = "9. The whole summary, all items together, must not exceed {BUDGET} words. Prioritise safety-critical facts."
RULE9_NEW = "9. Your items together must not exceed {NARRATIVE} words (the locked block uses the rest of the summary budget). Prioritise safety-critical facts that the locked block does NOT already contain."
assert RULE9_OLD in R.RULES


def system_prompt(narrative: int) -> str:
    return (INTRO + R.RULES.replace(RULE9_OLD, RULE9_NEW)).replace("{NARRATIVE}", str(narrative))


def user_message(note: str, locked_text: str, narrative: int) -> str:
    return (f"Ward note:\n{note}\n\nLOCKED BLOCK (already written, do not repeat):\n{locked_text}\n\n"
            f"Write your additional items now. Word limit for your items: {narrative}.")


def prepare(note: str):
    """Rule-only part: the locked items, their text, and how many words are left for Claude."""
    budget = budget_for(note)
    kept, dropped = fit(lock_items(note), budget)
    locked_text = render_locked(kept)
    return budget, kept, dropped, locked_text, max(budget - words(locked_text), 0)


def assemble(kept, narrative_items) -> str:
    """Locked statements first, then Claude's narrative, per ISOBAR section; then the patch pass re-adds anything missing."""
    parts = R.render_parts(narrative_items)
    lines = []
    for sec in R.SECTIONS:
        locked = [i["text"] for i in kept if i["section"] == sec]
        if locked or parts[sec]:
            lines.append(f"{sec}: " + " ".join(locked + parts[sec]))
    return patch("\n".join(lines), kept)


def real_call(client, note: str):
    budget, kept, dropped, locked_text, narrative = prepare(note)
    return client.beta.messages.create(
        model=R.MODEL, max_tokens=R.MAX_TOKENS, betas=[R.BETA], fallbacks="default",
        output_config={"effort": R.EFFORT, "format": {"type": "json_schema", "schema": R.SCHEMA}},
        system=system_prompt(narrative),
        messages=[{"role": "user", "content": user_message(note, locked_text, narrative)}],
    )


def run(notes, run_id, max_calls, max_cost, call, outroot=None):
    outroot = outroot or ROOT / "results"
    sdir = outroot / ("hybrid" if run_id == 1 else f"hybrid_r{run_id}")
    rdir = outroot / "raw" / sdir.name
    sdir.mkdir(parents=True, exist_ok=True); rdir.mkdir(parents=True, exist_ok=True)
    spent, calls, report = 0.0, 0, []
    for n in notes:
        if calls >= max_calls or spent >= max_cost:
            print(f"STOP: reached the limit (calls {calls}/{max_calls}, spent ${spent:.4f}/{max_cost}). Remaining notes were not run.")
            break
        note = (ROOT / "data" / "synthetic_notes" / f"{n}.md").read_text(encoding="utf-8")
        budget, kept, dropped, locked_text, narrative = prepare(note)
        resp = call(note)
        calls += 1
        u_in, u_out = resp.usage.input_tokens, resp.usage.output_tokens
        spent += R.cost_usd(u_in, u_out)
        if resp.stop_reason == "refusal" or not any(b.type == "text" for b in resp.content):
            report.append((n, "REFUSED or no text", u_in, u_out))
            (rdir / f"{n}.json").write_text(json.dumps(resp.model_dump(mode="json"), indent=1, default=str), encoding="utf-8"); continue
        data = json.loads(next(b.text for b in resp.content if b.type == "text"))
        text = assemble(kept, data["items"])
        (sdir / f"{n}.md").write_text(text + "\n", encoding="utf-8")
        raw = {"note": n, "arm": "hybrid", "run": run_id, "when": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "model_requested": R.MODEL, "model_served": getattr(resp, "model", None), "effort": R.EFFORT, "stop_reason": resp.stop_reason,
               "usage_in": u_in, "usage_out": u_out, "cost_usd": R.cost_usd(u_in, u_out),
               "locked_words": words(locked_text), "narrative_budget": narrative, "locked_items_dropped_to_fit": [d["id"] for d in dropped],
               "quote_misses": R.quote_misses(note, data["items"]), "response": resp.model_dump(mode="json")}
        (rdir / f"{n}.json").write_text(json.dumps(raw, indent=1, default=str), encoding="utf-8")
        report.append((n, f"{words(text)}/{budget} words (locked {words(locked_text)}, narrative limit {narrative})", u_in, u_out, len(raw["quote_misses"])))
    print(f"calls {calls}, spent ${spent:.4f} (price list: ${R.PRICE_IN}/${R.PRICE_OUT} per million tokens in/out)")
    for r in report: print("  ", *r)
    return spent, calls, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--notes", default="")
    ap.add_argument("--run-id", type=int, default=1)
    ap.add_argument("--max-calls", type=int, default=0)
    ap.add_argument("--max-cost", type=float, default=0.0)
    a = ap.parse_args()
    notes = [n for n in a.notes.split(",") if n] or sorted(p.stem for p in (ROOT / "data" / "synthetic_notes").glob("N*.md"))
    if not a.run:
        print(f"DRY RUN (no network, no key, no cost). Hybrid arm, model {R.MODEL}, effort {R.EFFORT}.")
        tot = 0.0
        for n in notes:
            note = (ROOT / "data" / "synthetic_notes" / f"{n}.md").read_text(encoding="utf-8")
            budget, kept, dropped, locked_text, narrative = prepare(note)
            tin = int((len(system_prompt(narrative).split()) + len(user_message(note, locked_text, narrative).split())) * 1.5)
            c = R.cost_usd(tin, 1000); tot += c
            print(f"  {n}: budget {budget}, locked {words(locked_text)} words, Claude may add {narrative}, est. {tin} tokens in, about ${c:.3f}")
        print(f"Rough estimate for {len(notes)} calls: ${tot:.2f} (real usage was about $0.012 per call in arm 2).")
        return
    if a.max_calls <= 0 or a.max_cost <= 0:
        sys.exit("A real run needs both --max-calls and --max-cost (hard stops). Nothing was sent.")
    client = R.get_client()
    run(notes, a.run_id, a.max_calls, a.max_cost, call=lambda note: real_call(client, note))


if __name__ == "__main__":
    main()
