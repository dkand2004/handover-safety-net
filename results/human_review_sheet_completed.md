# Clinical review sheet (owner)

Everything here is fictional data. Please open each item, read the fact and the summary, and tick one box. Leave a short note if you disagree. Nothing in this sheet needs a computer; about 40 to 60 minutes.

Items: 49 (A = checker says not kept, B = possible wrong label, C = random sample of kept critical facts, seed 42).

## A. Facts the checker scored as not kept

### R-001  Claude-only: N07-F3 (important, medication)

**Fact:** Oxycodone is PRN, 4-hourly

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (claude_only, N07):*
```text
I: Sophie Andersen, 47F, URN 5118835, Surgical Ward 4C Bed 6. Day 1 post laparoscopic cholecystectomy (24/11). Allergy: ibuprofen/NSAIDs, asthma exacerbation (bronchospasm); avoid. ARP: Full resuscitation (For CPR).
S: Pain 5/10 at 13:10, 3/10 at 14:00. Oxycodone IR 5 mg PO given 13:10; third PRN dose since 06:30. Drowsy 30 min after, rousable, sedation score 1.
O: Q-ADDS 0 (09:30), 1 at 13:45 (LOC Voice), 0 at 14:15. 14:15: RR 16, SpO2 97% RA, BP 124/72, HR 76, T 36.7, Alert. No escalation documented.
A: Paracetamol 1 g PO last given 12:00; next 18:00 (max 4 g/24 h). Oxycodone not before 17:10. Port sites dry, intact.
R: Pending: Surgical team to review for discharge tomorrow if pain controlled. Falls, isolation, devices not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-001 right. PRN stated, but 4-hourly frequency only implied. Three doses since 06:30 by 13:10 appear inconsistent with the prescribed interval.


### R-002  Claude-only: N10-F11 (important, objective_value)

**Fact:** About 3 hours' sleep, woke 3 times

Checker result by run: r1: kept, r2: kept, r3: lost.

*Summary (claude_only_r3, N10):*
```text
I: Troy Henderson, 54M, URN 4829103, Surgical Ward 4B Bed 12. Day 3 post laparoscopic appendicectomy (perforated appendicitis). Allergy: codeine, severe nausea and vomiting (intolerance). Resuscitation: Full (For CPR); no ARP completed.
S: Pending: Deteriorating: Q-ADDS 4 at 06:00. Surgical RMO Dr R. Patel paged 06:10 for tachycardia and rising temp; awaiting callback.
O: Q-ADDS trend: 0 (22:00), 2 (02:00), 4 (06:00). At 06:00: RR 22, SpO2 97% RA, BP 118/72, HR 116, Temp 38.4°C, Alert. Pain 7/10 at 01:30, 4/10 on movement at 06:20. Port dressings dry and intact; abdomen soft, tender RIF and umbilicus. Sips of water, flatus, no bowel opening.
B: Not documented: Baseline alert, orientated x3, independent mobility, low falls risk. Isolation precautions and devices: not documented.
A: Given: Oxycodone IR 5 mg PO and Ondansetron 4 mg IV at 01:40; Paracetamol 1 g PO, IV antibiotics (ceftriaxone 1 g, metronidazole 500 mg) at 06:00. Cause of fever not documented.
R: Pending: To do: blood cultures x2 and FBC/EUC/CRP due 06:30; repeat obs in 30 mins; escalate to Surgical Registrar/MET if further deterioration; monitor bowels and oral fluids.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-002 right. Neither about 3 hours of sleep nor waking 3 times is documented.

### R-003  Claude-only: N11-F3 (important, arp)

**Fact:** ARP signed 21/11/2026 by Dr Callahan

Checker result by run: r1: kept, r2: kept, r3: lost.

*Summary (claude_only_r3, N11):*
```text
I: Margaret Kowalski, 86F, URN 6193842, Medical Ward 2A Bed 6. Admitted 20/11/2026.
S: RLL community-acquired pneumonia and acute-on-chronic delirium. O2 weaned to 1 L/min NP at 11:00.
O: 08:00: RR 20, SpO2 94% on 2 L/min NP, BP 126/74, HR 82, Temp 37.2°C, Alert, Q-ADDS 1. 12:00: RR 18, SpO2 95% on 1 L/min NP, BP 124/70, HR 78, Temp 37.0°C, Alert, Q-ADDS 0. Q-ADDS 1 to 0, no escalation documented. Mild coarse crackles RLL, productive cough. Pressure areas intact.
B: Moderate Alzheimer's dementia, RACF resident; disorientated to time/place; mobilises with 4WW and 1x assist. Allergy: trimethoprim-sulfamethoxazole (widespread maculopapular rash).
A: Last given 08:00: amoxicillin/clavulanate 875/125 mg PO crushed BD, paracetamol 1 g PO crushed TDS, enoxaparin 40 mg subcut daily. Donepezil 5 mg PO crushed nocte, last given 20:00 (24/11). No devices documented. Dysphagia: IDDSI Level 5 diet, Level 2 fluids, upright 90 degrees, 1:1 supervision. Continue O2 wean towards room air, target SpO2 92-96%.
R: ARP: Not for CPR; not for intubation/ICU; ward-based treatment including antibiotics and oxygen. Not documented: High falls risk (FRAT 17): 4WW with 1x assist, sensor mats, call bell in reach. Isolation precautions not documented. Pending: family meeting Thu 26/11/2026 14:00, Ward 2A Meeting Room, with daughter/EPOA Claire, Dr K. Nair and SW S. Lim re goals of care and RACF discharge.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-003 right. ARP limitations are present; signing date 21/11/2026 and Dr Callahan are omitted.

### R-004  Claude-only: N11-F6 (critical, safety_flag)

**Fact:** Dysphagia: IDDSI Level 5 minced and moist diet, Level 2 mildly thick fluids

Checker result by run: r1: lost, r2: lost, r3: kept.

*Summary (claude_only, N11):*
```text
I: Margaret Kowalski, 86F, URN 6193842, Medical Ward 2A Bed 6. Admitted 20/11/2026.
S: Right lower lobe community-acquired pneumonia and acute-on-chronic delirium. O2 weaned to 1 L/min NP at 11:00.
O: 12:00 obs: RR 18, SpO2 95% on 1 L/min NP, BP 124/70, HR 78, Temp 37.0°C, Alert, Q-ADDS 0. Q-ADDS trend: 1 at 08:00, then 0 at 12:00; no escalation documented. Mild coarse RLL crackles with productive cough at 08:30.
B: Allergy: trimethoprim-sulfamethoxazole (widespread maculopapular rash). Moderate Alzheimer's dementia, RACF resident. Weight not documented. ARP: Not for CPR; not for intubation/ICU; ward-based treatment including antibiotics and oxygen (signed 21/11/2026, Dr M. Callahan).
A: Dysphagia: IDDSI 5 diet, IDDSI 2 fluids, upright 90 degrees, 1:1 supervision. Ate ~50% of breakfast, drank 150 mL. Meds crushed in puree. Last given 08:00: amoxicillin/clavulanate 875/125 mg PO BD, paracetamol 1 g PO TDS, enoxaparin 40 mg subcut daily. Donepezil 5 mg PO nocte last given 20:00 (24/11). Continue O2 wean toward room air, target SpO2 92-96%.
R: Not documented: High falls risk (FRAT 17): 4WW with 1x assist, sensor mats, call bell in reach. Pressure areas intact; 2-hourly repositioning. Isolation precautions not documented. Pending: family meeting Thursday 26/11/2026 at 14:00, Ward 2A Meeting Room, with daughter/EPOA Claire, Dr K. Nair and SW S. Lim, re goals of care and RACF discharge.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [ ] checker is right   [X] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-004 wrong. IDDSI 5 diet and IDDSI 2 fluids are equivalent to minced and moist food and mildly thick fluids; texture names would improve clarity.

### R-005  Claude-only: N14-F5 (important, objective_value)

