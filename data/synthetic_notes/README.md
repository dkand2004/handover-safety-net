# Synthetic ward notes

Eighteen **fictional** nurse and doctor ward notes (N01 to N18), each built around one or more handover failure modes (see `docs/scenario_plan.md`). Every patient, hospital, URN and clinician is invented. N10 and N11 were written by the author; the rest were drafted with Claude's help and reviewed by the author.

The first line of each file is a header recording how the note was produced. It was part of the text sent to the models in every run and the word budget ignores it, so it is **left unchanged** to keep the experiment reproducible. Two timing and wording flaws found during the clinical review (N07 oxycodone timeline, N15 "latest" SpO2) are recorded in `results/human_review_outcomes.md`; the notes were not edited.
