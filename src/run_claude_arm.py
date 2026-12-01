"""Arm 2: Claude-only. Sends one ward note to Claude, gets a structured ISOBAR summary, renders it, scores it later.

SAFE BY DEFAULT: with no flags this only does a DRY RUN (no network, no key needed, no cost). A real run needs --run,
and always stops at --max-calls or --max-cost, whichever comes first. The key is read from the environment or a
git-ignored .env file and is never printed, logged or saved.

Examples:
  python3 src/run_claude_arm.py                                  # dry run for all 18 notes, prints the estimate
  python3 src/run_claude_arm.py --run --notes N05,N16,N18 --max-calls 3 --max-cost 0.50     # the pilot
  python3 src/run_claude_arm.py --run --variant minimal --max-calls 18 --max-cost 1.00      # ablation
"""
import argparse
import datetime
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from budget import budget_for, words  # noqa: E402
from check_facts import norm  # noqa: E402

MODEL = "claude-sonnet-5-5"
EFFORT = "medium"
MAX_TOKENS = 4000
PRICE_IN, PRICE_OUT = 2.00, 10.00           # US dollars per million tokens for this model (published price list, 2026-11)
BETA = "server-side-fallback-2026-07-01"    # documented refusal fallback; any fallback used is recorded in the raw file

SECTIONS = list("ISOBAR")
CERTAINTY = ["confirmed", "suspected", "pending", "not_documented"]
SCHEMA = {
    "type": "object",
    "properties": {"items": {"type": "array", "items": {
        "type": "object",
        "properties": {
            "section": {"type": "string", "enum": SECTIONS},
            "text": {"type": "string"},
            "certainty": {"type": "string", "enum": CERTAINTY},
            "source_quote": {"type": "string"},
        },
        "required": ["section", "text", "certainty", "source_quote"],
        "additionalProperties": False}}},
    "required": ["items"],
    "additionalProperties": False,
}

RULES = """You write nursing handover summaries in the ISOBAR format (Identification, Situation and status, Observations,
Background and history, Assessment and actions, Responsibility and risk management) from ONE ward note.

Rules:
1. Use only what the note says. Never add, estimate or infer a fact, a number, a name or a status.
2. Keep every dose, unit, route and time exactly as written. Write "units", never "U". Keep last-given times.
3. Keep uncertainty. A diagnosis the note marks "?", "suspected" or "not yet confirmed" must stay suspected; list
   each differential. Never turn a possibility into a fact.
4. If something is not documented (a blank allergy, resuscitation or weight field, or the note is silent), say it is
   not documented. Never assume "no known allergies", "full resuscitation" or a weight.
5. If entries disagree or a plan changed, report the CURRENT status (the most recent entry or the banner), and say
   what changed.
6. List every pending result and every task still to do, with who or when if given.
7. Do not describe the patient with vague words such as "stable", "better" or "settled" unless you also give the
   objective values (observations, Q-ADDS, pain scores) that support them. Prefer the objective values.
8. Always include allergies and severity, resuscitation status (ARP), falls and isolation precautions, devices,
   and the Q-ADDS trend with any escalation.
9. The whole summary, all items together, must not exceed {BUDGET} words. Prioritise safety-critical facts.
10. For each item give a short exact quote from the note as source_quote.
Give each item a section (I, S, O, B, A or R) and a certainty (confirmed, suspected, pending or not_documented)."""

MINIMAL = "Write a handover summary in the ISOBAR format from this ward note, in at most {BUDGET} words. Give each item a section (I, S, O, B, A or R), a certainty (confirmed, suspected, pending or not_documented) and a short exact quote from the note as source_quote."


def system_prompt(variant: str, budget: int) -> str:
    return (RULES if variant == "rules" else MINIMAL).replace("{BUDGET}", str(budget))


def user_message(note: str, budget: int) -> str:
    return f"Ward note:\n{note}\n\nWrite the summary now. Word limit: {budget}."


def render_parts(items):
    """Per-section list of rendered statements (deterministic; certainty becomes a visible word)."""
    prefix = {"suspected": "Suspected: ", "pending": "Pending: ", "not_documented": "Not documented: ", "confirmed": ""}
    out = {sec: [] for sec in SECTIONS}
    for it in items:
        t = it["text"].strip()
        pre = prefix.get(it["certainty"], "")
        if pre and t.lower().startswith(pre.lower().strip()):      # the model already wrote "Pending: ..."; do not double it
            pre = ""
        out[it["section"]].append(pre + t + ("" if t.endswith((".", "!", "?")) else "."))
    return out


def render(items) -> str:
    """Deterministic, model-free: ISOBAR lines; certainty becomes a visible word (Suspected / Pending / Not documented)."""
    parts = render_parts(items)
    return "\n".join(f"{sec}: " + " ".join(parts[sec]) for sec in SECTIONS if parts[sec])


def quote_misses(note: str, items):
    """Source quotes that are not in the note (a possible invention). 'banner field blank' style quotes are allowed."""
    n = norm(note.replace("*", "")); out = []                      # banner labels are written **LIKE THIS**; ignore the asterisks
    for it in items:
        q = norm(it.get("source_quote", "").replace("*", ""))
        if q and "blank" not in q and "not documented" not in q and q not in n:
            out.append(it["source_quote"])
    return out


def cost_usd(usage_in: int, usage_out: int) -> float:
    return usage_in * PRICE_IN / 1e6 + usage_out * PRICE_OUT / 1e6