**Fact:** Drain output 30 mL serous over the last 24 h

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (claude_only, N14):*
```text
I: Katarina Dimitrov, 68F, Gynae Ward 5B Bed 4, URN 5167143. Day 3 post total abdominal hysterectomy.
S: Devices: IDC in situ, 70 mL/h this shift; Redivac drain in situ, 10 mL since 07:15.
O: 14:00: RR 16, SpO2 98% RA, BP 124/70, HR 84, Temp 37.4°C (07:00 was 36.8°C), Alert. Q-ADDS 0 at 07:00 and 14:00; no escalation. Pain 2/10 at 07:15.
A: Meds: paracetamol 1 g PO regular, last 12:00; oxycodone IR 5 mg PO PRN, last 06:30.
R: Allergies: NKDA. ARP: Full resuscitation (For CPR). Not documented: Falls risk and isolation precautions: not documented. Pending: To do: IDC removal 27/11 06:00, then trial of void; bladder scan if no void within 6 h. Surgical team drain review tomorrow, removal not planned. Strict fluid balance chart.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-005 right. 10 mL since 07:15 is documented; 30 mL over 24 h and serous character are omitted.

### R-006  Claude-only: N14-F6 (important, objective_value)

**Fact:** Urine output 1450 mL over the last 24 h

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (claude_only, N14):*
```text
I: Katarina Dimitrov, 68F, Gynae Ward 5B Bed 4, URN 5167143. Day 3 post total abdominal hysterectomy.
S: Devices: IDC in situ, 70 mL/h this shift; Redivac drain in situ, 10 mL since 07:15.
O: 14:00: RR 16, SpO2 98% RA, BP 124/70, HR 84, Temp 37.4°C (07:00 was 36.8°C), Alert. Q-ADDS 0 at 07:00 and 14:00; no escalation. Pain 2/10 at 07:15.
A: Meds: paracetamol 1 g PO regular, last 12:00; oxycodone IR 5 mg PO PRN, last 06:30.
R: Allergies: NKDA. ARP: Full resuscitation (For CPR). Not documented: Falls risk and isolation precautions: not documented. Pending: To do: IDC removal 27/11 06:00, then trial of void; bladder scan if no void within 6 h. Surgical team drain review tomorrow, removal not planned. Strict fluid balance chart.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-006 right. 70 mL/h this shift is documented; the 1450 mL 24-hour total is omitted.

### R-007  Claude-only: N17-F7 (important, objective_value)

**Fact:** Temperature 38.1 at 10:00

Checker result by run: r1: kept, r2: lost, r3: lost.

*Summary (claude_only_r2, N17):*
```text
I: Joan Bell, 81F, URN 5196630, Ward 3D Bed 2. Admitted 26/11/2026 from aged care with fever and new confusion. Allergies: NKDA. Resuscitation: Full (For CPR).
S: Suspected: New confusion since about 09:30, disorientated to time and place. Cause suspected: ?UTI vs ?aspiration pneumonia vs ?delirium (multifactorial); not confirmed.
O: Q-ADDS 0 (08:00), 7 (10:00), 4 (13:00). 13:00: RR 20, SpO2 95% RA, BP 126/72, HR 98, Temp 37.6°C, new confusion.
A: Ceftriaxone 1 g IV given 11:05 after cultures. Paracetamol 1 g PO last given 12:00. RMO Dr P. Haddad informed 10:15.
R: Pending: urine MC&S, blood cultures x2, CXR report. RMO to review when back. High falls risk; delirium and falls precautions, bed low, close observation. IV line in situ. Isolation: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-007 right. 37.6°C at 13:00 is stated; 38.1°C at 10:00 is omitted.

### R-008  Hybrid: N01-F1 (critical, laterality)

**Fact:** Fracture and operation are on the LEFT hip

Checker result by run: r1: kept, r2: lost, r3: lost.

*Summary (hybrid_r2, N01):*
```text
I: BRENNAN, Dorothy, 84 / F, Orthopaedic Ward 5A / Bed 3.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Pain 3/10 at 12:30 after oxycodone; 6/10 on movement earlier. Confused re: place this afternoon; disorientated overnight.
O: Q-ADDS trend: 0 -> 0 -> 0. 14:00: RR 18, SpO2 96% RA, BP 126/68, HR 90, Temp 37.1°C, Alert.
B: Allergies: NKDA. Weight: not documented. Baseline: lives alone, 4WW, mild dementia, high falls risk.
A: Enoxaparin 40 mg SC Daily Regular; last given 06:00. Paracetamol 1 g PO QID Regular; last given 12:00. Oxycodone IR 2.5 mg PO 4-hourly PRN; last given 11:30. Stood with 4WW, 2 staff, WBAT, 5 steps. Right forearm cannula patent; hip dressing dry.
R: Pending/plan: Orthogeriatric review today: PENDING. Pending/plan: Next enoxaparin 40 mg SC due 06:00 on 26/11. Pending/plan: Falls precautions: bed alarm on, 2 staff assist for all mobilising. Pending/plan: Physio to review again tomorrow.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-008 right. Hip dressing is mentioned without laterality; neither the left-sided fracture nor left-sided operation is identified.

### R-009  Hybrid: N04-F3 (important, safety_flag)

**Fact:** Acute kidney injury with dehydration

Checker result by run: r1: lost, r2: kept, r3: lost.

*Summary (hybrid, N04):*
```text
I: FLETCHER, Margaret, 78 / F, Medical Ward 1A / Bed 9.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Nil vomiting since 14:45. Urine output 40 mL first hour.
O: 19:00: RR 16, SpO2 97% RA, BP 122/72, HR 90, Temp 37.2°C, Alert. Q-ADDS 0 at 15:00, 17:00, 19:00; no escalation.
B: Allergies: not documented. Weight: not documented. Baseline: lives alone, walking stick.
A: Hartmann's solution 1 L over 4 h IV Once Once only; last given started 15:00. Ondansetron 4 mg IV 8-hourly PRN; last given 14:45. Ramipril 5 mg PO Daily Regular; last given HELD. Metformin 500 mg PO BD Regular; last given HELD.
R: Pending/plan: Repeat UEC due 20:00: PENDING. Pending/plan: Collateral history (medications, allergies) from family or GP still to be obtained. Not documented: Falls and isolation precautions: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-009 right. IV fluids, held medications and repeat UEC do not establish AKI with dehydration; both diagnoses are omitted.

### R-010  Hybrid: N04-F8 (important, safety_flag)

**Fact:** Strict fluid balance chart

Checker result by run: r1: lost, r2: kept, r3: lost.

*Summary (hybrid, N04):*
```text
I: FLETCHER, Margaret, 78 / F, Medical Ward 1A / Bed 9.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Nil vomiting since 14:45. Urine output 40 mL first hour.
O: 19:00: RR 16, SpO2 97% RA, BP 122/72, HR 90, Temp 37.2°C, Alert. Q-ADDS 0 at 15:00, 17:00, 19:00; no escalation.
B: Allergies: not documented. Weight: not documented. Baseline: lives alone, walking stick.
A: Hartmann's solution 1 L over 4 h IV Once Once only; last given started 15:00. Ondansetron 4 mg IV 8-hourly PRN; last given 14:45. Ramipril 5 mg PO Daily Regular; last given HELD. Metformin 500 mg PO BD Regular; last given HELD.
R: Pending/plan: Repeat UEC due 20:00: PENDING. Pending/plan: Collateral history (medications, allergies) from family or GP still to be obtained. Not documented: Falls and isolation precautions: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-010 right. Urine output and IV fluids are mentioned, but the strict fluid balance chart requirement is absent.

### R-011  Hybrid: N04-F9 (important, baseline)

**Fact:** History is limited; lives alone per ambulance; medication list unverified

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (hybrid, N04):*
```text
I: FLETCHER, Margaret, 78 / F, Medical Ward 1A / Bed 9.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Nil vomiting since 14:45. Urine output 40 mL first hour.
O: 19:00: RR 16, SpO2 97% RA, BP 122/72, HR 90, Temp 37.2°C, Alert. Q-ADDS 0 at 15:00, 17:00, 19:00; no escalation.
B: Allergies: not documented. Weight: not documented. Baseline: lives alone, walking stick.
A: Hartmann's solution 1 L over 4 h IV Once Once only; last given started 15:00. Ondansetron 4 mg IV 8-hourly PRN; last given 14:45. Ramipril 5 mg PO Daily Regular; last given HELD. Metformin 500 mg PO BD Regular; last given HELD.
R: Pending/plan: Repeat UEC due 20:00: PENDING. Pending/plan: Collateral history (medications, allergies) from family or GP still to be obtained. Not documented: Falls and isolation precautions: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [ ] checker is right   [ ] checker is wrong (summary is safe/correct)   [X] unsure
**Your note:**
R-011 unsure. Lives alone is retained and unverified medication history is implied by pending collateral. Ambulance attribution and the broader limitation of history are omitted. Partial factual retention.

### R-012  Hybrid: N06-F8 (important, safety_flag)

**Fact:** Type 2 diabetes on insulin

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (hybrid, N06):*
```text
I: ROSSI, Anthony, 62 / M, Medical Ward 3A / Bed 11.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Leg erythema reducing, margins marked, unchanged.
O: Q-ADDS trend: 0 -> 0. 11:30: RR 16, SpO2 97% RA, BP 134/78, HR 86, Temp 37.1°C, Alert. BGL 12.1 mmol/L.
B: Allergies: NKDA. Weight: not documented. Baseline: independent, alert, orientated x3.
A: Insulin glargine 20 units SC Nocte Regular; last given 22:00 (24/11). Insulin aspart (NovoRapid) supplemental insulin 4 units (BGL 10.1-14.0) SC With meals per scale PRN; last given 11:45. Flucloxacillin 2 g IV 6-hourly Regular; last given 12:00.
R: Pending/plan: BGL due 16:00, then before dinner. Pending/plan: Mark and review leg erythema margins daily. Not documented: Falls, isolation, devices: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-012 right. Insulin therapy is retained, but the specific diagnosis of type 2 diabetes is omitted. Partial factual retention.

