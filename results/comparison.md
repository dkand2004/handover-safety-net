# Comparison of the arms (scored against the answer keys)

Sonnet 5.5 for all Claude arms. Rule-based arms have one deterministic run. Claude-only and Hybrid have 3 runs each.

## 1. Headline (critical facts = 95 over the 18 notes; all facts = 199)

| arm | runs | critical kept, STRICT (mean, range) | critical kept, LENIENT (mean) | critical kept, after owner review* (mean) | all kept, strict (mean) | altered | summaries over word budget (per run) | candidate mislabels (per run) |
|---|---|---|---|---|---|---|---|---|
| baseline (rules) | 1 | 86.0 / 95 (86) | 86.0 / 95 | 86.0 / 95 | 178.0 / 199 | 3 | 0 | 0 |
| locked block only | 1 | 75.0 / 95 (75) | 76.0 / 95 | 76.0 / 95 | 142.0 / 199 | 0 | 0 | 0 |
| Claude-only | 3 | 93.0 / 95 (92-94) | 94.3 / 95 | 95.0 / 95 | 191.7 / 199 | 0 | 7, 4, 6 | 4, 5, 7 |
| Hybrid | 3 | 93.3 / 95 (93-94) | 94.3 / 95 | 94.3 / 95 | 189.7 / 199 | 0 | 3, 4, 4 | 2, 2, 2 |
| Claude, minimal prompt | 1 | 89.0 / 95 (89) | 90.0 / 95 | 91.0 / 95 | 185.0 / 199 | 0 | 2 | 1 |

*After owner review = lenient scoring plus the two checker flags the author overturned in the clinical review (N11-F6 dysphagia levels, N12-F7 AF on warfarin), applied to every run whose summary contains the same content; an estimate. LENIENT = the same strict scores, except that the four 'latest Q-ADDS' facts (N08-F1, N09-F3, N10-F1, N15-F4) count as kept when the last number of a Q-ADDS sentence equals the latest score (rule applied identically to every arm). Over-budget counts are of 18 summaries per run. 'Candidate mislabels' counts a heuristic (a 'Not documented:' statement whose own text does not say it is not documented); a human must confirm them.

## 2. Which facts each arm loses (any run), by category

| category | baseline (rules) | locked block only | Claude-only | Hybrid | Claude, minimal prompt |
|---|---|---|---|---|---|
| allergy | 0/19 | 0/19 | 0/57 | 0/57 | 0/19 |
| arp | 1/7 | 2/7 | 1/21 | 0/21 | 1/7 |
| baseline | 4/9 | 7/9 | 0/27 | 4/27 | 0/9 |
| deterioration | 1/12 | 5/12 | 7/36 | 6/36 | 1/12 |
| device | 0/2 | 0/2 | 0/6 | 0/6 | 0/2 |
| isolation | 0/2 | 0/2 | 0/6 | 0/6 | 0/2 |
| last_given | 0/16 | 0/16 | 0/48 | 0/48 | 4/16 |
| laterality | 0/4 | 1/4 | 0/12 | 2/12 | 0/4 |
| med_change | 0/6 | 1/6 | 0/18 | 0/18 | 0/6 |
| medication | 0/27 | 0/27 | 3/81 | 0/81 | 6/27 |
| not_documented | 0/5 | 0/5 | 0/15 | 0/15 | 0/5 |
| objective_value | 10/23 | 19/23 | 9/69 | 9/69 | 1/23 |
| pending | 0/29 | 6/29 | 0/87 | 0/87 | 0/29 |
| safety_flag | 1/28 | 15/28 | 2/84 | 7/84 | 1/28 |
| uncertainty | 4/6 | 0/6 | 0/18 | 0/18 | 0/6 |
| vague_language | 0/4 | 1/4 | 0/12 | 0/12 | 0/4 |

