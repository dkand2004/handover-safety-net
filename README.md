# Handover Safety Net

When a nurse hands over a patient at shift change, a long record is squeezed into a short summary, and safety-critical details can be lost, changed or misread. This project measures that. On **18 synthetic ward notes** I compare three ways of writing an ISOBAR handover summary under the same word limit (a rule-based baseline, Claude Sonnet 5.5 alone, and a hybrid in which rules lock allergies, the current resuscitation plan, medications and pending items and Claude writes only the narrative), and score how many of 199 safety facts (95 critical) each one keeps, alters or loses. A nurse then checked 49 flagged and sampled results. With this model, locking did not improve accuracy: the rules-only approaches kept 75 to 86 of 95 critical facts and both Claude approaches about 93 to 95. All data is fictional and this is **not a clinical tool**. One-page summary: [`docs/one_page_summary.md`](docs/one_page_summary.md).

## The problem
At handover a long record becomes a short summary, and details get lost, changed or misread: an allergy, a dose, a resuscitation plan, a "suspected" diagnosis turned into a fact, "not documented" read as "no". AI summarisers are usually judged on how well the text reads. Harm comes from what is missing or wrong, so this project measures that directly. (Background and evidence status: [`docs/problem_onepager.md`](docs/problem_onepager.md).)

## What I built
- **18 synthetic ward notes** in an Australian (Queensland-style) ward-note format, each built around one or more known handover failure modes (wrong side, stale resuscitation plan, withheld anticoagulant, unsafe abbreviation, pending result, and so on). Two were written by the author from nursing practice; 16 were drafted with Claude's help and reviewed by the author. Coverage of the 13 failure modes is in [`docs/scenario_plan.md`](docs/scenario_plan.md).
- **An answer key per note** (199 facts, 95 of them critical) and an automatic **checker** that scores each fact as *kept*, *altered* or *lost*. It checks doses exactly (with unit), keeps "suspected" marked suspected, lets the most recent entry win, flags invented numbers and unsafe notation such as `U` for units, and is covered by 70 tests.
- **Three ways to write the summary**, all held to the same word limit (40% of the note):
  1. **Rule-based baseline**: fixed rules copy what the note says, within the word limit.
  2. **Claude only**: Claude Sonnet 5.5 writes the summary as structured items, each with a `certainty` field (confirmed, suspected, pending, not documented).
  3. **Hybrid**: rules *lock* allergies, the current resuscitation plan, weight, medications with last-given times, uncertain diagnoses and pending items word for word; Claude writes only the extra narrative around them.
- Plus a **minimal-prompt ablation** (Claude with a one-line prompt) to see how much the prompt rules matter.

## Results
Critical facts kept, out of 95 (strict scoring; Claude arms ran 3 times each):

![Bar chart of critical facts kept by approach: locked block only 75, rule-based baseline 86, Claude with a minimal prompt 89, Claude-only 93.0 (range 92 to 94), Hybrid 93.3 (range 93 to 94), all out of 95.](results/critical_facts_by_arm.png)

| Approach | Critical kept (strict) | Critical kept (lenient\*) | Critical kept (after review\*\*) | All facts kept (of 199) | Summaries over word limit (per run) |
|---|---|---|---|---|---|
| Locked block only | 75 | 76 | 76 | 142 | 0 |
| Rule-based baseline | 86 | 86 | 86 | 178 | 0 |
| Claude, minimal prompt | 89 | 90 | 91 | 185 | 2 |
| **Claude-only** | **93.0** (92 to 94) | **94.3** | **95.0** | 191.7 | 7, 4, 6 |
| **Hybrid** | **93.3** (93 to 94) | **94.3** | **94.3** | 189.7 | 3, 4, 4 |

\*Lenient: four "latest Q-ADDS" facts count as kept when the last number in a Q-ADDS sentence is the latest score (the strict check missed trends such as "0, 2, 5, 10"). The same rule is applied to every approach. \*\*After review: lenient scoring plus the two checker flags the author overturned in the clinical review (see below), applied to every run whose summary has the same content, so an estimate. Full tables: [`results/comparison.md`](results/comparison.md).

