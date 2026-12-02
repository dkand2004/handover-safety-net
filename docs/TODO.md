
## Learning guide (requested by the owner)
- [ ] Write `docs/how_it_works.md`: a plain-language teaching guide to Project 2 (ISOBAR, the 13 failure modes, the three arms, the safety-critical checks, likely questions with answers, glossary). Design version written; **complete each [TO COMPLETE] section as it is built** (prompts, hybrid split, scoring code, results).

## Demo video (stretch, only if time allows)
- [ ] One short video (about 3 minutes) for ONE scenario: a single synthetic ward note passed through the three arms (rule-based, Claude only, hybrid), then the critical-element check showing which items each kept or lost. Highlight one failure, for example "not documented" turned into "no known allergies".
- Synthetic notes only; no real hospital names; do not show `.env` or the API key.

## Project 2 build plan
- [x] `docs/scenario_plan.md` approved: 18 notes (second notes N16 to N18 added); owner writes N10 and N11
- [x] Answer-key format v2 approved in principle and tested (`docs/answer_key_format.md`, `src/check_facts.py`, 12 tests)
- [x] Decided: structured outputs with a `certainty` field per item; targeted human review (all 'altered', critical disagreements between approaches, ~10 random 'kept'); run each note once and repeat 3x on 4 notes
- [x] Owner wrote N10 and N11 (`data/synthetic_notes/`); keys converted and tested (`data/answer_keys/`, `tests/test_owner_notes.py`)
- [x] Owner's N10/N11 review decisions applied (N11 stamp 12:30, ARP wording, ARP in S, codeine intolerance, dated 22:00 row, derived check for vague phrases)
- [x] Pilot: N05, N10 and N11 with answer keys (N05 clinically reviewed by the owner and updated)
- [x] All 18 notes and keys drafted and clinically reviewed by the owner (N16-N18 approved 27/11/2026, no changes)
- [x] Rule-based baseline (src/baseline.py), shared 40% word budget (src/budget.py) and scorer (src/score_arm.py): results/baseline_summary.md (unbudgeted comparison: results/baseline_unbudgeted_summary.md)
- [x] Hybrid lock and patch rules (src/hybrid_lock.py), locked-only sanity check in docs/hybrid_arm_design.md
- [ ] Claude arm runner (pilot on 3 notes first), hybrid writer step, real runs, human review, results

## Decisions made (28/11/2026)
- Stale-ARP matcher left as is (1A); count human-overturned "altered" flags in the results.
- Build the rule-based baseline first (2A). Hybrid design 5A: rules lock safety items verbatim, Claude writes around them, final rule pass re-adds anything missing. Rules must never read the answer keys.
- Model for the Claude arm (tentative): Sonnet 5.5 (`claude-sonnet-5-5`), kept fixed across arms. Key handling still to decide.
- Word budget decided 28/11/2026: each summary may use at most 40% of the note's words (rounded down to a multiple of 5); applies to every arm; over-budget summaries are flagged in the results.
- Claude-arm runner written 30/11/2026 (`src/run_claude_arm.py`): dry run by default, real run needs --run with --max-calls and --max-cost hard stops; tested with a fake client only. Network check: api.anthropic.com is reachable from the session (401 without a key, as expected). NEXT: owner creates the key; pilot on N05, N16, N18; read outputs; then the full run.
- Pilot done 30/11/2026 (N05, N16, N18; 3 calls, $0.0348, real usage about 2,000 tokens in and 600-900 out per call). Claude-only kept 14/14 critical on these three (baseline 11/14, locked-only 10/14). Human-read findings the checker cannot see: N18 allergy item labelled "Not documented:" although the allergy IS documented (mislabel); "Pending: Pending:" doubled label (renderer fixed); extra "not documented" lines for items the note never mentions (rule 8 effect). Only 3 notes, chosen for their traps: do not generalise.
- All runs done 2/12/2026 (Sonnet 5.5; Claude-only x3, Hybrid x3, minimal-prompt ablation x1; total spend about $1.4 of the $5 credit). Scored: `results/comparison.md` (built by `src/compare_arms.py`). Headline: critical facts kept (of 95): locked-only 75, baseline 86, minimal prompt 89, Claude-only 93.0 (92-94), Hybrid 93.3 (93-94). Claude-only and Hybrid are tied within run-to-run noise.
- Open: (1) four "latest Q-ADDS" facts are checker wording misses that hit arms unevenly (hybrid's locked trend "1 -> 6" never matches); report strict and lenient numbers. (2) Hybrid lock has no admission-reason line, so hybrid lost "LEFT hip" in 2 of 3 runs (N01-F1). (3) Owner's clinical review (results/human_review_claude_only.csv). (4) Write-up: README and how_it_works.md.