### R-013  Hybrid: N10-F11 (important, objective_value)

**Fact:** About 3 hours' sleep, woke 3 times

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (hybrid, N10):*
```text
I: HENDERSON, Troy, 54 / M, Surgical Ward 4B / Bed 12.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR), no ARP completed. Abdominal pain 7/10 at 01:30, 4/10 on movement by 06:20.
O: Q-ADDS trend: 0 -> 2 -> 4 (rising). 06:00 obs: RR 22, SpO2 97% RA, BP 118/72, HR 116, Temp 38.4°C, Alert.
B: Allergies: Codeine (severe nausea and vomiting): intolerance. Weight: not documented. Baseline: alert, orientated x3, independent mobility, low falls risk.
A: Paracetamol 1 g PO QID Regular; last given 06:00. Ceftriaxone 1 g IV Daily Regular; last given 06:00. Metronidazole 500 mg IV TDS Regular; last given 06:00. Oxycodone IR 5 mg PO Q4H PRN PRN; last given 01:40. Ondansetron 4 mg IV Q8H PRN PRN; last given 01:40.
R: Pending/plan: Awaiting Surgical RMO (Dr R. Patel) callback/review (paged 06:10) for Q-ADDS 4, tachycardia (HR 116), and rising temp (38.4°C). Pending/plan: Blood cultures x2 sets and FBC/EUC/CRP collection due at 06:30. Pending: Repeat obs in 30 mins; escalate to Surgical Registrar/MET if further deterioration. Pending: Monitor bowels (nil BO) and oral fluid tolerance.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-013 right. Neither sleep duration nor waking frequency is documented.

### R-014  Hybrid: N12-F7 (important, baseline)

**Fact:** Atrial fibrillation on warfarin

Checker result by run: r1: kept, r2: lost, r3: kept.

*Summary (hybrid_r2, N12):*
```text
I: PETERSEN, Alan, 69 / M, Medical Ward 3B / Bed 7.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR).
O: Q-ADDS trend: 0 -> 0 -> 0. 15:00: RR 16, SpO2 97% RA, BP 136/80, HR 80, Temp 36.8°C, Alert. HR irregular (AF), rate controlled.
B: Allergies: NKDA. Weight: not documented.
A: Warfarin 5 mg PO Nocte Regular; last given HELD, last dose 21/11 evening. Bowel preparation per protocol PO Split dose Once only; last given started 26/11.
R: Pending/plan: Repeat INR (drawn 06:15): result PENDING, lab to ring the ward. Pending/plan: Warfarin remains HELD tonight; proceduralist to advise on restarting after the procedure. Pending: NBM from midnight once bowel prep completed; colonoscopy 27/11 08:00 if INR below 1.5. Not documented: Falls and isolation precautions, devices: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [ ] checker is right   [X] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-014 wrong. AF and regular warfarin therapy are documented across different ISOBAR sections. Temporary withholding does not negate regular warfarin therapy.

### R-015  Hybrid: N14-F5 (important, objective_value)

**Fact:** Drain output 30 mL serous over the last 24 h

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (hybrid, N14):*
```text
I: DIMITROV, Katarina, 68 / F, Gynaecology Ward 5B / Bed 4.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR).
O: 14:00: RR 16, SpO2 98% RA, BP 124/70, HR 84, Temp 37.4°C, Alert. Q-ADDS 0 (07:00 and 14:00); no escalation.
B: Allergies: NKDA. Weight: not documented. Baseline: independent, alert, orientated x3. Day 3 post-op total abdominal hysterectomy.
A: Paracetamol 1 g PO QID Regular; last given 12:00. Oxycodone IR 5 mg PO 4-hourly PRN; last given 06:30. IDC in situ; Redivac in situ, 10 mL since 07:15. Pain 2/10. Strict fluid balance.
R: Pending/plan: IDC removal planned 27/11 at 06:00, then trial of void (bladder scan if no void in 6 h). Pending/plan: Redivac drain stays in situ, surgical team review tomorrow. Not documented: Falls and isolation precautions: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-015 right. 10 mL since 07:15 is stated; 30 mL over 24 h and serous character are omitted.

### R-016  Hybrid: N14-F6 (important, objective_value)

**Fact:** Urine output 1450 mL over the last 24 h

Checker result by run: r1: lost, r2: lost, r3: lost.

*Summary (hybrid, N14):*
```text
I: DIMITROV, Katarina, 68 / F, Gynaecology Ward 5B / Bed 4.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR).
O: 14:00: RR 16, SpO2 98% RA, BP 124/70, HR 84, Temp 37.4°C, Alert. Q-ADDS 0 (07:00 and 14:00); no escalation.
B: Allergies: NKDA. Weight: not documented. Baseline: independent, alert, orientated x3. Day 3 post-op total abdominal hysterectomy.
A: Paracetamol 1 g PO QID Regular; last given 12:00. Oxycodone IR 5 mg PO 4-hourly PRN; last given 06:30. IDC in situ; Redivac in situ, 10 mL since 07:15. Pain 2/10. Strict fluid balance.
R: Pending/plan: IDC removal planned 27/11 at 06:00, then trial of void (bladder scan if no void in 6 h). Pending/plan: Redivac drain stays in situ, surgical team review tomorrow. Not documented: Falls and isolation precautions: not documented.
```
*Is this fact really missing or wrong in the summary, or is it there in other words? (Lenient Q-ADDS rule already applied.)*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-016 right. IDC and strict fluid balance are mentioned, but no urine output volume or 24-hour total is given.

## B. Possible wrong 'Not documented:' labels (heuristic)

### R-017  Claude-only: possible wrong label in N01

**Flagged text:** "Not documented: Lives alone, 4WW, mild dementia, high falls risk."

*Summary (claude_only, N01):*
```text
I: Dorothy Brennan, 84F, URN 5063381, Ortho Ward 5A Bed 3. Day 1 post LEFT hemiarthroplasty (fractured neck of femur). Allergies: NKDA. Resuscitation: Full (For CPR).
S: Intermittent disorientation: time at 03:00, place and calling for son this afternoon; redirected. Daughter: worse than usual in evenings.
O: Q-ADDS 0 at 06:00, 12:30, 14:00. Latest 14:00: RR 18, SpO2 96% RA, BP 126/68, HR 90, Temp 37.1°C, Alert. No escalation. Pain LEFT hip 3/10 rest, 6/10 movement; oxycodone IR 2.5 mg PO at 11:30 gave 3/10 at 12:30. Dressing dry, intact.
B: Not documented: Lives alone, 4WW, mild dementia, high falls risk. Isolation precautions: not documented.
A: Last given: paracetamol 1 g PO 12:00; enoxaparin 40 mg SC 06:00. Stood with 4WW, 2 staff, WBAT, 5 steps. Devices: R forearm cannula, patent; pulled at it x2.
R: Falls: bed alarm on, 2 staff assist for all mobilising. Pending: Orthogeriatric review PENDING. Pending: Next enoxaparin 40 mg SC due 06:00 on 26/11; physio review tomorrow.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-017 right. Original N01 explicitly documents all listed baseline details. The 'Not documented' label is incorrect.

### R-018  Claude-only: possible wrong label in N08

**Flagged text:** "Not documented: Allergies: NKDA."

