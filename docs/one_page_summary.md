# Clinical handover safety: healthcare problem one-pager

**Fictional data only. A research and portfolio prototype, not a clinical tool.**

*Terms such as ISOBAR, ARP, Q-ADDS and "lock" are explained in the [README glossary](../README.md#glossary).*

## The problem
At shift change a long record is squeezed into a short handover. Australia's national guide to handover improvement (the OSSIE Guide, ACSQHC 2010) states that failures in clinical handover "have been identified as a major preventable cause of patient harm", and lists consequences such as delays in diagnosis and treatment, repeated tests, missed results, and incorrect treatment or medication errors. It also reports workplace research in which "old" or inaccurate observations were handed over. The WHO's 2007 Patient Safety Solutions on handover reports communication breakdown as the leading root cause of sentinel events reported to the Joint Commission (US) from 1995 to 2006. (Sources read directly; see `problem_onepager.md`. Both are historical.)

Automatic summarisers are usually judged on how well the text reads. Fluent text can hide a missing allergy, a changed dose, a "suspected" diagnosis turned into a fact, or "not documented" read as "none". Those are the failures that cause harm, so this project measures them directly. (This reasoning is mine, not a published finding.)

## Why I did it
As a student nurse I witnessed two mishaps and near-misses in which important information did not reach the next clinician, including an allergy that was not recorded where the next team would see it. I wanted to measure, with fictional data, whether AI-written handover summaries keep the safety details that matter.

## What I built
- **18 synthetic ward notes** in a Queensland-style format, each built around known handover failure modes (wrong side, stale resuscitation plan, withheld anticoagulant, unsafe abbreviation, pending result and others). Two were written by me from nursing practice; 16 were drafted with Claude's help and reviewed by me.
- An **answer key** per note (199 facts, 95 critical) and an automatic **checker** that scores each fact as kept, altered or lost: doses must match exactly with their unit, "suspected" must stay suspected, the most recent entry must win. **70 tests.**
- **Three approaches under the same word limit** (40% of the note): a rule-based baseline; **Claude only** (Sonnet 5.5, structured output with a certainty field); and a **hybrid** in which rules lock allergies, the current resuscitation plan, weight, medications and pending items word for word and Claude writes only the narrative. Plus a minimal-prompt ablation. Three runs each of the Claude arms.
- **My own review of 49 flagged and sampled items** against the original notes.

## What was measured
- Critical facts kept (of 95): locked block only **75**, rule-based baseline **86**, Claude with a minimal prompt **89**, **Claude-only 93.0**, **hybrid 93.3** (strict scoring). After my review overturned two over-strict checker flags: Claude-only **95.0**, hybrid **94.3**.
- **Locking did not improve accuracy with this model.** It shortened summaries (over the word limit 3 to 4 times per run against 4 to 7) but missed things it did not cover, such as the side of a hip fracture.
- **The prompt matters:** a one-line prompt lost doses and last-given times.
- **Review:** 13 of 16 "not kept" flags upheld; all **17** possible mislabels were real (documented facts labelled "Not documented:"); 16 of 16 sampled "kept" facts confirmed. The review also found two flaws in the test notes themselves.

## What this does not show
18 synthetic notes, one model, one run date; notes built to contain traps; a wording-based checker; one reviewer (me). Not validated on real notes, and nothing measures whether clinicians find the summaries useful. Real use would need clinical governance, privacy assessment and approval, none of which this project has.
