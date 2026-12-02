# Ethics and privacy notes

## The data
- **Everything is fictional.** All 18 ward notes, patients, staff, URNs and hospitals are invented. Hospital names were made up for this project; any resemblance to a real place is coincidental.
- **How the notes were made.** Two were written by the author from nursing practice; sixteen were drafted with Claude's help and reviewed by the author for clinical realism. Each note's first line records this, and it was part of the text sent to the model, so it is left unchanged for reproducibility. No real record, screenshot or free text from a real system was used at any stage.
- **Reference material.** The Q-ADDS scoring values in `qadds_reference.md` were read from the Queensland Ambulance Service's published adult deterioration chart (March 2026, licence CC BY-NC-ND) and are used only to make the synthetic observations internally consistent. The chart itself is not copied into this repository.

## Use of an external AI service
- Only the synthetic notes (and the instructions around them) were sent to Anthropic's API. No real patient information could have been sent, because none exists in the project.
- The API key lived only in a git-ignored `.env` file, is not in the repository history, and was deleted when the experiment ended. Raw API responses are not committed; the summaries written by each approach are.
- A real deployment would need a privacy assessment, approval to send clinical text to any external service, and a clear data-retention position. None of that has been done, because it is out of scope here.

## Clinical safety
- **Not a clinical tool.** This prototype measures how well summaries keep safety-critical facts. It must never be used for real patient care. Software that summarises clinical information may be subject to medical-device regulation; that was not assessed for this project.
- **AI summaries can omit, alter or invent details.** The aim here is to measure that, not to hide it. The results show real failures, including documented facts mislabelled as "not documented".
- **Human oversight.** A nurse reviewed 49 flagged and sampled results against the original notes. Any real use would keep a clinician responsible for the handover.

## Fairness and limits
18 notes written in one local style cannot represent the range of real notes, patients or clinicians. The critical-facts list is a reasoned hypothesis (the OSSIE Guide itself says the evidence on which handover content matters most is limited), not a validated standard. See the README "Limits".