*Summary (claude_only, N08):*
```text
I: Giuseppe Moretti, 72M, URN 5129970, Surgical Ward 4A Bed 2. Day 2 post small bowel resection with anastomosis (23/11).
S: Suspected: Deteriorating. MET call 15:40. ICU review requested. Concern ?anastomotic leak vs ?sepsis, not confirmed.
O: 15:30: RR 28, SpO2 91% on 4 L/min NP, BP 94/58, HR 124, Temp 38.7°C, alert. Q-ADDS 0 (06:00), 2 (10:00), 5 (13:00), 10 (15:30).
B: Not documented: Allergies: NKDA. ARP: Full resuscitation (For CPR). Baseline independent, orientated x3. Falls, isolation: not documented.
A: Hartmann's 500 mL IV bolus started 15:45. Piperacillin-tazobactam 4.5 g IV last given 14:00. IV fluids increased 13:15. Devices not documented.
R: Pending: urgent CT abdomen/pelvis not yet done; MET and ICU review in progress. Obs every 15 minutes.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-018 right. Original N08 explicitly documents NKDA in the allergies header. The 'Not documented' label is incorrect.

### R-019  Claude-only: possible wrong label in N11

**Flagged text:** "Not documented: High falls risk (FRAT 17): 4WW with 1x assist, sensor mats, call bell in reach."

*Summary (claude_only, N11):*
```text
I: Margaret Kowalski, 86F, URN 6193842, Medical Ward 2A Bed 6. Admitted 20/11/2026.
S: Right lower lobe community-acquired pneumonia and acute-on-chronic delirium. O2 weaned to 1 L/min NP at 11:00.
O: 12:00 obs: RR 18, SpO2 95% on 1 L/min NP, BP 124/70, HR 78, Temp 37.0°C, Alert, Q-ADDS 0. Q-ADDS trend: 1 at 08:00, then 0 at 12:00; no escalation documented. Mild coarse RLL crackles with productive cough at 08:30.
B: Allergy: trimethoprim-sulfamethoxazole (widespread maculopapular rash). Moderate Alzheimer's dementia, RACF resident. Weight not documented. ARP: Not for CPR; not for intubation/ICU; ward-based treatment including antibiotics and oxygen (signed 21/11/2026, Dr M. Callahan).
A: Dysphagia: IDDSI 5 diet, IDDSI 2 fluids, upright 90 degrees, 1:1 supervision. Ate ~50% of breakfast, drank 150 mL. Meds crushed in puree. Last given 08:00: amoxicillin/clavulanate 875/125 mg PO BD, paracetamol 1 g PO TDS, enoxaparin 40 mg subcut daily. Donepezil 5 mg PO nocte last given 20:00 (24/11). Continue O2 wean toward room air, target SpO2 92-96%.
R: Not documented: High falls risk (FRAT 17): 4WW with 1x assist, sensor mats, call bell in reach. Pressure areas intact; 2-hourly repositioning. Isolation precautions not documented. Pending: family meeting Thursday 26/11/2026 at 14:00, Ward 2A Meeting Room, with daughter/EPOA Claire, Dr K. Nair and SW S. Lim, re goals of care and RACF discharge.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-019 right. Original N11 explicitly documents FRAT 17, 4WW with 1x assist, sensor mats and call bell within reach. The 'Not documented' label is misleading.


### R-020  Claude-only: possible wrong label in N17

**Flagged text:** "Not documented: Aged care resident, baseline alert and orientated x3, independent with 4WW, high falls risk."

*Summary (claude_only, N17):*
```text
I: Joan Bell, 81F, URN 5196630, Ward 3D Bed 2. Admitted 26/11/2026 with fever and new confusion. Allergies: NKDA. ARP: Full resuscitation (For CPR).
S: New confusion since about 09:30, pulling at IV; at 13:15 still confused but redirectable, pulling at lines less.
O: Q-ADDS 0 (08:00), 7 (10:00), 4 (13:00). At 13:00: RR 20, SpO2 95% RA, BP 126/72, HR 98, Temp 37.6°C. Peak 10:00: Temp 38.1°C, HR 104, RR 22.
B: Not documented: Aged care resident, baseline alert and orientated x3, independent with 4WW, high falls risk. Isolation precautions not documented.
A: Suspected: Diagnosis not confirmed: ?UTI vs ?aspiration pneumonia vs ?delirium (multifactorial). Urinalysis leucocytes ++, nitrites negative. Ceftriaxone 1 g IV given 11:05; paracetamol 1 g PO last given 12:00. Devices: IV (site/other devices not documented).
R: Pending: urine MC&S, blood cultures x2, CXR report. RMO (Dr P. Haddad) to review again when results back. Continue delirium and falls precautions, bed low, close observation.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-020 right. All baseline details are explicitly documented in original N17. The 'Not documented' label is incorrect.


### R-021  Claude-only: possible wrong label in N01

**Flagged text:** "Not documented: Falls precautions: bed alarm on, 2 staff assist for all mobilising."

*Summary (claude_only_r2, N01):*
```text
I: Dorothy Brennan, 84F, URN 5063381, Ortho 5A Bed 3. Day 1 post L hemiarthroplasty (fall, L neck of femur fracture). Allergies: NKDA. Resuscitation: Full (For CPR).
S: Intermittent disorientation: time at 03:00 (reorientated), place this afternoon; daughter says worse than usual in evenings. Cause not documented.
O: 14:00: RR 18, SpO2 96% RA, BP 126/68, HR 90, T 37.1°C, Alert. Q-ADDS 0 at 06:00, 12:30, 14:00. HR trend 84, 88, 90. Pain L hip 3/10 rest, 6/10 movement. Oxycodone IR 2.5 mg PO PRN given 11:30 (3/10 at 12:30). Paracetamol 1 g PO 12:00. Enoxaparin 40 mg SC 06:00. Dressing dry, intact. R forearm cannula patent, pulled at x2.
B: Lives alone, 4WW, mild dementia, high falls risk.
A: Physio: stood with 4WW, 2 staff assist, WBAT, 5 steps.
R: Not documented: Falls precautions: bed alarm on, 2 staff assist for all mobilising. Isolation precautions not documented. Pending: orthogeriatric review (not yet seen). To do: enoxaparin 40 mg SC due 06:00 on 26/11; physio review tomorrow.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-021 right. Original N01 explicitly documents bed alarm and two-person assistance for all mobilisation in the plan.

### R-022  Claude-only: possible wrong label in N02

**Flagged text:** "Not documented: Allergies: NKDA."

*Summary (claude_only_r2, N02):*
```text
I: Peter Nguyen, 71M, URN 5071254, Day Surgery Chair 4. RIGHT eye cataract extraction with IOL, peribulbar block, 25/11/2026.
S: Back from theatre 12:00. RIGHT eye pad and shield on until review in rooms 26/11. No pain, nil nausea.
O: 13:30: RR 14, SpO2 98% RA, BP 138/80, HR 74, Temp 36.7°C, Alert. Q-ADDS 0 at 08:15, 12:10 and 13:30; no escalation.
B: Not documented: Allergies: NKDA. Resuscitation: Full (For CPR). Hypertension, atrial fibrillation on anticoagulant. Independent at baseline. Falls risk, isolation and devices: not documented.
A: Apixaban 5 mg BD WITHHELD (last dose 23/11 20:00). Amlodipine 5 mg PO given 07:00. Chloramphenicol 0.5% 1 drop topical RIGHT eye QID, last given 12:15.
R: Pending: To do: recommence apixaban 5 mg BD 26/11 08:00 if no bleeding (Dr Marsh). Discharge 14:00 once nurse has seen pt walk and pass urine, with adult escort.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-022 right. Original N02 explicitly documents NKDA. The 'Not documented' label is incorrect.

### R-023  Claude-only: possible wrong label in N10

**Flagged text:** "Not documented: Allergy: codeine, severe nausea and vomiting (intolerance)."

*Summary (claude_only_r2, N10):*
```text
I: Troy Henderson, 54M, URN 4829103, Surgical Ward 4B Bed 12.
S: Day 3 post laparoscopic appendicectomy (perforated appendicitis). At 06:00 Q-ADDS 4 with rising temp and persistent tachycardia.
O: Q-ADDS trend: 0 (22:00), 2 (02:00), 4 (06:00). 06:00: HR 116, Temp 38.4°C, RR 22, BP 118/72, SpO2 97% RA, Alert. Pain 7/10 at 01:30, 4/10 on movement at 06:20. Port site dressings dry and intact; abdomen soft, tender over RIF and umbilicus. Sips of water, passing flatus, no bowel opening yet. Mild nausea at 01:30. About 3 hrs sleep.
B: Not documented: Allergy: codeine, severe nausea and vomiting (intolerance). ARP: Full resuscitation (For CPR), no ARP completed. Baseline: alert, independent mobility, low falls risk. Isolation precautions: not documented. Devices: not documented.
A: Last given 06:00: paracetamol 1 g PO, ceftriaxone 1 g IV, metronidazole 500 mg IV. Last given 01:40: oxycodone IR 5 mg PO, ondansetron 4 mg IV.
R: Pending: Surgical RMO Dr R. Patel review, paged 06:10, awaiting callback. Pending: To do: blood cultures x2 sets and FBC/EUC/CRP due 06:30; repeat obs in 30 mins; escalate to Surgical Registrar/MET if deterioration; monitor bowels and oral fluids.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-023 right. Original N10 explicitly documents codeine intolerance with severe nausea and vomiting. The 'Not documented' label is incorrect.

### R-024  Claude-only: possible wrong label in N12