**What I found**
1. **Rules alone protect structured fields but not meaning.** The baseline kept every allergy and last-given time, but altered three critical facts: it copied a stale "full resuscitation" entry, and it turned two "suspected" diagnoses into plain statements.
2. **The prompt matters.** With a one-line prompt Claude lost doses, last-given times and Q-ADDS values (89 against 93 of 95).
3. **Locking did not improve accuracy with this model.** Hybrid and Claude-only are within run-to-run noise on the checker (about 4 to 5 of 199 facts change outcome between runs), and after the author's review Claude-only is slightly ahead (95.0 against 94.3 of 95). Locking did shorten summaries (over the limit 3 to 4 times per run, against 4 to 7) and removed some mislabelled "not documented" lines.
4. **The lock had a design gap.** It did not lock the reason for admission, so the hybrid lost "LEFT hip" in 2 of 3 runs on one note, which Claude-only never did.
5. **The checker cannot see everything.** Reading the summaries by hand showed Claude sometimes put documented facts under a "Not documented:" label (for example a high falls risk). That passes the checker but could mislead a reader, so a human review of flagged and sampled items is part of the method.

## Human review
The author checked all 49 flagged and sampled items against the original notes (`results/human_review_outcomes.md`, completed sheet in `results/human_review_sheet_completed.md`):
- **Facts the checker scored as not kept:** 13 of 16 upheld, 2 overturned (the checker was too strict about equivalent wording: dysphagia level numbers, and AF on warfarin while warfarin is held), 1 unsure.
- **Possible wrong "Not documented:" labels:** all 17 were real mislabels, in both the Claude-only and hybrid arms.
- **Random sample of facts scored as kept:** 16 of 16 confirmed correct.
- **Two flaws in the test material were found:** an oxycodone timeline in N07 that does not fit a 4-hourly order, and an ambiguous "latest" SpO2 in N15. Both are recorded as limitations and the notes were left unchanged, because every run used them.

## Limits (please read)
- **18 synthetic notes, one model, one run date (1 Dec 2026).** A prototype and a method, not evidence about real wards.
- **The notes were built to contain traps**, and the answer keys, prompt and checker were designed by the same people, so scores are probably optimistic.
- **The checker is wording-based**: it can miss correct paraphrases (hence strict and lenient numbers) and cannot judge whether a summary misleads.
- **Clinical wording was reviewed by the author, not independently validated.** The 40% word limit was a design choice.
- The review was done by one person (the author). Two of the 18 notes contain small timing or wording flaws found during review (see above).
- Nothing here measures whether clinicians find the summaries useful.

## Safety, privacy and ethics
- Synthetic data only; no real patient data, hospital names or screenshots of real systems. See [`docs/ethics_privacy.md`](docs/ethics_privacy.md).
- The API key lives only in a git-ignored `.env`, and was deleted when the experiment ended. Raw model responses are not committed.
- Every summary that goes to a model contains only synthetic text.

## How to run
Everything except the model calls runs **offline, free and without an API key**. Needs Python 3.10+.
```bash
pip install -r requirements.txt
python -m pytest -q                                          # 70 tests: checker, keys, baseline, lock, runners (fake client)
python src/baseline.py && python src/score_arm.py baseline   # rule-based baseline and its score
python src/compare_arms.py                                   # rebuilds results/comparison.md from the committed summaries
python src/make_chart.py                                     # redraws the chart
```
The summaries from every approach and run are committed in `results/`, so the comparison can be rebuilt without calling any model. Checked on a fresh clone on 3 December 2026: the commands above reproduced the committed results exactly.

**To re-run the Claude and hybrid approaches** you need **your own Anthropic API key** (costs money; the whole experiment was about 130 calls and roughly US$1.40 on Claude Sonnet 5.5). Copy `.env.example` to `.env`, add the key there, and never commit it. Both runners do a free dry run by default and refuse to run for real without hard limits:
```bash
python src/run_claude_arm.py                                 # dry run: prints budgets and a cost estimate, no key, no network
python src/run_claude_arm.py --run --max-calls 18 --max-cost 0.60
python src/run_hybrid_arm.py --run --max-calls 18 --max-cost 0.60
```
Repeats use `--run-id 2` and `--run-id 3`; the minimal-prompt ablation uses `--variant minimal`. Windows steps: [`docs/laptop_run_steps.md`](docs/laptop_run_steps.md). A plain-language teaching guide is in [`docs/how_it_works.md`](docs/how_it_works.md).

## Repo structure
| Folder | Purpose |
|---|---|
| `data/synthetic_notes/` | The 18 fictional ward notes |
| `data/answer_keys/` | The safety-critical facts in each note (ground truth) |
| `src/` | Checker, baseline, hybrid lock, Claude runners, scoring, comparison and chart |
| `results/` | Every summary from every arm and run, scores, `comparison.md`, the chart |
| `docs/` | Problem one-pager, design notes, answer-key format, Q-ADDS reference, teaching guide |
| `tests/` | 70 tests |

## Licence
MIT, see [LICENSE](LICENSE).
