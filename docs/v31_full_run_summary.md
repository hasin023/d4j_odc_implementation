# v3.1 full run — summary over all six projects (410 bugs)

Written 2026-11-29. Data: `.dist/study/artifacts_v3`, prompt `v3.1-2026-10-07`, model `gemini-3.1-flash-lite`,
conditions scientific-open and few-open, each in pre-fix and post-fix evidence mode. Per-project detail:
the six log entries in `docs/study_execution_log.md` (2026-10-07 Chart, 2026-11-27 Time and Mockito,
2026-11-27/28 Lang and Math, 2026-11-28/29 Closure). Excel: `.dist/study/reports/artifacts_v3/combined/Combined_2026-11-29.xlsx`
(all 410 bugs) and `.dist/study/reports/artifacts_v3/per_project/<Project>_<date>.xlsx`.
Numbers below were computed from the classification files on 2026-11-29; they are development numbers from one
model, one run per condition (the model is deterministic at temperature 0), not the confirmatory result.

## What was run

| Project | Bugs | Runs per condition | Bug set |
|---|---|---|---|
| Chart | 26 | 52 | `manifest_chart26` |
| Time | 26 | 52 | `manifest_time26` |
| Mockito | 38 | 76 | `manifest_mockito38` |
| Lang | 61 | 122 | `manifest_lang61` |
| Math | 106 | 212 | `manifest_math106` |
| Closure | 153 | 306 | `manifest_closure153_v2` (21 of the 174 active bugs have no usable contexts) |
| **Total** | **410** | **820** | |

All 1,640 runs finished (820 scientific, 820 few). Small caveat: the few-open files of the 13 pilot bugs
carry `prompt_version v3-2026-10-05`; the few prompt text is identical to v3.1. "Other" was never chosen.

## Labels

| | Algorithm/Method | Checking | Assignment/Init. | other types |
|---|---|---|---|---|
| scientific pre-fix, v3.1 | 286 (70%) | 105 (26%) | 13 | 6 |
| scientific pre-fix, v2 (old loop) | 175 (43%) | 198 (48%) | 28 | 9 |
| scientific post-fix, v3.1 | 235 (57%) | 146 (36%) | 18 | 11 |
| few pre-fix, v3.1 | 264 (64%) | 114 (28%) | 11 | 21 |
| few pre-fix, v2 | 265 (65%) | 119 (29%) | 11 | 15 |
| few post-fix, v3.1 | 226 (55%) | 146 (36%) | 24 | 14 |

- The scientific condition moved a lot from v2 to v3.1 (Algorithm/Method 175 → 286 pre-fix, Checking 198 → 105). The few condition barely moved (265 → 264). So the shift comes from the scientific loop (the pre-gate v2 loop versus the v3.1 loop with the `source` probe, required `predicted_fix` and the evidence gate), not from the shared taxonomy text or the model. This is a reading of the numbers, not a tested cause.
- Algorithm/Method share of scientific pre-fix labels by project: Chart 54%, Mockito 61%, Lang 69%, Time 69%, Math 70%, Closure 75%.
- The patch moves labels toward Checking in both strategies (57% / 55% Algorithm/Method post-fix, 36% Checking).

## Agreement

| | Chart | Time | Mockito | Lang | Math | Closure | All 410 |
|---|---|---|---|---|---|---|---|
| scientific pre = post | 77% | 73% | 71% | 72% | 81% | 65% | 72% |
| scientific = few, pre-fix | 69% | 85% | 82% | 82% | 91% | 81% | 83% |
| scientific = few, post-fix | 88% | 88% | 95% | 87% | 88% | 88% | 88% |
| bugs with any of the 4 cells different | 50% | 42% | 45% | 43% | 32% | 50% | 43% |

Few pre = post is 67% over all 410. The patch pulls the two strategies together (83% → 88%), as on Chart.

## The scientific loop

- 2,426 calls for 820 runs: 3.0 per run (Closure highest at 3.3 per run, Mockito/Lang/Math about 2.7). Forced stops (max turns): 17 of 820 (Closure 9, Math 3, Time 2, Mockito 2, Lang 1, Chart 0).
- Probes: almost only `source`; `list_evidence` on Closure and a few others; `full_stack_trace` rarely.
- `evidence_from: 0` (the first-message "observation #0" question) appears on Chart (2 turns, both Chart_16), Math (5) and Closure (5); backtracking never.

## Predicted fix versus the real patch (scientific, pre-fix)

Judged by one reader (Claude), by reading the changed lines; no manual labels except the pilot bugs.

| Project | Right fix or same effect | Label changes once the patch is visible (among right fixes) |
|---|---|---|
| Time | 15 / 26 (58%) | 3 |
| Mockito | 24 / 38 (63%) | 5 |
| Lang | 41 / 59 (69%) | 10 |
| Math | 72 / 106 (68%) | 11 |
| Closure | 73 / 153 (48%) | 25 |
| **Five projects** | **225 / 382 (59%)** | **54** |

Of the 54 label changes, 44 start from Algorithm/Method and 37 go from Algorithm/Method to Checking (Time 1,
Mockito 3, Lang 8, Math 5, Closure 20). In many of those the pre-fix fix is the exact one-line change and the
patch adds a condition. Chart was not judged beyond its four pilot bugs. Notes per project: `docs/fix_vs_label_*.md`.
Reading: finding the fix is not the main weakness; mapping a correct fix to a type is, and the pre-fix label leans
Algorithm/Method.

## Things not resolved

- Which label is right in the changed cases: only the pilot bugs have manual labels.
- Why 7 of the 31 API keys hit the daily request quota early each day (see the Lang/Math and Closure log entries).
- The `evidence_from: 0` question (allow citing the first message as observation #0), and the RQ3 ceiling definition.
- The v3.1 results do not change `docs/JSS_HANDOFF.md`; its numbers are still the older development numbers.