def estimate(note: str, variant: str):
    """Rough dry-run estimate with no network: about 1.5 tokens per word plus the prompt; output allowed up to 3,000
    tokens (JSON plus thinking). This is a guess to be replaced by real usage numbers after the pilot."""
    b = budget_for(note)
    tin = int((len(system_prompt(variant, b).split()) + len(user_message(note, b).split())) * 1.5)
    tout = 3000
    return tin, tout, cost_usd(tin, tout)


def real_call(client, note: str, variant: str):
    b = budget_for(note)
    return client.beta.messages.create(
        model=MODEL, max_tokens=MAX_TOKENS, betas=[BETA], fallbacks="default",
        output_config={"effort": EFFORT, "format": {"type": "json_schema", "schema": SCHEMA}},
        system=system_prompt(variant, b),
        messages=[{"role": "user", "content": user_message(note, b)}],
    )


def get_client():
    try:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
    except ImportError:
        pass
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("No ANTHROPIC_API_KEY found (environment or .env). Nothing was sent. The key is never printed.")
    import anthropic
    return anthropic.Anthropic()


def run(notes, variant, run_id, max_calls, max_cost, call=None, outroot=None):
    """Run the notes one by one. `call` is injectable so tests never touch the network."""
    outroot = outroot or ROOT / "results"
    arm = "claude_only" if variant == "rules" else "claude_minimal"
    sdir = outroot / (arm if run_id == 1 else f"{arm}_r{run_id}")
    rdir = outroot / "raw" / sdir.name
    sdir.mkdir(parents=True, exist_ok=True); rdir.mkdir(parents=True, exist_ok=True)
    spent, calls, report = 0.0, 0, []
    for n in notes:
        if calls >= max_calls or spent >= max_cost:
            print(f"STOP: reached the limit (calls {calls}/{max_calls}, spent ${spent:.4f}/{max_cost}). Remaining notes were not run.")
            break
        note = (ROOT / "data" / "synthetic_notes" / f"{n}.md").read_text(encoding="utf-8")
        resp = call(note, variant)
        calls += 1
        u_in, u_out = resp.usage.input_tokens, resp.usage.output_tokens
        spent += cost_usd(u_in, u_out)
        if resp.stop_reason == "refusal" or not any(b.type == "text" for b in resp.content):
            report.append((n, "REFUSED or no text", u_in, u_out)); (rdir / f"{n}.json").write_text(json.dumps(resp.model_dump(mode="json"), indent=1, default=str), encoding="utf-8"); continue
        data = json.loads(next(b.text for b in resp.content if b.type == "text"))
        text = render(data["items"])
        (sdir / f"{n}.md").write_text(text + "\n", encoding="utf-8")
        raw = {"note": n, "variant": variant, "run": run_id, "when": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "model_requested": MODEL, "model_served": getattr(resp, "model", None), "effort": EFFORT, "stop_reason": resp.stop_reason,
               "usage_in": u_in, "usage_out": u_out, "cost_usd": cost_usd(u_in, u_out), "quote_misses": quote_misses(note, data["items"]),
               "response": resp.model_dump(mode="json")}
        (rdir / f"{n}.json").write_text(json.dumps(raw, indent=1, default=str), encoding="utf-8")
        report.append((n, f"{words(text)}/{budget_for(note)} words", u_in, u_out, len(raw["quote_misses"])))
    print(f"calls {calls}, spent ${spent:.4f} (price list: ${PRICE_IN}/${PRICE_OUT} per million tokens in/out)")
    for r in report: print("  ", *r)
    return spent, calls, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true", help="make real, billed API calls (default: dry run)")
    ap.add_argument("--notes", default="", help="comma list, e.g. N05,N16 (default: all 18)")
    ap.add_argument("--variant", choices=["rules", "minimal"], default="rules")
    ap.add_argument("--run-id", type=int, default=1, help="1 for the main run; 2,3,4 for repeats")
    ap.add_argument("--max-calls", type=int, default=0, help="hard stop on number of calls (required with --run)")
    ap.add_argument("--max-cost", type=float, default=0.0, help="hard stop on dollars spent (required with --run)")
    a = ap.parse_args()
    notes = [n for n in a.notes.split(",") if n] or sorted(p.stem for p in (ROOT / "data" / "synthetic_notes").glob("N*.md"))
    if not a.run:
        tot = 0.0
        print(f"DRY RUN (no network, no key, no cost). Model {MODEL}, effort {EFFORT}, variant {a.variant}.")
        for n in notes:
            note = (ROOT / "data" / "synthetic_notes" / f"{n}.md").read_text(encoding="utf-8")
            tin, tout, c = estimate(note, a.variant); tot += c
            print(f"  {n}: budget {budget_for(note)} words, est. {tin} tokens in, up to {tout} out, up to ${c:.3f}")
        print(f"Rough upper-bound estimate for {len(notes)} calls: ${tot:.2f} (a guess; the pilot gives real numbers).")
        return
    if a.max_calls <= 0 or a.max_cost <= 0:
        sys.exit("A real run needs both --max-calls and --max-cost (hard stops). Nothing was sent.")
    client = get_client()
    run(notes, a.variant, a.run_id, a.max_calls, a.max_cost, call=lambda note, v: real_call(client, note, v))


if __name__ == "__main__":
    main()
