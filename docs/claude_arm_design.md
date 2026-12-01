# Claude-only arm: design for review (nothing has been run)

Status: DRAFT for the owner's approval, 30/11/2026. No API call has been made and no key is stored.

## 1. What this arm is
Claude receives one synthetic ward note and writes one ISOBAR handover summary within the shared word budget (40% of the note's words, `src/budget.py`). It sees ONLY the note text and the budget number. It never sees the answer keys, the checker, or the other arms.

## 2. API settings (checked against the current API guide, 30/11/2026)
| Setting | Value | Why |
|---|---|---|
| Model | `claude-sonnet-5-5` (tentative, owner to confirm) | Middle cost tier ($2 / $10 per million tokens in / out); same model for every arm |
| Output format | Structured output through `output_config.format` (JSON schema below) | Gives one item per fact with a `certainty` field; forced `tool_choice` is rejected on this model, so a JSON-schema output is the supported way |
| Effort | `medium`, set explicitly | Short, extractive task; `high` is the API default and costs more. Can be raised for a pilot comparison |
| Temperature / top-p | Not set | This model rejects non-default values; so the 3 repeats on 4 notes measure the model's natural run-to-run variation |
| Thinking | Left at the default (adaptive) | Cannot be turned off on this model |
| `max_tokens` | 4,000 | A summary is under 250 words; this leaves room for thinking and the JSON wrapper |
| Safety fallback | The API's documented server-side refusal fallback, `fallbacks: "default"` (beta `server-side-fallback-2026-07-01`), enabled | The API guide asks for this default on this model; if a request is ever refused, the fallback model's name is recorded in the results so it is never hidden. Synthetic ward notes are not expected to trigger it |
| Key | `ANTHROPIC_API_KEY` from a git-ignored `.env` or the secure credential form; never in code, logs or chat | Standing rule |

## 3. Output schema (one object per summary)
```json
{
  "items": [
    {
      "section": "I | S | O | B | A | R",
      "text": "one short statement, exact doses and units, times as written",
      "certainty": "confirmed | suspected | pending | not_documented",
      "source_quote": "a short exact quote from the note that supports the statement, or 'banner field blank'"
    }
  ]
}
```
- `section` is the ISOBAR letter (Identification, Situation and status, Observations, Background and history, Assessment and actions, Responsibility and risk management).
- `certainty` is the field decided earlier: a diagnosis the note marks "?" or "not yet confirmed" is `suspected`; a result or task still waiting is `pending`; a field that is blank or silent is `not_documented`; everything else is `confirmed`.
- `source_quote` lets the pipeline check the statement against the note (a quote that is not in the note is a likely invention). It is NOT counted in the word budget.

## 4. How the JSON becomes the text that is scored
A fixed, deterministic renderer (no model) turns the items into the same text format as the baseline: one line per section, `S: ...`, `B: ...`, in order. A `suspected` item is written `Suspected: <text>`, a `pending` item `Pending: <text>`, a `not_documented` item `Not documented: <text>`. The word budget is counted on this rendered text, headings included, by the same `words()` function as every other arm. Over-budget summaries are flagged, not shortened or retried.

## 5. Prompt (draft)
System prompt:
```
You write nursing handover summaries in the ISOBAR format (Identification, Situation and status, Observations,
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
```
User message: `Ward note:\n<the note text>\n\nWrite the summary now. Word limit: {BUDGET}.`

The rules are general handover rules (from the 13 failure modes in `docs/problem_onepager.md` and the ISOBAR mapping), not facts about any particular note.

## 6. Run plan and cost
- Pass 1: all 18 notes once (18 calls).
- Repeats: 3 more runs on 4 notes (12 calls), chosen later by the owner (proposal: N05, N10, N04, N08).
- The hybrid arm adds about the same number of calls again.
- Rough size per call: about 1,200 tokens in and 1,500 out including thinking. At the current price this is a few cents per run set and well under 2 dollars in total. I will confirm with the API's token counter on three real notes BEFORE any paid run, and show you the number.

## 7. Known weaknesses to state in the write-up
- The prompt lists the failure modes in general terms. That is help the baseline does not have. An optional ablation (all 18 notes once with a minimal prompt, "summarise in ISOBAR in N words") would show how much of the result comes from the rules and how much from the model.
- The renderer turns `certainty` into words the checker looks for ("Suspected:", "Pending:", "Not documented:"). This is the benefit of structured output, and it is part of what we are testing; it is reported openly.
- Word-count budget: Claude cannot count words exactly, so a few summaries may exceed it; they are flagged.
- The model name and API behaviour can change; the exact model ID, date and settings are written into every results file.

## 8. Decisions for the owner
1. Approve the schema and the rendering rule (section 4)?
2. Approve the 10 prompt rules (section 5), or edit them?
3. Run the minimal-prompt ablation as well (cheap, adds an honest comparison)?
4. Over-budget handling: flag only (my proposal), or allow one automatic retry?
5. Effort: `medium` (proposal) or `high`?

## 9. Decisions made by the owner (30/11/2026: "go with your picks")
1. Schema and rendering rule approved. 2. Ten prompt rules approved. 3. Minimal-prompt ablation: yes.
4. Over-budget: flag only, no retry. 5. Effort: medium. 6. Model: Sonnet 5.5 (`claude-sonnet-5-5`), fixed across arms.
Key handling and spending cap: see `docs/running_the_arms.md` (to be written with the runner), not decided yet.

## 10. Improvements added to the plan (30/11/2026)
- Pilot first: run 3 notes (N05, N16, N18) and read every output before the full run.
- Dry-run mode that prints token counts and the cost estimate without calling the API, and a hard stop in the runner after a fixed number of calls or tokens.
- Save every raw API response (model ID actually served, date, usage, any fallback) next to the summary, so the run can be audited.
- Check every `source_quote` against the note automatically; a quote that is not in the note is reported as a possible invention (an extra, free metric).
- Optional (not decided): the same prompt on Haiku 5.5 as a cheaper, smaller-model comparison.

## 11. Full run results and decision (1/12/2026)
- Full pass v1: 18 calls, $0.22, 0 refusals, `model_served` = `claude-sonnet-5-5` on the three raw files read. Checker: 92/95 critical facts kept (97%), 192/199 all facts (96%), 0 altered; 7 of 18 summaries over the word budget. Human read: wrong "Not documented:" / "Suspected:" labels on documented facts in N01, N08, N11, N17 (checker cannot see this). Quote check: 3 misses, all Markdown-asterisk formatting; checker now ignores asterisks.
- Owner decision: **A** = keep v1 as the main result and report the mislabel as a finding, **with C as a rollback** if needed.
- **C rollback (drafted, NOT run):** add to the prompt, rule 11: "One fact per item. The certainty label applies only to that item; never put a documented fact in a not_documented item or a confirmed fact in a suspected item; if an item mixes them, split it." and in rule 9: "aim for about 10% under the limit". Re-run all 18 (about $0.22) as "v2"; report v1 and v2 together and state that v2 was tuned on these same notes. The same rule would apply to the hybrid arm's prompt.

## 12. Hybrid arm runner (`src/run_hybrid_arm.py`)
Same prompt rules 1-10 as arm 2, except rule 9 (Claude may use only the words left after the locked block) and an intro that forbids touching the locked block. Same model, effort, schema, renderer, safety stops and word budget. The only intended differences between arms 2 and 3 are the lock and the narrower writing job.