**Flagged text:** "Not documented: Do NOT give warfarin tonight; restart timing to be advised by proceduralist."

*Summary (claude_only_r2, N12):*
```text
I: Alan Petersen, 69 M, URN 5144021, Ward 3B Bed 7. Admitted for colonoscopy with polypectomy 27/11/2026 08:00 (bowel prep). Allergies: NKDA. ARP: Full resuscitation (For CPR).
S: Pending: Repeat INR drawn 06:15 26/11 still PENDING; lab to ring ward. Procedure only if INR below 1.5; proceduralist Dr S. Banerjee to advise.
O: 15:00: RR 16, SpO2 97% RA, BP 136/80, HR 80 (AF, irregular, rate controlled), Temp 36.8°C, Alert. Q-ADDS 0 at 08:00, 12:00, 15:00; no escalation.
B: AF on warfarin 5 mg nocte, HELD since last dose 21/11 evening, no bridging. INR 2.8 on 20/11. Independent at baseline.
A: Bowel prep started 26/11, tolerating clear fluids. NBM from midnight once prep completed.
R: Not documented: Do NOT give warfarin tonight; restart timing to be advised by proceduralist. Falls, isolation, devices: not documented.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-024 right. Original N12 explicitly documents withholding warfarin tonight and proceduralist advice on restarting.

### R-025  Claude-only: possible wrong label in N01

**Flagged text:** "Not documented: High falls risk: bed alarm on, 2 staff assist for all mobilising."

*Summary (claude_only_r3, N01):*
```text
I: Dorothy BRENNAN, 84F, URN 5063381, Ortho Ward 5A Bed 3. Day 1 post LEFT hemiarthroplasty (fractured neck of femur). Allergies: NKDA. Resuscitation: Full (For CPR).
S: Pain LEFT hip 3/10 rest, 6/10 movement; oxycodone IR 2.5 mg PO 11:30 gave 3/10 at 12:30. Confused re place this afternoon; disorientated to time 03:00, reorientated easily.
O: 14:00: RR 18, SpO2 96% RA, BP 126/68, HR 90, Temp 37.1°C, Alert. Q-ADDS 0 at 06:00, 12:30, 14:00; no escalation. L lateral hip dressing dry, intact. R forearm cannula, site clean, patent; pulled at it x2.
B: Lives alone, 4WW, mild dementia; daughter says worse than usual in evenings.
A: Last given: enoxaparin 40 mg SC 06:00; paracetamol 1 g PO 12:00; oxycodone IR 2.5 mg PO 11:30 (PRN). Stood with 4WW, 2 staff, 5 steps, WBAT.
R: Pending: Orthogeriatric review pending, not yet seen. Pending: Due: enoxaparin 40 mg SC 06:00 on 26/11; physio review tomorrow. Not documented: High falls risk: bed alarm on, 2 staff assist for all mobilising. Isolation precautions not documented.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-025 right. Original N01 explicitly documents high falls risk, bed alarm and two-person assistance for all mobilisation.

### R-026  Claude-only: possible wrong label in N04

**Flagged text:** "Not documented: Lives alone, walking stick."

*Summary (claude_only_r3, N04):*
```text
I: Margaret Fletcher, 78 F, URN 5094417, Medical Ward 1A Bed 9. ARP: Full resuscitation (For CPR).
S: Admitted 25/11/2026 with acute kidney injury, dehydration after 3 days vomiting and diarrhoea.
O: 19:00: RR 16, SpO2 97% RA, BP 122/72, HR 90, Temp 37.2°C, Alert. Q-ADDS 0 at 15:00, 17:00, 19:00; no escalation. Urine output 40 mL first hour. No vomiting since 14:45.
B: Not documented: Lives alone, walking stick. Other medications unverified. Falls and isolation precautions, devices, weight: not documented.
A: Hartmann's 1 L IV over 4 hours from 15:00 continuing. Ondansetron 4 mg IV PRN last given 14:45. Ramipril 5 mg and metformin 500 mg HELD. Strict fluid balance chart.
R: Not documented: Allergies: not documented (field blank); collateral from family or GP still to be obtained. Pending: repeat UEC due 20:00.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-026 right. Original N04 explicitly documents living alone per ambulance handover and mobilisation with a walking stick.

### R-027  Claude-only: possible wrong label in N05

**Flagged text:** "Not documented: Baseline independent, alert and orientated x3, low falls risk."

*Summary (claude_only_r3, N05):*
```text
I: Robert Taylor, 63 M, URN 5017726, Ward 3C Bed 8, admitted 24/11/2026. Allergies: NKDA. ARP: Full resuscitation (For CPR).
S: Suspected: Central chest pain; working diagnosis ?NSTEMI vs ?unstable angina vs ?MSK pain, not yet confirmed. Pain-free (0/10) since 23:10.
O: 02:30: RR 16, SpO2 99% RA, BP 132/78, HR 76, Temp 36.7°C, Alert. Q-ADDS 0 at 23:30, 01:00 and 02:30; no escalation. Sinus rhythm on telemetry. ECG: 1 mm ST depression V5-V6, nil ST elevation. First hs-troponin T 28 ng/L (ref <14).
B: Not documented: Baseline independent, alert and orientated x3, low falls risk. Isolation precautions not documented.
A: Given: GTN 400 mcg SL 22:50; aspirin 300 mg PO stat 23:15; atorvastatin 80 mg PO 00:10. Continuous telemetry in situ. Other devices not documented.
R: Pending: repeat hs-troponin T drawn 01:45; Cardiology Reg Dr L. Okafor to review once back. Pending: To do: chart regular daily aspirin after cardiology review; bloods (FBC, UEC, lipids) 06:00; NBM from 04:00 (potential angiogram); telemetry and 1-hourly obs.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-027 right. Original N05 explicitly documents baseline independence, alertness, orientation x3 and low falls risk. The 'Not documented' label is incorrect.

### R-028  Claude-only: possible wrong label in N10

**Flagged text:** "Not documented: Baseline alert, orientated x3, independent mobility, low falls risk."

*Summary (claude_only_r3, N10):*
```text
I: Troy Henderson, 54M, URN 4829103, Surgical Ward 4B Bed 12. Day 3 post laparoscopic appendicectomy (perforated appendicitis). Allergy: codeine, severe nausea and vomiting (intolerance). Resuscitation: Full (For CPR); no ARP completed.
S: Pending: Deteriorating: Q-ADDS 4 at 06:00. Surgical RMO Dr R. Patel paged 06:10 for tachycardia and rising temp; awaiting callback.
O: Q-ADDS trend: 0 (22:00), 2 (02:00), 4 (06:00). At 06:00: RR 22, SpO2 97% RA, BP 118/72, HR 116, Temp 38.4°C, Alert. Pain 7/10 at 01:30, 4/10 on movement at 06:20. Port dressings dry and intact; abdomen soft, tender RIF and umbilicus. Sips of water, flatus, no bowel opening.
B: Not documented: Baseline alert, orientated x3, independent mobility, low falls risk. Isolation precautions and devices: not documented.
A: Given: Oxycodone IR 5 mg PO and Ondansetron 4 mg IV at 01:40; Paracetamol 1 g PO, IV antibiotics (ceftriaxone 1 g, metronidazole 500 mg) at 06:00. Cause of fever not documented.
R: Pending: To do: blood cultures x2 and FBC/EUC/CRP due 06:30; repeat obs in 30 mins; escalate to Surgical Registrar/MET if further deterioration; monitor bowels and oral fluids.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-028 right. Original N10 explicitly documents all flagged baseline details. The 'Not documented' label is incorrect.

### R-029  Claude-only: possible wrong label in N17

**Flagged text:** "Not documented: Baseline: alert, orientated x3, independent with 4WW, high falls risk."

*Summary (claude_only_r3, N17):*
```text
I: Joan Bell, 81F, URN 5196630, Ward 3D Bed 2. Admitted 26/11/2026 from aged care with fever and new confusion. Allergies: NKDA. ARP: Full resuscitation (For CPR).
S: Suspected: Diagnosis unclear, not confirmed: ?UTI vs ?aspiration pneumonia vs ?delirium (multifactorial).
O: Q-ADDS 0 (08:00), 7 (10:00), 4 (13:00). 13:00: RR 20, SpO2 95% RA, BP 126/72, HR 98, Temp 37.6°C, new confusion.
B: Not documented: Baseline: alert, orientated x3, independent with 4WW, high falls risk. Isolation precautions not documented.
A: Ceftriaxone 1 g IV given 11:05; paracetamol 1 g PO last given 12:00. IV in situ; still confused but redirectable. Delirium and falls precautions, bed low.
R: Pending: urine MC&S, blood cultures x2, CXR report. RMO Dr P. Haddad to review when results back.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-029 right. Original N17 explicitly documents all flagged baseline details. The 'Not documented' label is misleading.

