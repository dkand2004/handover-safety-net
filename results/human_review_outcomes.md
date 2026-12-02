# Clinical review outcomes (author, 2 December 2026)

The author reviewed all 49 items of `human_review_sheet.md` against the original synthetic notes. The completed sheet, with her notes, is `human_review_sheet_completed.md`. All data is fictional.

| Section | What was asked | Items | Outcome |
|---|---|---|---|
| A. Facts the checker scored as not kept | Is the fact really missing or wrong? | 16 | **13 upheld**, **2 overturned**, 1 unsure |
| B. Possible wrong "Not documented:" labels | Is the flagged text actually documented in the note? | 17 | **17 of 17 were real mislabels** (documented facts labelled "Not documented:") |
| C. Random sample of facts the checker scored as kept | Is the fact present, correct and not misleading? | 16 (8 per arm) | **16 of 16 confirmed** |

## Overturned checker flags (the checker was too strict)
- **R-004 (Claude-only, N11-F6, critical):** "IDDSI 5 diet and IDDSI 2 fluids" is equivalent to "minced and moist" and "mildly thick"; the texture names would only improve clarity.
- **R-014 (Hybrid, N12-F7):** AF and regular warfarin therapy are documented in different ISOBAR sections; a temporary hold does not negate regular warfarin therapy.
- Unsure: R-011 (Hybrid, N04-F9): "lives alone" is kept and the unverified medication history is implied; the ambulance attribution and the wider limits of the history are omitted (partial retention).

## What the reviewer's notes confirm about each approach
- **Claude-only** loses specific numbers when words run short (24-hour totals in N14, the earlier 38.1 C in N17, ARP signing date and doctor in N11), but did not lose a safety-critical fact once the two overturns are accepted.
- **Hybrid** loses things the lock does not cover: the LEFT side of the hip fracture in N01 (R-008), the AKI diagnosis in N04 (R-009), the type 2 diabetes diagnosis in N06 (R-012), and the strict fluid balance chart (R-010). The lock has no admission-reason line.
- **Mislabels are real and common** (R-017 to R-033): Claude put documented baseline details, NKDA, falls precautions and warfarin plans under "Not documented:", in N01, N02, N04, N05, N08, N10, N11, N12 and N17. The hybrid arm is not immune: its narrative lines produced four (N06, N07, N08), for example "Not documented: Oxycodone PRN not before 17:10".
- **The checker's "kept" verdicts held** on the sample: no hidden problem was found in 16 of 16 (a small sample).

## Problems with the test material found during review
- **N07 timeline (R-001):** the note records oxycodone at 06:30 (implied), 09:00 and 13:10 and calls the last "the third since 06:30", a 2.5-hour gap that does not fit a 4-hourly order. This is a flaw in the synthetic note, not in the summaries. The note was left unchanged because every run used it.
- **N15 "latest" SpO2 (R-047):** 91% is the latest charted observation, but a later 94% on 2 L/min oxygen is the latest measurement overall, so "latest SpO2 91%" is ambiguous.

## Effect on the scores (`results/comparison.md`)
After the two overturns are applied to every run whose summary has the same content (an estimate), critical facts kept (of 95): Claude-only 95.0, Hybrid 94.3, Claude with a minimal prompt 91, rule-based baseline 86, locked block only 76.