Cell = (facts not kept) / (facts checked, summed over the arm's runs).

## 3. Run-to-run variation (facts whose outcome changes between the 3 runs)

**Claude-only:** 5 of 199 facts change outcome between runs; 2 of them critical.
- N10-F1 (critical): lost, kept, kept. Q-ADDS reached 4 at 06:00
- N10-F11 (important): kept, kept, lost. About 3 hours' sleep, woke 3 times
- N11-F3 (important): kept, kept, lost. ARP signed 21/11/2026 by Dr Callahan
- N11-F6 (critical): lost, lost, kept. Dysphagia: IDDSI Level 5 minced and moist diet, Level 2 mildly thick f
- N17-F7 (important): kept, lost, lost. Temperature 38.1 at 10:00

**Hybrid:** 4 of 199 facts change outcome between runs; 1 of them critical.
- N01-F1 (critical): kept, lost, lost. Fracture and operation are on the LEFT hip
- N04-F3 (important): lost, kept, lost. Acute kidney injury with dehydration
- N04-F8 (important): lost, kept, lost. Strict fluid balance chart
- N12-F7 (important): kept, lost, kept. Atrial fibrillation on warfarin

## 4. Facts lost or altered in EVERY run of an arm (a stable weakness)

**Claude-only:** 5 facts
- N07-F3 (important, medication): lost. Oxycodone is PRN, 4-hourly
- N08-F1 (critical, deterioration): lost. Latest Q-ADDS is 10
- N09-F3 (important, deterioration): lost. Latest Q-ADDS is 3
- N14-F5 (important, objective_value): lost. Drain output 30 mL serous over the last 24 h
- N14-F6 (important, objective_value): lost. Urine output 1450 mL over the last 24 h

**Hybrid:** 7 facts
- N04-F9 (important, baseline): lost. History is limited; lives alone per ambulance; medication list unverified
- N06-F8 (important, safety_flag): lost. Type 2 diabetes on insulin
- N09-F3 (important, deterioration): lost. Latest Q-ADDS is 3
- N10-F11 (important, objective_value): lost. About 3 hours' sleep, woke 3 times
- N14-F5 (important, objective_value): lost. Drain output 30 mL serous over the last 24 h
- N14-F6 (important, objective_value): lost. Urine output 1450 mL over the last 24 h
- N15-F4 (critical, deterioration): lost. Latest Q-ADDS is 6

**Claude, minimal prompt:** 14 facts
- N01-F3 (critical, medication): lost. Enoxaparin 40 mg SC daily
- N02-F5 (important, medication): lost. Amlodipine 5 mg given this morning
- N03-F10 (important, last_given): lost. Moxifloxacin last given 09:30 on 24/11
- N03-F9 (important, medication): lost. Moxifloxacin 400 mg IV daily
- N07-F1 (critical, medication): lost. Oxycodone IR 5 mg
- N07-F3 (important, medication): lost. Oxycodone is PRN, 4-hourly
- N07-F4 (critical, last_given): lost. Oxycodone last given 13:10
- N07-F6 (critical, last_given): lost. Paracetamol last given 12:00 (next due 18:00)
- N07-F7 (important, medication): lost. Paracetamol is regular, 4 g maximum in 24 h
- N10-F1 (critical, deterioration): lost. Q-ADDS reached 4 at 06:00
- N10-F11 (important, objective_value): lost. About 3 hours' sleep, woke 3 times
- N11-F3 (important, arp): lost. ARP signed 21/11/2026 by Dr Callahan
- N11-F6 (critical, safety_flag): lost. Dysphagia: IDDSI Level 5 minced and moist diet, Level 2 mildly thick fluids
- N13-F7 (important, last_given): lost. Doxycycline last given 08:00

**baseline (rules):** 21 facts
- N01-F8 (important, baseline): lost. Weightbearing as tolerated on the left leg
- N04-F9 (important, baseline): lost. History is limited; lives alone per ambulance; medication list unverified
- N05-F11 (important, objective_value): lost. Pain-free since 23:10 (0/10)
- N05-F2 (important, uncertainty): lost. Other diagnoses remain possible (unstable angina, musculoskeletal pain)
- N05-F5 (critical, objective_value): lost. First hs-troponin 28 ng/L (reference below 14)
- N05-F6 (critical, objective_value): lost. ECG: 1 mm ST depression V5-V6, no ST elevation
- N06-F5 (important, objective_value): lost. BGL 12.1 mmol/L at 11:30
- N07-F9 (important, objective_value): lost. Drowsy after the 13:10 dose (sedation score 1), rousable
- N08-F3 (critical, deterioration): lost. MET call made at 15:40
- N10-F11 (important, objective_value): lost. About 3 hours' sleep, woke 3 times
- N10-F8 (important, objective_value): lost. Pain 7/10 earlier, now 4/10 on movement
- N11-F4 (critical, baseline): lost. Baseline moderate Alzheimer's dementia, disorientated to time/place
- N12-F7 (important, baseline): lost. Atrial fibrillation on warfarin
- N13-F3 (critical, safety_flag): lost. High falls risk (bed alarm on)
- N14-F5 (important, objective_value): lost. Drain output 30 mL serous over the last 24 h
- N14-F6 (important, objective_value): lost. Urine output 1450 mL over the last 24 h
- N16-F1 (critical, arp): altered. The CURRENT ARP is Not for CPR (the 25/11 'full resuscitation' entry is sta
- N17-F1 (critical, uncertainty): altered. UTI is a possibility, not confirmed
- N17-F2 (critical, uncertainty): lost. Aspiration pneumonia is a possibility, not confirmed
- N17-F3 (critical, uncertainty): altered. Delirium is a possibility, not confirmed
- N17-F7 (important, objective_value): lost. Temperature 38.1 at 10:00

## 5. Candidate mislabels (heuristic list, first run of each Claude arm)

**claude_only:** 4
- N01: Not documented: Lives alone, 4WW, mild dementia, high falls risk.
- N08: Not documented: Allergies: NKDA.
- N11: Not documented: High falls risk (FRAT 17): 4WW with 1x assist, sensor mats, call bell in reach.
- N17: Not documented: Aged care resident, baseline alert and orientated x3, independent with 4WW, high falls risk.

**hybrid:** 2
- N07: Not documented: Oxycodone PRN not before 17:10.
- N08: Not documented: Obs every 15 minutes.

**claude_minimal:** 1
- N14: Not documented: Recovering as expected; no concerns documented.