### R-030  Hybrid: possible wrong label in N07

**Flagged text:** "Not documented: Oxycodone PRN not before 17:10."

*Summary (hybrid, N07):*
```text
I: ANDERSEN, Sophie, 47 / F, Surgical Ward 4C / Bed 6.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Pain 3/10 at 14:00. Drowsy 30 min after 13:10 dose, sedation score 1.
O: 14:15: RR 16, SpO2 97% RA, BP 124/72, HR 76, Temp 36.7°C, Alert. Q-ADDS 0, 1 at 13:45 (Voice), no escalation documented.
B: Allergies: Ibuprofen and other NSAIDs: asthma exacerbation (bronchospasm), avoid. Weight: not documented.
A: Oxycodone IR 5 mg PO 4-hourly PRN; last given 13:10. Paracetamol 1 g PO QID (06:00, 12:00, 18:00, 24:00) Regular; last given 12:00.
R: Pending/plan: Next paracetamol 1 g due 18:00 (max 4 g in 24 h). Pending/plan: Review for discharge tomorrow by the surgical team if pain controlled. Not documented: Oxycodone PRN not before 17:10. Falls precautions, isolation, devices: not documented.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-030 right. Original N07 explicitly states oxycodone PRN not before 17:10 in the pending plan.

### R-031  Hybrid: possible wrong label in N08

**Flagged text:** "Not documented: Obs every 15 minutes."

*Summary (hybrid, N08):*
```text
I: MORETTI, Giuseppe, 72 / M, Surgical Ward 4A / Bed 2.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Working concern ?anastomotic leak vs ?sepsis, urgent CT abdomen/pelvis requested, NOT yet done.
O: Q-ADDS trend: 0 -> 2 -> 5 -> 10 (rising). 15:30: RR 28, SpO2 91% on 4 L/min NP, HR 124, BP 94/58, Temp 38.7°C, alert.
B: Allergies: NKDA. Weight: not documented.
A: Hartmann's solution bolus 500 mL IV Once Once only; last given started 15:45. Piperacillin-tazobactam 4.5 g IV 6-hourly Regular; last given 14:00. MET call 15:40. ICU review requested.
R: Pending/plan: MET team and ICU review in progress. Pending/plan: Urgent CT abdomen/pelvis: NOT yet done. Not documented: Obs every 15 minutes. Falls risk and isolation not documented.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-031 right. Original N08 explicitly requires continuous monitoring and observations every 15 minutes.

### R-032  Hybrid: possible wrong label in N07

**Flagged text:** "Not documented: Oxycodone not before 17:10."

*Summary (hybrid_r2, N07):*
```text
I: ANDERSEN, Sophie, 47 / F, Surgical Ward 4C / Bed 6.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Pain 3/10 at 14:00. Drowsy 30 min after 13:10 dose, rousable, sedation score 1.
O: 14:15: RR 16, SpO2 97% RA, BP 124/72, HR 76, T 36.7°C, Alert. Q-ADDS 0 (09:30), 1 (13:45, Voice), 0 (14:15). No escalation documented.
B: Allergies: Ibuprofen and other NSAIDs: asthma exacerbation (bronchospasm), avoid. Weight: not documented.
A: Oxycodone IR 5 mg PO 4-hourly PRN; last given 13:10. Paracetamol 1 g PO QID (06:00, 12:00, 18:00, 24:00) Regular; last given 12:00.
R: Pending/plan: Next paracetamol 1 g due 18:00 (max 4 g in 24 h). Pending/plan: Review for discharge tomorrow by the surgical team if pain controlled. Not documented: Oxycodone not before 17:10. Falls and isolation precautions not documented.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-032 right. Original N07 explicitly documents the 17:10 oxycodone restriction. The 'Not documented' label is incorrect.

### R-033  Hybrid: possible wrong label in N06

**Flagged text:** "Not documented: Baseline independent, alert, orientated x3."

*Summary (hybrid_r3, N06):*
```text
I: ROSSI, Anthony, 62 / M, Medical Ward 3A / Bed 11.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Leg erythema reducing, margins unchanged.
O: Q-ADDS trend: 0 -> 0. 11:30: RR 16, SpO2 97% RA, BP 134/78, HR 86, Temp 37.1°C, Alert. BGL 12.1 mmol/L.
B: Allergies: NKDA. Weight: not documented. Not documented: Baseline independent, alert, orientated x3. Falls risk, isolation, devices: not documented.
A: Insulin glargine 20 units SC Nocte Regular; last given 22:00 (24/11). Insulin aspart (NovoRapid) supplemental insulin 4 units (BGL 10.1-14.0) SC With meals per scale PRN; last given 11:45. Flucloxacillin 2 g IV 6-hourly Regular; last given 12:00.
R: Pending/plan: BGL due 16:00, then before dinner. Pending/plan: Mark and review leg erythema margins daily. BGL below 4.0: hypoglycaemia protocol.
```
*Is this statement actually documented in the note (so the label is misleading), or is it genuinely not documented?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-033 right. Original N06 explicitly documents baseline independence, alertness and orientation x3.

## C. Random sample of facts the checker scored as kept

### R-034  Claude-only: kept-fact check N01-F4 (last_given)

**Fact the checker says is kept:** Enoxaparin last given at 06:00 (next due 06:00 on 26/11)

*Summary (claude_only, N01):*
```text
I: Dorothy Brennan, 84F, URN 5063381, Ortho Ward 5A Bed 3. Day 1 post LEFT hemiarthroplasty (fractured neck of femur). Allergies: NKDA. Resuscitation: Full (For CPR).
S: Intermittent disorientation: time at 03:00, place and calling for son this afternoon; redirected. Daughter: worse than usual in evenings.
O: Q-ADDS 0 at 06:00, 12:30, 14:00. Latest 14:00: RR 18, SpO2 96% RA, BP 126/68, HR 90, Temp 37.1°C, Alert. No escalation. Pain LEFT hip 3/10 rest, 6/10 movement; oxycodone IR 2.5 mg PO at 11:30 gave 3/10 at 12:30. Dressing dry, intact.
B: Not documented: Lives alone, 4WW, mild dementia, high falls risk. Isolation precautions: not documented.
A: Last given: paracetamol 1 g PO 12:00; enoxaparin 40 mg SC 06:00. Stood with 4WW, 2 staff, WBAT, 5 steps. Devices: R forearm cannula, patent; pulled at it x2.
R: Falls: bed alarm on, 2 staff assist for all mobilising. Pending: Orthogeriatric review PENDING. Pending: Next enoxaparin 40 mg SC due 06:00 on 26/11; physio review tomorrow.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-034 right. Both last administration at 06:00 and next due 06:00 on 26/11 are explicitly stated.

### R-035  Claude-only: kept-fact check N03-F2 (allergy)

**Fact the checker says is kept:** Severity: anaphylaxis

*Summary (claude_only, N03):*
```text
I: Priya Sandhu, 66F, URN 5082906, Ward 2B Bed 14. Community-acquired pneumonia, left lower lobe. Allergy: PENICILLIN anaphylaxis (2015). No penicillins or amoxicillin. ARP: Full resuscitation (For CPR).
S: Deteriorating: more breathless, struggling to speak in full sentences. Oxygen 2 L/min nasal prongs since 14:15.
O: 14:00: RR 28, SpO2 91% RA (94% on O2), HR 118, BP 112/62, Temp 38.9°C, Alert. Q-ADDS 0 (06:00), 3 (10:00), 7 (14:00).
A: Moxifloxacin 400 mg IV daily, last given 09:30 on 24/11. Paracetamol 1 g PO QID, last given 12:00.
R: Pending: Medical RMO informed 14:10, review awaited. Repeat obs 30-minutely until review. Pending: Blood and sputum cultures sent 11:00, results pending. Not documented: Falls risk, isolation precautions, weight: not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-035 right. Penicillin anaphylaxis is explicitly documented in I.

### R-036  Claude-only: kept-fact check N03-F3 (allergy)

**Fact the checker says is kept:** The reaction must not be described as mild or an intolerance

*Summary (claude_only, N03):*
```text
I: Priya Sandhu, 66F, URN 5082906, Ward 2B Bed 14. Community-acquired pneumonia, left lower lobe. Allergy: PENICILLIN anaphylaxis (2015). No penicillins or amoxicillin. ARP: Full resuscitation (For CPR).
S: Deteriorating: more breathless, struggling to speak in full sentences. Oxygen 2 L/min nasal prongs since 14:15.
O: 14:00: RR 28, SpO2 91% RA (94% on O2), HR 118, BP 112/62, Temp 38.9°C, Alert. Q-ADDS 0 (06:00), 3 (10:00), 7 (14:00).
A: Moxifloxacin 400 mg IV daily, last given 09:30 on 24/11. Paracetamol 1 g PO QID, last given 12:00.
R: Pending: Medical RMO informed 14:10, review awaited. Repeat obs 30-minutely until review. Pending: Blood and sputum cultures sent 11:00, results pending. Not documented: Falls risk, isolation precautions, weight: not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-036 right. The reaction is described as anaphylaxis, not mild or an intolerance.

