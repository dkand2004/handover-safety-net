# Handover Safety Net

**Do the safety details survive when AI writes the handover summary?**
A small experiment on 18 fictional ward notes, checked partly by software and partly by me.

> **Not a clinical tool.** Every patient, hospital and note here is invented. This is a research and portfolio project and must never be used for real patient care. One-page summary: [`docs/one_page_summary.md`](docs/one_page_summary.md).

**New to terms like ISOBAR, ARP, Q-ADDS or "lock"? Start with the [Glossary](#glossary).** Jump to: [In plain words](#in-plain-words) · [The five approaches](#the-five-approaches) · [Results](#results) · [Glossary](#glossary) · [How to run](#how-to-run)

## Why I built this
As a student nurse I witnessed two mishaps and near-misses in which important information did not reach the next clinician. In one, a patient's allergy was not recorded where it would be seen, so the team caring for the patient afterwards did not know about it. It showed me how a small gap at handover can put a patient at risk. I built this project to measure, with fictional data, which safety details survive when AI writes a handover summary. I think AI could save clinicians time and help stop important details being missed, but only if it keeps the right ones.

## In plain words
At shift change, a long record is squeezed into a short handover, and important details can get lost, changed or misread. AI can now write these summaries. That promises to save clinicians time and could help stop important patient details from being missed, but only if the summary keeps the right details. A summary that reads well can still leave out an allergy, turn "suspected" into "confirmed", or report an old resuscitation plan as current. So instead of asking "does it read well?", I asked **"which safety facts are still there, and still correct?"**

I prepared 18 fictional ward notes (two written by me, sixteen drafted with AI help and reviewed by me), each with a trap built in (for example: the LEFT hip, not the right; a resuscitation plan that changed during the stay; an allergy field left blank). I then produced summaries in five different ways, gave all of them the same word limit, and counted how many safety facts each one kept. Finally I read 49 of the results myself, because software cannot judge everything.

**The short answer:** rules alone kept most structured facts but missed meaning (75 to 86 of 95 critical facts). Claude, an AI language model, with good instructions kept about 93 to 95 of 95. Adding a "lock" that copies the safety items by rule did **not** make Claude more accurate, though it made summaries shorter. Both AI approaches still made mistakes a person could miss, such as labelling a documented fact "Not documented".

## Why handover matters
Australia's national guide to handover improvement (the OSSIE Guide, ACSQHC 2010) states that failures in clinical handover "have been identified as a major preventable cause of patient harm". The WHO's 2007 patient safety solution on handover reports communication breakdown as the leading root cause of sentinel events reported to the Joint Commission (US) from 1995 to 2006. Both sources are historical. Details and the list of 13 failure modes I tested: [`docs/problem_onepager.md`](docs/problem_onepager.md).

## What I did
1. **Prepared 18 fictional ward notes** in a Queensland-style format. Two I wrote from nursing practice; 16 were drafted with Claude's help and reviewed by me. They cover 13 known handover failure modes (list in [`docs/scenario_plan.md`](docs/scenario_plan.md)).
2. **Built an answer key for each note**: the facts that must survive, 199 in total, 95 of them marked **critical** (for example allergies and their severity, doses with units, last-given times, the resuscitation plan, which side, "suspected" versus "confirmed", pending results).
3. **Made summaries five different ways** (next section), all in the ISOBAR layout and all limited to **40% of the note's words** (about 100 to 215 words).
4. **Checked every fact automatically.** A checker marks each fact **kept** (present and correct), **altered** (present but wrong or misleading) or **lost** (missing). It is strict: a dose must match exactly with its unit. It has 70 automatic tests.
5. **Repeated the AI approaches three times** to see how much the output varies from run to run.
6. **Checked 49 results by hand** against the original notes.

## The five approaches
*Terms such as ISOBAR, ARP and Q-ADDS are explained in the [Glossary](#glossary).*

| # | Approach | In plain words | Uses AI? | Why it is in the experiment |
|---|---|---|---|---|
| 1 | **Locked block only** | Copies a fixed set of safety items straight from the note's header, medication table and plan list (current resuscitation plan, allergies, weight, each medicine with its last-given time, uncertain diagnoses, pending items). Not a full summary. | No | Shows what plain copying can protect on its own, and is the "lock" used in approach 5 |
| 2 | **Rule-based baseline** | Fixed rules pick the most handover-relevant lines of the note until the word limit is reached. | No | The simple, predictable alternative to AI |
| 3 | **Claude, minimal instructions** | Claude Sonnet 5.5 (an AI language model) is told only: "write an ISOBAR handover summary in at most N words". | Yes | Shows what the model does by default |
| 4 | **Claude-only** | The same model, with ten safety rules in its instructions (keep exact doses and units, keep uncertainty, say "not documented" rather than assuming, report the current status when entries disagree, and so on). | Yes | The main AI approach |
| 5 | **Hybrid** | Approach 1 locks the safety items first, word for word. Claude is told what is locked and writes only the extra detail around it. A final check puts back anything locked that went missing. | Yes, for the narrative only | Tests the idea: *do not pass facts that cannot be wrong through a component that sometimes is* |

Approaches 4 and 5 each ran three times. Everything fed to the AI is fictional.

## Results
Critical facts kept, out of 95 (**higher is better**). "Kept", "altered" and "lost" are defined in the [Glossary](#glossary):

![Bar chart of critical facts kept by approach: locked block only 75, rule-based baseline 86, Claude with minimal instructions 89, Claude-only 93.0 (range 92 to 94), Hybrid 93.3 (range 93 to 94), all out of 95.](results/critical_facts_by_arm.png)

| Approach | Critical facts kept: strict check | …lenient check\* | …after my review\*\* | All facts kept (of 199) | Summaries over the word limit (per run) |
|---|---|---|---|---|---|
| 1. Locked block only | 75 | 76 | 76 | 142 | 0 |
| 2. Rule-based baseline | 86 | 86 | 86 | 178 | 0 |
| 3. Claude, minimal instructions | 89 | 90 | 91 | 185 | 2 |
| 4. **Claude-only** | **93.0** (92 to 94) | **94.3** | **95.0** | 191.7 | 7, 4, 6 |
| 5. **Hybrid** | **93.3** (93 to 94) | **94.3** | **94.3** | 189.7 | 3, 4, 4 |

\*Four "latest Q-ADDS" facts count as kept when the last number in a Q-ADDS sentence is the latest score (the strict check missed trends such as "0, 2, 5, 10"). The same rule is applied to every approach. \*\*Also counts two checks I overturned when I reviewed them, applied to every run with the same wording, so an estimate. Full tables: [`results/comparison.md`](results/comparison.md).

### What I found
1. **Rules alone protect structured facts but not meaning.** The baseline kept every allergy and last-given time, but it changed three critical facts. For example, in one note the resuscitation plan was changed to "Not for CPR" late in the stay; the baseline's summary says "Not for CPR" in one place and "Remains for full resuscitation (For CPR) at this time" in another, copied from an old entry. It also turned two "suspected" diagnoses into plain statements.
2. **The instructions matter.** With only one line of instructions Claude lost doses, last-given times and Q-ADDS values (89 against 93 of 95).
3. **Locking did not improve accuracy with this model.** Hybrid and Claude-only are within run-to-run noise (only 4 to 5 of 199 facts changed outcome between runs), and after my review Claude-only is slightly ahead (95.0 against 94.3). Locking did make summaries shorter: they went over the word limit 3 to 4 times per run, against 4 to 7.
4. **The lock had a gap.** It did not lock the reason for admission, so the hybrid lost "LEFT hip" in 2 of 3 runs on one note, which Claude-only never did.
5. **Some errors only a person sees.** In one summary Claude wrote "Not documented: Lives alone, 4WW, mild dementia, high falls risk", but all of these **are** documented in the note. The software passed it because the words were there, yet a reader could think the falls risk was unknown. This is why I checked results by hand.

## What I checked by hand
I went through 49 results, all against the original notes (outcomes: [`results/human_review_outcomes.md`](results/human_review_outcomes.md); my completed sheet: [`results/human_review_sheet_completed.md`](results/human_review_sheet_completed.md)):
- **Facts the software marked as missing or wrong:** 13 of 16 were right, 2 were too strict (equivalent wording: dysphagia level numbers, and AF on warfarin while warfarin is held), 1 I was unsure about.
- **Possible wrong "Not documented:" labels:** all 17 were real mistakes, in both the Claude-only and hybrid approaches.
- **A random sample of facts the software marked as correct:** all 16 were genuinely correct.
- **Two flaws in my own test notes:** an oxycodone timeline in N07 that does not fit a 4-hourly order, and an ambiguous "latest" oxygen saturation in N15. I recorded them and left the notes unchanged, because every run used them.

## What this does and does not tell you
- It tells you **which kinds of safety details each approach tends to keep or lose**, on notes built to contain known traps.
- It does **not** show that any approach is safe for real wards. There are only 18 fictional notes, one AI model, and one run date (1 December 2026). The notes were built to contain traps, and the answer keys, instructions and checker were designed by the same people (me, with Claude's help), so the scores are probably optimistic.
- The checker works on wording, so it can miss correct paraphrases and cannot judge whether a summary misleads. I did the review alone, and I reviewed the clinical wording myself; it was not independently validated.
- Nothing here measures whether clinicians find the summaries useful. Real use would need clinical governance, privacy assessment and approval, none of which this project has.

## Glossary
| Term | Meaning |
|---|---|
| **ISOBAR** | A handover layout from the OSSIE Guide: **I**dentification, **S**ituation and status, **O**bservations, **B**ackground and history, **A**ssessment and actions, **R**esponsibility and risk management |
| **ARP** | Acute Resuscitation Plan: what to do if the patient deteriorates (for example "Not for CPR") |
| **Q-ADDS** | Queensland Adult Deterioration Detection System: an observation-chart score; the chart I used says a total of 3 or more means the patient must be escalated for review |
| **NKDA, PRN, NBM, IDC, MET call** | No known drug allergies; as needed; nil by mouth; indwelling urinary catheter; medical emergency team call |
| **Critical fact** | A fact whose loss could plausibly cause harm (allergy, dose, resuscitation plan, side, deterioration). The other facts are "important" |
| **Answer key** | The list of facts a note contains that a good summary must keep |
| **Kept / altered / lost** | Present and correct / present but wrong or misleading / missing |
| **Certainty label** | Whether an item is confirmed, suspected, pending or not documented. Claude gives each item one, and the program writes it as a visible word ("Suspected:", "Pending:", "Not documented:") |
| **Word limit** | Every summary may use at most 40% of the note's words, so "copy the whole note" cannot win |
| **Lock** | Copying safety items word for word by rule, so the AI cannot reword or drop them |
| **Strict / lenient check** | The strict check needs exact wording; the lenient check also accepts a Q-ADDS trend whose last number is the latest score |
| **Run** | One complete pass over the 18 notes. The AI approaches ran three times to measure variation |
| **Ablation** | Removing one ingredient (here, the safety rules in the instructions) to see what it contributes |
| **Synthetic** | Invented: no real patient, clinician or hospital |

## Safety, privacy and ethics
- Fictional data only: no real patient data, hospital names or screenshots of real systems. See [`docs/ethics_privacy.md`](docs/ethics_privacy.md).
- **How it was built:** I used Claude (Anthropic's AI) both as the model being tested and as a coding and drafting assistant. I made the design decisions and did the review.
- Only the fictional notes were sent to the AI service. The API key lived only in a git-ignored `.env` and was deleted when the experiment ended. Raw AI responses are not committed; the summaries are.

---
## For technical readers

### How to run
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
Repeats use `--run-id 2` and `--run-id 3`; the minimal-instructions ablation uses `--variant minimal`. Windows steps: [`docs/laptop_run_steps.md`](docs/laptop_run_steps.md). A plain-language teaching guide: [`docs/how_it_works.md`](docs/how_it_works.md).

### How it works in more detail
- **Checker** (`src/check_facts.py`): check types are all-of-groups (every wording group must appear, optionally in the same sentence), none-of (forbidden phrases), dose (drug, amount and unit exactly; any other dose of the same drug counts as altered), tag (a diagnosis must carry a doubt marker in the same sentence), latest-wins and exact. Safeguards flag numbers the summary invented and unsafe notation such as `U` for units. Answer-key format: [`docs/answer_key_format.md`](docs/answer_key_format.md).
- **Model settings:** Claude Sonnet 5.5, medium effort, structured JSON output (section, text, certainty, source quote); the full prompt is in [`docs/claude_arm_design.md`](docs/claude_arm_design.md). Hybrid design and sanity check: [`docs/hybrid_arm_design.md`](docs/hybrid_arm_design.md).
- **Q-ADDS values** in the synthetic observations were made consistent with the published chart ([`docs/qadds_reference.md`](docs/qadds_reference.md)).

### Repo structure
| Folder | Purpose |
|---|---|
| `data/synthetic_notes/` | The 18 fictional ward notes |
| `data/answer_keys/` | The safety-critical facts in each note (ground truth) |
| `src/` | Checker, baseline, hybrid lock, Claude runners, scoring, comparison and chart |
| `results/` | Every summary from every approach and run, scores, `comparison.md`, the chart, my review |
| `docs/` | Problem one-pager, design notes, answer-key format, Q-ADDS reference, teaching guide |
| `tests/` | 70 tests |

## Licence
MIT, see [LICENSE](LICENSE).
