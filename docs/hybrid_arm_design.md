# Hybrid arm: design and sanity check (30/11/2026)

Decision 5A: lock first, then patch. Rules never read the answer keys (a test enforces this).

## Steps
1. **Lock (`src/hybrid_lock.py`, no model).** Copy these word for word into a locked block: identification line; the CURRENT ARP and allergies and weight from the record header ("not documented" when blank); every medication row with its last-given time; every note sentence that carries uncertainty (?, suspected, not yet confirmed, differential, possible, to exclude); plan lines that carry pending or held items; the Q-ADDS trend. The only edit to locked text is `20 U` -> `20 units`. The block may use at most 70% of the word budget (priority order if it does not fit).
2. **Write (Claude, next step).** Claude gets the note, the locked block and the number of words left, and writes ONLY the extra narrative: latest objective values, baseline and falls risk, what happened this shift, context. It must not repeat or change a locked item.
3. **Patch (`patch()` in `hybrid_lock.py`, no model).** Any locked item missing from the final text is added back to its ISOBAR line. Over-budget results are flagged.

## Sanity check on all 18 notes (locked block alone, no model)
- Locked block: 61 to 139 words. Room left for Claude: 35 to 76 words (smallest in N09 and N18).
- **0 altered facts** in all 18 notes: copying cannot change a fact (the main purpose of locking).
- Locked block alone keeps 75 of 95 critical facts (79%). The 20 it does not keep are the things Claude is supposed to supply: the latest vital-sign values (SpO2, temperature, RR, K, troponin, ECG), baseline and falls risk, MET call, new confusion, oxygen target, ICU ceiling. Results: `results/hybrid_locked_summary.md`.
- In the tightest notes (N09, N11, N12, N13) a few lower-priority plan lines or the Q-ADDS trend were dropped so the block fits; Claude then carries them. If that proves costly in the real run, the 70% share is the one setting to review, and any change will be reported.

## What we will report
The three arms side by side: baseline (extractive rules), Claude only, hybrid. Plus how many words Claude had to write in the hybrid arm, and how many locked items the patch step had to re-add (a measure of how often Claude broke the lock).

## Known limits
- Locking depends on the note's layout (header fields, tables, plan list). A free-text-only note would lock less. N15 (untidy shorthand) tests this.
- Locked text is copied, not corrected: if the note has an error, so does the lock.