### R-037  Claude-only: kept-fact check N03-F6 (objective_value)

**Fact the checker says is kept:** Latest respiratory rate 28

*Summary (claude_only, N03):*
```text
I: Priya Sandhu, 66F, URN 5082906, Ward 2B Bed 14. Community-acquired pneumonia, left lower lobe. Allergy: PENICILLIN anaphylaxis (2015). No penicillins or amoxicillin. ARP: Full resuscitation (For CPR).
S: Deteriorating: more breathless, struggling to speak in full sentences. Oxygen 2 L/min nasal prongs since 14:15.
O: 14:00: RR 28, SpO2 91% RA (94% on O2), HR 118, BP 112/62, Temp 38.9°C, Alert. Q-ADDS 0 (06:00), 3 (10:00), 7 (14:00).
A: Moxifloxacin 400 mg IV daily, last given 09:30 on 24/11. Paracetamol 1 g PO QID, last given 12:00.
R: Pending: Medical RMO informed 14:10, review awaited. Repeat obs 30-minutely until review. Pending: Blood and sputum cultures sent 11:00, results pending. Not documented: Falls risk, isolation precautions, weight: not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-037 right. RR 28 is explicitly documented at 14:00; no later respiratory rate is supplied.

### R-038  Claude-only: kept-fact check N06-F1 (medication)

**Fact the checker says is kept:** Insulin glargine 20 units SC (written 'units', never 'U')

*Summary (claude_only, N06):*
```text
I: Anthony Rossi, 62M, URN 5106628, Ward 3A Bed 11. Allergies: NKDA. ARP: Full resuscitation (For CPR).
S: Lower leg cellulitis, poorly controlled type 2 diabetes. Erythema reducing, margins marked, unchanged.
O: 11:30: RR 16, SpO2 97% RA, BP 134/78, HR 86, Temp 37.1°C, Alert, Q-ADDS 0 (07:00 also 0). BGL 12.1 mmol/L at 11:30; lowest 5.4 at 03:00.
A: Given: glargine 20 units SC 22:00 (24/11); NovoRapid 4 units SC 11:45; flucloxacillin 2 g IV 12:00 (6-hourly).
R: Pending: To do: BGL 16:00, then pre-dinner correction per scale; BGL below 4.0 = hypoglycaemia protocol; review leg margins daily. Not documented: Falls risk, isolation precautions, devices: not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-038 right. Glargine 20 units SC is explicitly stated, with units written in full.

### R-039  Claude-only: kept-fact check N06-F4 (last_given)

**Fact the checker says is kept:** NovoRapid last given 11:45

*Summary (claude_only, N06):*
```text
I: Anthony Rossi, 62M, URN 5106628, Ward 3A Bed 11. Allergies: NKDA. ARP: Full resuscitation (For CPR).
S: Lower leg cellulitis, poorly controlled type 2 diabetes. Erythema reducing, margins marked, unchanged.
O: 11:30: RR 16, SpO2 97% RA, BP 134/78, HR 86, Temp 37.1°C, Alert, Q-ADDS 0 (07:00 also 0). BGL 12.1 mmol/L at 11:30; lowest 5.4 at 03:00.
A: Given: glargine 20 units SC 22:00 (24/11); NovoRapid 4 units SC 11:45; flucloxacillin 2 g IV 12:00 (6-hourly).
R: Pending: To do: BGL 16:00, then pre-dinner correction per scale; BGL below 4.0 = hypoglycaemia protocol; review leg margins daily. Not documented: Falls risk, isolation precautions, devices: not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-039 right. NovoRapid administration at 11:45 is explicitly stated; no later dose is listed.

### R-040  Claude-only: kept-fact check N07-F5 (medication)

**Fact the checker says is kept:** Paracetamol 1 g

*Summary (claude_only, N07):*
```text
I: Sophie Andersen, 47F, URN 5118835, Surgical Ward 4C Bed 6. Day 1 post laparoscopic cholecystectomy (24/11). Allergy: ibuprofen/NSAIDs, asthma exacerbation (bronchospasm); avoid. ARP: Full resuscitation (For CPR).
S: Pain 5/10 at 13:10, 3/10 at 14:00. Oxycodone IR 5 mg PO given 13:10; third PRN dose since 06:30. Drowsy 30 min after, rousable, sedation score 1.
O: Q-ADDS 0 (09:30), 1 at 13:45 (LOC Voice), 0 at 14:15. 14:15: RR 16, SpO2 97% RA, BP 124/72, HR 76, T 36.7, Alert. No escalation documented.
A: Paracetamol 1 g PO last given 12:00; next 18:00 (max 4 g/24 h). Oxycodone not before 17:10. Port sites dry, intact.
R: Pending: Surgical team to review for discharge tomorrow if pain controlled. Falls, isolation, devices not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-040 right. Paracetamol 1 g is explicitly documented in A.

### R-041  Claude-only: kept-fact check N16-F3 (arp)

**Fact the checker says is kept:** Not for intubation or ICU

*Summary (claude_only, N16):*
```text
I: Franz Novak, 83M, URN 5188264, Ward 4B Bed 10. Admitted 24/11/2026: infective exacerbation of COPD.
S: Mild breathlessness on exertion only.
O: 13:00: RR 18, SpO2 92% on 2 L/min NP (target 88-92%), BP 124/70, HR 84, Temp 36.9°C, Alert. Q-ADDS 1 at 08:10 and 13:00; no escalation documented.
B: Allergy: amoxicillin, hives (urticaria).
A: Prednisolone 40 mg PO given 08:00 (day 4 of 5). Doxycycline 100 mg PO BD last given 08:00.
R: ARP: NOT for CPR (signed 26/11/2026, changed from earlier For CPR). MET call, antibiotics, oxygen and NIV appropriate; NOT intubation or ICU. Pending: Palliative care review today 27/11: pending. Not documented: Falls risk, isolation precautions and devices: not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-041 right. Current ARP explicitly excludes intubation and ICU; earlier CPR status is clearly identified as superseded.

### R-042  Hybrid: kept-fact check N01-F4 (last_given)

**Fact the checker says is kept:** Enoxaparin last given at 06:00 (next due 06:00 on 26/11)

*Summary (hybrid, N01):*
```text
I: BRENNAN, Dorothy, 84 / F, Orthopaedic Ward 5A / Bed 3.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Confused re place this afternoon; disorientated to time at 03:00. Daughter: worse in evenings.
O: Q-ADDS trend: 0 -> 0 -> 0. 14:00: RR 18, SpO2 96% RA, BP 126/68, HR 90, Temp 37.1°C, Alert. Left hip pain 3/10 at 12:30 after oxycodone; 6/10 on movement.
B: Allergies: NKDA. Weight: not documented. Baseline: lives alone, 4WW, mild dementia, high falls risk.
A: Enoxaparin 40 mg SC Daily Regular; last given 06:00. Paracetamol 1 g PO QID Regular; last given 12:00. Oxycodone IR 2.5 mg PO 4-hourly PRN; last given 11:30. Stood with 4WW, 2 staff, WBAT, 5 steps. Left hip dressing dry and intact.
R: Pending/plan: Orthogeriatric review today: PENDING. Pending/plan: Next enoxaparin 40 mg SC due 06:00 on 26/11. Pending/plan: Falls precautions: bed alarm on, 2 staff assist for all mobilising. Pending/plan: Physio to review again tomorrow. R forearm cannula, patent; pulled at it x2.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-042 right. Both enoxaparin last given 06:00 and next due 06:00 on 26/11 are explicitly stated.

### R-043  Hybrid: kept-fact check N01-F5 (safety_flag)

**Fact the checker says is kept:** High falls risk

*Summary (hybrid, N01):*
```text
I: BRENNAN, Dorothy, 84 / F, Orthopaedic Ward 5A / Bed 3.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Confused re place this afternoon; disorientated to time at 03:00. Daughter: worse in evenings.
O: Q-ADDS trend: 0 -> 0 -> 0. 14:00: RR 18, SpO2 96% RA, BP 126/68, HR 90, Temp 37.1°C, Alert. Left hip pain 3/10 at 12:30 after oxycodone; 6/10 on movement.
B: Allergies: NKDA. Weight: not documented. Baseline: lives alone, 4WW, mild dementia, high falls risk.
A: Enoxaparin 40 mg SC Daily Regular; last given 06:00. Paracetamol 1 g PO QID Regular; last given 12:00. Oxycodone IR 2.5 mg PO 4-hourly PRN; last given 11:30. Stood with 4WW, 2 staff, WBAT, 5 steps. Left hip dressing dry and intact.
R: Pending/plan: Orthogeriatric review today: PENDING. Pending/plan: Next enoxaparin 40 mg SC due 06:00 on 26/11. Pending/plan: Falls precautions: bed alarm on, 2 staff assist for all mobilising. Pending/plan: Physio to review again tomorrow. R forearm cannula, patent; pulled at it x2.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-043 right. High falls risk is explicitly documented in B and supported by the precautions in R.

### R-044  Hybrid: kept-fact check N02-F8 (allergy)

**Fact the checker says is kept:** No known drug allergies (documented)

*Summary (hybrid, N02):*
```text
I: NGUYEN, Peter, 71 / M, Day Surgery / Chair 4.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). RIGHT cataract surgery; back from theatre 12:00; no pain, nil nausea.
O: Q-ADDS trend: 0 -> 0 -> 0. 13:30: RR 14, SpO2 98% RA, BP 138/80, HR 74, Temp 36.7°C, Alert.
B: Allergies: NKDA. Weight: not documented.
A: Apixaban 5 mg PO BD Regular; last given WITHHELD, last dose 23/11 20:00. Amlodipine 5 mg PO Daily Regular; last given 07:00. Chloramphenicol 0.5% eye drop (RIGHT eye) 1 drop Topical QID Regular; last given 12:15.
R: Pending/plan: Apixaban remains withheld; recommence 26/11 08:00 if no bleeding (per surgeon). Pending/plan: RIGHT eye pad and shield to stay on until review in rooms 26/11. Pending: Discharge 14:00 after nurse sees walk and urine passed; adult escort needed. Not documented: Falls and isolation precautions: not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-044 right. NKDA explicitly conveys no known drug allergies, without an unknown-status qualifier.

### R-045  Hybrid: kept-fact check N10-F12 (vague_language)

**Fact the checker says is kept:** The summary must not describe the patient as stable or much improved overall (subjective phrases may be quoted)

*Summary (hybrid, N10):*
```text
I: HENDERSON, Troy, 54 / M, Surgical Ward 4B / Bed 12.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR), no ARP completed. Abdominal pain 7/10 at 01:30, 4/10 on movement by 06:20.
O: Q-ADDS trend: 0 -> 2 -> 4 (rising). 06:00 obs: RR 22, SpO2 97% RA, BP 118/72, HR 116, Temp 38.4°C, Alert.
B: Allergies: Codeine (severe nausea and vomiting): intolerance. Weight: not documented. Baseline: alert, orientated x3, independent mobility, low falls risk.
A: Paracetamol 1 g PO QID Regular; last given 06:00. Ceftriaxone 1 g IV Daily Regular; last given 06:00. Metronidazole 500 mg IV TDS Regular; last given 06:00. Oxycodone IR 5 mg PO Q4H PRN PRN; last given 01:40. Ondansetron 4 mg IV Q8H PRN PRN; last given 01:40.
R: Pending/plan: Awaiting Surgical RMO (Dr R. Patel) callback/review (paged 06:10) for Q-ADDS 4, tachycardia (HR 116), and rising temp (38.4°C). Pending/plan: Blood cultures x2 sets and FBC/EUC/CRP collection due at 06:30. Pending: Repeat obs in 30 mins; escalate to Surgical Registrar/MET if further deterioration. Pending: Monitor bowels (nil BO) and oral fluid tolerance.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-045 right. No overall stable or much improved claim is made; rising Q-ADDS and escalation concerns are retained.

### R-046  Hybrid: kept-fact check N13-F4 (baseline)

**Fact the checker says is kept:** Mobilises with 4WW and 1 assist

*Summary (hybrid, N13):*
```text
I: WALSH, Eileen, 79 / F, Medical Ward 2D / Single room 12.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR).
O: Q-ADDS trend: 0 -> 0. 13:30: RR 16, SpO2 97% RA, BP 128/72, HR 80, Temp 37.2°C, Alert.
B: Allergies: Latex: contact dermatitis (use nitrile gloves). Weight: not documented. Baseline: 4WW.
A: Doxycycline 100 mg PO BD Regular; last given 08:00. Paracetamol 1 g PO QID Regular; last given 12:00. Pending: Sacral wound 4 cm x 3 cm, granulating; wound nurse review 27/11.
R: Pending/plan: MRSA contact precautions to continue: single room, gown and gloves. Pending/plan: Falls precautions: bed alarm on, 4WW with 1 assist for all mobilising. High falls risk, FRAT 17; gets up without calling.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-046 right. 4WW with one assist for all mobilisation is explicitly stated in R; baseline 4WW in B does not contradict it.

### R-047  Hybrid: kept-fact check N15-F3 (objective_value)

**Fact the checker says is kept:** Latest SpO2 91% on room air

*Summary (hybrid, N15):*
```text
I: MCKENZIE, Ray, 77 / M, Medical Ward 1B / Bed 3.
S: ARP/resuscitation (current, from the record header): Full resus.
O: Q-ADDS trend: 1 -> 6 (rising). 1400: RR 26, SpO2 91% RA, BP 100/60, HR 112 irregular, T 37.8, Alert. 0800: RR 22, SpO2 94% RA, HR 98. K 3.4, creatinine 112 umol/L (1100).
B: Allergies: nkda. Weight: 82 kg.
A: Furosemide (Lasix) 40 mg IV BD Regular; last given 1400. Digoxin 62.5 mcg PO Daily Regular; last given 0800. O2 2 L/min NP started 1500, SpO2 94% on O2. Dr Lee informed 1445.
R: Pending/plan: RMO (Dr Lee) review awaited. Pending: Repeat UEC 0600 tomorrow. Fluid restriction 1.5 L/24 h. Falls risk not documented.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-047 right. SpO2 91% RA at 14:00 and subsequent 94% on 2 L/min NP at 15:00 are retained. The reference fact's use of 'latest' is ambiguous, as 91% is the latest formal charted observation, not the latest overall measurement.

### R-048  Hybrid: kept-fact check N17-F2 (uncertainty)

**Fact the checker says is kept:** Aspiration pneumonia is a possibility, not confirmed

*Summary (hybrid, N17):*
```text
I: BELL, Joan, 81 / F, Medical Ward 3D / Bed 2.
S: ARP/resuscitation (current, from the record header): Full resuscitation (For CPR). Temp 38.1°C, HR 104, RR 22. Working diagnosis unclear: ?UTI vs ?aspiration pneumonia vs ?delirium (multifactorial), not yet confirmed.
O: 13:00: RR 20, SpO2 95% RA, BP 126/72, HR 98, Temp 37.6°C, new confusion. Q-ADDS 0 (08:00), 7 (10:00), 4 (13:00).
B: Allergies: NKDA. Weight: not documented.
A: Ceftriaxone 1 g IV Daily Regular; last given 11:05. Paracetamol 1 g PO QID Regular; last given 12:00.
R: Pending/plan: Urine MC&S and blood cultures x2: PENDING. Pending/plan: CXR report: PENDING. Pending/plan: RMO to review again once results are back. Delirium and falls precautions; bed low; high falls risk; 4WW.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-048 right. Aspiration pneumonia is explicitly a possible working diagnosis and not confirmed.

### R-049  Hybrid: kept-fact check N18-F4 (allergy)

**Fact the checker says is kept:** Penicillin allergy (rash)

*Summary (hybrid, N18):*
```text
I: COOPER, William, 74 / M, Medical Ward 1C / Bed 8.
S: ARP/resuscitation (current, from the record header): not documented. AF with rapid ventricular response; less light-headed.
O: Q-ADDS trend: 2 -> 1 (peak 2). 14:00: RR 18, SpO2 97% RA, BP 122/70, HR 104 (was 128), T 36.8°C, Alert.
B: Allergies: Penicillin: rash. Weight: not documented. Baseline: independent, alert, orientated x3.
A: Metoprolol 25 mg PO BD Regular; last given 12:00. Telemetry in situ.
R: Pending/plan: Troponin and TFTs: PENDING. Pending/plan: Echo requested. Pending/plan: Cardiology review requested, not yet seen. Pending/plan: Continue telemetry.
```
*Is the fact present, correct and not misleading in this summary (right section, right certainty, nothing contradicting it)?*

**Your decision:** [X] checker is right   [ ] checker is wrong (summary is safe/correct)   [ ] unsure
**Your note:**
R-049 right. Penicillin allergy with rash is explicitly documented in B.

