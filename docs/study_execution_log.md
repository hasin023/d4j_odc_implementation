# Study Execution Log

Running record of how classifications were actually executed — commands, environment,
results, and gotchas. Append a section per run so agents and teammates can reproduce
or resume without re-deriving anything. Newest at the bottom.

> For current condition semantics (taxonomy × strategy) see the 2026-07-07 amendment near the bottom of this file, or docs/condition_model.md directly.

> ⚠️ **STALE COMMAND NAMES (2026-07-08):** `study-classify` and `study-analyze`, used throughout the historical runs below, are retired (tombstoned — they now print a redirect and exit). Every condition now goes through `study-run` (prefix+postfix, any `--taxonomy`/`--strategy`); the old auto-computed RQ2 coverage metrics are now the explicit `study-escape` command, and the RQ4 ladder now has its own `study-ladder` command. See `docs/condition_model.md` §6. This log's historical command blocks are left as-written for reproducibility of what was actually run — do not "fix" them in place.

## Environment (all runs unless noted)

- Provider/model: `gemini` / `gemini-3.1-flash-lite-preview` (from `.env`; free tier ~1,500 RPD)
- Evidence: pre-collected contexts in `.dist/study/artifacts_full/{prefix,postfix}/<Project>_<bug>_<mode>/context.json`
  (854 prefix + 854 postfix; validated 1707/1708 — see Known Data Issues)
- All study commands take `--artifacts-root .dist/study/artifacts_full` so one context store
  serves every manifest; contexts are reused (never re-collected) — verify via
  `reused_context` counts in the run summaries.

## Known Data Issues

- `Chart_1_postfix/context.json` has an empty `fix_diff` → a postfix run on Chart 1 silently
  behaves like prefix (no error raised). Repair before any study that includes it:
  `collect --project Chart --bug 1 --include-fix-diff` targeting that folder — or exclude
  Chart 1 from postfix-dependent analyses.

---

## 2026-07-06 — Pilot run (manifest_pilot.json, 6 bugs, ~30 LLM calls)

Hand-picked deviation probes: Lang 60 (anchor, clean Checking), Time 25/27
(Checking↔Algorithm boundary), JxPath 20 (Relationship/Interface boundary), Compress 44
(Checking↔Assignment), Closure 143 (design-heavy, Function/Class/Object bias probe).

Commands (in order):

```bash
python -m d4j_odc_pipeline study-run      --manifest manifest_pilot.json --artifacts-root .dist/study/artifacts_full --taxonomy closed --skip-coverage
python -m d4j_odc_pipeline study-classify --manifest manifest_pilot.json --artifacts-root .dist/study/artifacts_full                       # open-scientific (default)
python -m d4j_odc_pipeline study-classify --manifest manifest_pilot.json --artifacts-root .dist/study/artifacts_full --taxonomy closed --reasoning zero
python -m d4j_odc_pipeline study-classify --manifest manifest_pilot.json --artifacts-root .dist/study/artifacts_full --taxonomy free   --reasoning zero
python -m d4j_odc_pipeline study-analyze  --prefix-dir .dist/study/artifacts_full/prefix --postfix-dir .dist/study/artifacts_full/postfix --manifest manifest_pilot.json
```

Outputs: tagged files in the bug folders; `.dist/study/taxonomy_coverage_6.json`;
`.dist/study/analysis_6.{json,md}`; `.dist/study/classify_summary.<tag>.json`;
`.dist/study/summary.json`. All arms reported `reused_context = 6/6`; total wall time
≈ 3 minutes.

### Result matrix (prefix side unless noted)

| bug | closed-scientific | open-scientific | closed-zero | free-zero (own words) | postfix closed-sci |
|---|---|---|---|---|---|
| Lang_60 | Checking | **Algorithm/Method** | Checking | "Incorrect Boundary Check" | Algorithm/Method |
| Time_27 | Algorithm/Method | Algorithm/Method | Algorithm/Method | "Incorrect Parsing Logic" | **Checking** |
| Time_25 | Algorithm/Method | Algorithm/Method | Algorithm/Method | "Incorrect DST transition…" | Algorithm/Method |
| JxPath_20 | Algorithm/Method | Algorithm/Method | Algorithm/Method | "Incorrect relational…" | Algorithm/Method |
| Compress_44 | Checking | Checking | Checking | "Missing Input Validation" | Checking |
| Closure_143 | Algorithm/Method | Algorithm/Method | Algorithm/Method | "input validation logic…" | **Checking** |

### Findings (n=6 — signals, not results)

1. **Shift ranking: evidence mode ≫ run variance > taxonomy > reasoning.**
   Pre→post fix changed 3/6 types (RQ5 signal); taxonomy open-vs-closed shifted 1/6;
   reasoning zero-vs-scientific shifted 0/6.
2. **Coverage 1.0, escape 0/6** — no bug took the "Other" hatch, not even JxPath 20.
   Shift-κ (8-cat) = 0.57 driven entirely by Lang_60.
3. **Lang_60's "taxonomy shift" is probably sampling variance**: two earlier standalone
   open-scientific runs of the same context said Checking; the pilot's open run said
   Algorithm/Method. Same condition, different answers across runs → the RQ2 shift
   metric will absorb temperature noise unless self-consistency voting (Phase 3, k=3)
   lands first. Treat single-run shift-κ as an upper bound on true schema instability.
4. **closed-zero matched closed-scientific 6/6** — zero-shot equaled the full protocol on
   these bugs. If this holds at scale it is an RQ4 headline either way; do not assume the
   protocol wins.
5. **free-zero produced ad-hoc vocabulary** (four distinct label styles in 6 bugs) —
   the RQ4 vocabulary-reduction phenomenon is clearly present.
6. Distribution skews Algorithm/Method + Checking, consistent with known Defects4J
   composition.

### Implications for next steps

- Run Phase 3 self-consistency BEFORE the full RQ2 passes, or shift-κ is confounded.
- Add the daily budget guard before any full-corpus run.
- Keep Lang_60 as the variance canary in future pilots.

---

## 2026-07-06 — Agentic engine smoke test (1 bug, 3 LLM calls)

First live run of `--reasoning agentic` (closed taxonomy) on Time_27 prefix:

```bash
python -m d4j_odc_pipeline classify --context .dist/study/artifacts_full/prefix/Time_27_prefix/context.json --taxonomy closed --reasoning agentic
```

- 3 turns: probed `snippet(PeriodFormatterBuilder)` — the actual buggy class —
  (duplicate request deduped with an "already served" nudge), then concluded.
- Concluded **Checking**, where single-shot closed-scientific said Algorithm/Method
  and the postfix oracle run said Checking — i.e. the agentic prefix answer agreed
  with the oracle where the single-shot did not (n=1 anecdote; the RQ4 agentic arm
  measures this properly).
- Transcript (hypothesis/prediction/probe/observation per turn) persisted in the
  artifact's `turns` field; `llm_calls_used: 3` recorded and counted by the budget guard.

---

## 2026-07-06 — Agentic arm over the pilot manifest (6 bugs, 19 LLM calls)

```bash
python -m d4j_odc_pipeline study-classify --manifest manifest_pilot.json --artifacts-root .dist/study/artifacts_full --taxonomy closed --reasoning agentic
```

Batch path verified live: context reuse 6/6, per-turn budget accounting correct
(summary `llm_calls_made: 19` = 5×3 + 1×4 turns), no forced conclusions, no failures.

| bug | agentic | turns | single-shot (closed-sci) | postfix reference |
|---|---|---|---|---|
| Lang_60 | Checking | 3 | Checking | Algorithm/Method |
| Time_27 | **Checking** | 3 | Algorithm/Method | Checking |
| Time_25 | Algorithm/Method | 3 | Algorithm/Method | Algorithm/Method |
| JxPath_20 | Algorithm/Method | 4 | Algorithm/Method | Algorithm/Method |
| Compress_44 | Checking | 3 | Checking | Checking |
| Closure_143 | **Checking** | 3 | Algorithm/Method | Checking |

### Findings (n=6 — signals, not results)

1. **Agreement with the postfix reference: agentic 5/6 vs single-shot 3/6.**
   On both bugs where the engines disagreed (Time_27, Closure_143), the agentic
   answer matched the oracle-informed reference and the single-shot did not.
   If this holds at scale it is the RQ4 headline for the agentic rung.
2. **Probe behavior is on-target**: every bug's first probe was `snippet(<the
   suspicious class>)` — the loop reads the code it hypothesizes about. Typical
   pattern: probe → (dedup nudge on a repeat request) → conclude in 3 turns.
3. Average ~3.2 calls/bug → full-corpus agentic pass ≈ 2,700 calls (~2 budget-days).
4. Lang_60 stayed Checking here (variance canary: its earlier open-pass flip
   remains the only observed run-to-run instability).

---

## 2026-07-07 — PROTOCOL AMENDMENT: the condition model (taxonomy × strategy)

The condition variables were redesigned; **`docs/condition_model.md` is now the
single authoritative spec.** Summary:

- `--strategy zero|few|scientific` replaces `--reasoning zero|scientific|agentic`.
- `zero` = zero-shot, taxonomy-free by definition (invalid with closed/open).
- `few` = the strong static prompt (taxonomy + tree + worked examples) — the
  full content of the old narrated "scientific" single-shot, accurately renamed.
- `scientific` now means the enforced loop (old "agentic"). The narrated
  single-shot condition is retired: the pilot showed narration changed 0/6
  labels while enforcement changed 2/6, both toward the oracle.
- Valid conditions: free-zero, closed-few, open-few, closed-scientific,
  open-scientific. **Default everywhere (incl. postfix): open-scientific** —
  per the supervisor's position that bugs must never be force-fitted into a
  fixed schema; escapes are data, and a significant escape mass is future
  taxonomy-adaptation scope.

⚠️ **All artifacts and log entries ABOVE this entry use the old tokens**: their
`reasoning` field and `*-scientific` filenames mean the narrated single-shot;
`*-agentic` files mean the loop. They are exploratory pilot data — do not mix
with new runs. To clean stale pilot classifications from the context store:

```bash
find .dist/study/artifacts_full -name "classification.*.json" -delete
find .dist/study/artifacts_full -name "report.*.md" -delete   # context.json untouched
```

---

## 2026-07-08 — Batch/study CLI redesign: `study-classify` retired, `study-escape`/`study-ladder` added

`study-classify` (the prefix-only cost-saving shortcut) was killed — tombstoned,
redirects to `study-run`. `study-analyze` renamed to `study-drift` (tombstoned
old name). Two new commands take over what used to be side effects of
`study-classify`: `study-escape` (RQ2 coverage/escape-rate, closed vs open for
one strategy) and `study-ladder` (RQ4 ablation ladder, generalized from a
hardcoded 3-tier `naive/direct/scientific` comparison to an arbitrary ordered
list of condition tags). Full rationale and command surface: `docs/condition_model.md`
§6, `AGENTS.md`. Also cleaned 66 stale pre-tag-flip files (old
`<taxonomy>-<strategy>` naming) out of the 6 pilot bug folders in
`artifacts_full` — `context.json` untouched.

Re-ran the pilot (`manifest_pilot.json`, 6 bugs) under the new command surface
to smoke-test end-to-end: `study-run` (scientific-open) → `study-drift`,
`study-run` (scientific-closed) → `study-escape`, `study-run` (zero-free,
few-open) → `study-ladder`. All four commands produced correctly-tagged,
non-empty output. See `docs/JSS_HANDOFF.md` §4 for the actual numbers (pilot
row of each RQ table).

## 2026-07-09 — `study-drift` wiring fix + 40-bug dev-validation run

**Fix:** `analyze_batch_artifacts` (the engine behind `study-drift`) was
silently producing empty or wrong tables for RQ1 (type distribution), part of
RQ3 (per-type P/R/F1, overall Cohen's κ, confusion matrix), and RQ5
(per-project κ) — the functions existed in `analysis.py`/`comparison.py` and
were unit-tested, but were never called from this path. Confirmed by direct
inspection: `accuracy.tex` generated from real pilot data read "Strict Match:
0/6" when the true value was 5/6. Fixed by wiring `compute_type_distribution`,
`compute_per_type_metrics`, `compute_per_project_kappa`, `compute_cohens_kappa`,
and a confusion-matrix build into `analyze_batch_artifacts`'s existing loop
(uses data it already collects — no new I/O, no change to `study-run`/
`study-escape`/`study-ladder`). Predates this session's `study-classify`
redesign; not caused by it. Regression coverage added to
`tests/test_batch.py`.

**Run:** `study-plan --target-bugs 40 --min-per-project 2 --seed 42` → all 17
projects covered, 2-3 bugs each. Ran the 4 conditions the 5 RQs require
(`zero-free`, `few-open`, `scientific-open`, `scientific-closed`; `few-closed`
skipped, not needed by any current RQ) against `--artifacts-root
.dist/study/artifacts_full`, then `study-drift`/`study-escape`/`study-ladder`.
Because these three scan the whole shared prefix/postfix tree rather than
filtering by manifest (manifest = worklist, not namespace), 4 leftover pilot
bugs not in `manifest_40.json` were picked up too → **effective n=44**, not 40.

Cost: ~14.4 real LLM calls/bug across the 4 conditions (measured, not
assumed — scientific strategy averaged 2.5-2.7 calls/classification, well
under the 6-turn ceiling). Total ≈ 620 calls, ~21 minutes wall-clock, zero
Defects4J re-collection (context.json already existed for all 44 bugs from
the pre-collected 854-bug corpus).

Full results table: `docs/JSS_HANDOFF.md` §4. Headline: RQ4's taxonomy-
grounding effect is now clearly visible (43 unique free-form labels for 44
bugs collapsing to 4-5 under any taxonomy-constrained condition); RQ5's
per-project κ is now computable for all 17 projects (was "insufficient data"
for 4/5 projects at the pilot's n=6). **These are development-validation
numbers, not final results** — see `docs/JSS_HANDOFF.md`'s status flag before
citing anything from this run in the manuscript.

---

## 2026-07-10/11 — Pilot rerun after the ODC alignment audit (manifest_pilot.json, 6 bugs, all 4 conditions)

Context: `docs/odc_alignment_audit.md` (same session) fixed pre-fix evidence
leaks (modified-sources oracle, tracker fix-era content), added the Impact
opener attribute (previously vestigial — 0 populated), removed the
`odc_opener_hints`/`odc_closer_hints` keyword heuristics, and removed the
instrument-prior lines ("most Defects4J bugs are Checking/Algorithm/Method/
Assignment") from the `few`/`scientific` system prompts. Before overwriting,
the pilot's existing artifacts (all 4 conditions × 2 arms × 6 bugs = 96 files)
were copied to `.dist/study/pilot_snapshot_pre_audit_2026-07-10/` — kept
as a permanent before/after reference, not scratch.

**Provider/model/keys unchanged**: `gemini` / `gemini-3.1-flash-lite-preview`,
now via 7 `GEMINI_API_KEYS` on separate Google Cloud projects (rotation
untouched by this session — verified via `git diff` before rerunning).

```bash
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_pilot.json --artifacts-root .dist/study/artifacts_full --no-skip-existing --summary-output .dist/study/pilot_rerun_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_pilot.json --artifacts-root .dist/study/artifacts_full --taxonomy closed --no-skip-existing --summary-output .dist/study/pilot_rerun_summary.scientific-closed.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_pilot.json --artifacts-root .dist/study/artifacts_full --taxonomy free --strategy zero --no-skip-existing --summary-output .dist/study/pilot_rerun_summary.zero-free.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_pilot.json --artifacts-root .dist/study/artifacts_full --taxonomy open --strategy few --no-skip-existing --summary-output .dist/study/pilot_rerun_summary.few-open.json
```

`--no-skip-existing` was required (files already existed from the original
pilot run). The checkpoint-based skip did **not** need bypassing separately —
`checkpoint.pairs.<tag>.json` under this artifacts-root had last been written
by the 40-bug dev-validation manifest, so its stored `manifest_hash` mismatched
`manifest_pilot.json`'s hash and the loader correctly treated it as stale
("Checkpoint manifest hash mismatch — starting fresh"), confirmed by comparing
the stored hash (`ab5cf61d2db91486`, 40 completed_keys) against a freshly
computed pilot-manifest hash (`7dab9804f3ee2333`) before running anything.
All 4 runs completed 6/6, no interruptions: ~1m6s / ~1m4s / ~21s / ~33s.

### Findings (n=6 — signals, not results; see caveat below)

1. **Impact went from 0/48 populated to 36/36 populated** in every
   taxonomy-constrained classification (few-open, scientific-open,
   scientific-closed × 6 bugs × 2 arms); correctly absent in all 12
   `zero-free` rows (must stay ODC-vocabulary-free). Distribution: 31
   Capability, 5 Reliability. Impact-stability negative control on
   `scientific-open`: 6/6 prefix↔postfix agreement — but flagged
   degenerate (all six landed on Capability within that one condition, so
   κ=1.0 is not yet a meaningful noise-floor read; Compress_44 does show
   Reliability elsewhere in the table, so the field isn't a rubber stamp
   in general, just within this n=6/this condition slice).
2. **`zero-free` "changes" (12/16 of all label diffs) are re-phrasings of
   the same underlying free-text judgment**, not audit-attributable shifts
   — expected non-determinism in an unstructured baseline, not signal.
3. **Real label shifts: 7/36 taxonomy-constrained comparisons (~19%)** —
   Lang_60 (few-open prefix, scientific-open postfix), Time_27 (few-open
   prefix, scientific-closed both arms, scientific-open postfix),
   Closure_143 (few-open prefix). Notably some are **postfix-arm** shifts,
   which the leak-sanitization fix does *not* touch (postfix payloads are
   unchanged) — attributable instead to the instrument-prior removal and/or
   `odc_opener_hints` removal, which apply to both arms.
4. **Prefix↔postfix strict-match rate**: `few-open` improved 4/6→5/6
   (66.7%→83.3%, Time_27 and Closure_143 newly agree). `scientific-open` and
   `scientific-closed` held at 5/6 (83.3%) but the *specific* disagreeing bug
   changed — Time_27 flipped into agreement, Lang_60 flipped into
   disagreement. Compress_44 (Checking/Checking) was unchanged across every
   condition, before and after — a stable anchor bug.
5. **Net read: mixed, not uniformly "improved."** One bug flip is a
   16.7-point swing at this n — not remotely citable, and not meant to be.
   The directional signal (few-open genuinely improved; scientific-*
   held flat in aggregate but the underlying agreement is not identical) is
   worth watching in the confirmatory run, nothing more.

Full per-row before/after table (all 48 bug×mode×condition rows, generated
from `pilot_snapshot_pre_audit_2026-07-10/` vs the post-rerun state):

| Bug | Mode | Condition | Before | After | Changed |
|---|---|---|---|---|---|
| Lang_60 | prefix | zero-free | Incorrect Boundary Condition (conf 1.0) | Off-by-one boundary condition error (conf 1.0, impact None) | CHANGED |
| Lang_60 | prefix | few-open | Algorithm/Method (conf 0.9) | Checking (conf 0.9, impact Capability) | CHANGED |
| Lang_60 | prefix | scientific-open | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |
| Lang_60 | prefix | scientific-closed | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |
| Lang_60 | postfix | zero-free | incorrect boundary condition (conf 1.0) | Off-by-one boundary error (conf 1.0, impact None) | CHANGED |
| Lang_60 | postfix | few-open | Algorithm/Method (conf 1.0) | Algorithm/Method (conf 1.0, impact Capability) | |
| Lang_60 | postfix | scientific-open | Checking (conf 1.0) | Algorithm/Method (conf 1.0, impact Capability) | CHANGED |
| Lang_60 | postfix | scientific-closed | Algorithm/Method (conf 1.0) | Algorithm/Method (conf 1.0, impact Capability) | |
| Time_27 | prefix | zero-free | Incorrect Parsing Logic (conf 0.9) | Incorrect parsing logic for ISO period formats (conf 0.9, impact None) | CHANGED |
| Time_27 | prefix | few-open | Algorithm/Method (conf 0.85) | Checking (conf 0.9, impact Reliability) | CHANGED |
| Time_27 | prefix | scientific-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 0.9, impact Capability) | |
| Time_27 | prefix | scientific-closed | Checking (conf 0.9) | Algorithm/Method (conf 0.9, impact Capability) | CHANGED |
| Time_27 | postfix | zero-free | Incorrect logic in composite formatter construction (conf 0.95) | Incorrect logic in composite formatter construction (conf 0.95, impact None) | |
| Time_27 | postfix | few-open | Checking (conf 0.9) | Checking (conf 0.9, impact Reliability) | |
| Time_27 | postfix | scientific-open | Checking (conf 0.95) | Algorithm/Method (conf 1.0, impact Capability) | CHANGED |
| Time_27 | postfix | scientific-closed | Checking (conf 1.0) | Algorithm/Method (conf 1.0, impact Capability) | CHANGED |
| Time_25 | prefix | zero-free | Incorrect DST transition handling (conf 1.0) | Incorrect Daylight Saving Time (DST) transition handling (conf 0.95, impact None) | CHANGED |
| Time_25 | prefix | few-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 0.9, impact Capability) | |
| Time_25 | prefix | scientific-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 0.9, impact Capability) | |
| Time_25 | prefix | scientific-closed | Algorithm/Method (conf 0.95) | Algorithm/Method (conf 0.9, impact Capability) | |
| Time_25 | postfix | zero-free | incorrect logic for DST transition handling (conf 1.0) | incorrect DST transition handling (conf 1.0, impact None) | CHANGED |
| Time_25 | postfix | few-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 0.9, impact Capability) | |
| Time_25 | postfix | scientific-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 1.0, impact Capability) | |
| Time_25 | postfix | scientific-closed | Algorithm/Method (conf 1.0) | Algorithm/Method (conf 0.9, impact Capability) | |
| JxPath_20 | prefix | zero-free | Incorrect relational operator logic (conf 0.95) | Incorrect operator precedence or evaluation logic for relational expressions (conf 0.85, impact None) | CHANGED |
| JxPath_20 | prefix | few-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 0.8, impact Capability) | |
| JxPath_20 | prefix | scientific-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 0.9, impact Capability) | |
| JxPath_20 | prefix | scientific-closed | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 0.9, impact Capability) | |
| JxPath_20 | postfix | zero-free | Incorrect Argument Order in Method Call (conf 1.0) | Incorrect argument order in method call (conf 1.0, impact None) | CHANGED |
| JxPath_20 | postfix | few-open | Algorithm/Method (conf 0.9) | Algorithm/Method (conf 1.0, impact Capability) | |
| JxPath_20 | postfix | scientific-open | Algorithm/Method (conf 1.0) | Algorithm/Method (conf 1.0, impact Capability) | |
| JxPath_20 | postfix | scientific-closed | Algorithm/Method (conf 1.0) | Algorithm/Method (conf 1.0, impact Capability) | |
| Compress_44 | prefix | zero-free | Missing Input Validation (conf 1.0) | Missing Input Validation (conf 0.95, impact None) | |
| Compress_44 | prefix | few-open | Checking (conf 1.0) | Checking (conf 0.9, impact Reliability) | |
| Compress_44 | prefix | scientific-open | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |
| Compress_44 | prefix | scientific-closed | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |
| Compress_44 | postfix | zero-free | Missing Input Validation (conf 1.0) | Missing Input Validation (conf 1.0, impact None) | |
| Compress_44 | postfix | few-open | Checking (conf 1.0) | Checking (conf 1.0, impact Reliability) | |
| Compress_44 | postfix | scientific-open | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |
| Compress_44 | postfix | scientific-closed | Checking (conf 1.0) | Checking (conf 1.0, impact Reliability) | |
| Closure_143 | prefix | zero-free | input validation logic error (conf 0.95) | Input validation logic error (conf 0.95, impact None) | CHANGED |
| Closure_143 | prefix | few-open | Algorithm/Method (conf 0.9) | Checking (conf 0.9, impact Capability) | CHANGED |
| Closure_143 | prefix | scientific-open | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |
| Closure_143 | prefix | scientific-closed | Checking (conf 0.95) | Checking (conf 1.0, impact Capability) | |
| Closure_143 | postfix | zero-free | incomplete input validation and logic error (conf 0.95) | input validation and logic error (conf 1.0, impact None) | CHANGED |
| Closure_143 | postfix | few-open | Checking (conf 0.9) | Checking (conf 0.9, impact Capability) | |
| Closure_143 | postfix | scientific-open | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |
| Closure_143 | postfix | scientific-closed | Checking (conf 1.0) | Checking (conf 1.0, impact Capability) | |

**Do not cite any of this in the manuscript** — n=6, same status as every
other pilot number in `docs/JSS_HANDOFF.md`. Value here is methodological:
confirms the audit fixes are live and measurably change output (so they
weren't silently inert), and gives a first, honest (not cherry-picked) look
at direction and magnitude before spending the confirmatory run's budget.

---

## 2026-07-11 — 40-bug dev-validation rerun after the ODC alignment audit (manifest_40.json, all 4 conditions)

Context: same audit as the pilot rerun above, now applied to the larger
(effective n=44) dev-validation set — `manifest_40.json` (40 bugs) plus the
4 pilot bugs `study-drift`/`study-escape`/`study-ladder` sweep in from the
shared artifact tree (see the 2026-07-09 entry for why). Before overwriting,
all 40 bugs' existing artifacts (2 arms × 4 conditions × 2 files = 640 files)
were copied to `.dist/study/manifest40_snapshot_pre_rerun_2026-07-11/`,
along with the pre-rerun `analysis_40.json`/`taxonomy_coverage_40.json`/
`taxonomy_grounding_40.json` (also recoverable from git history, since those
three are tracked — see `CLAUDE.md`'s artifact-tracking policy — but copied
alongside for a single before/after location).

```bash
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_40.json --artifacts-root .dist/study/artifacts_full --no-skip-existing --summary-output .dist/study/manifest40_rerun_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_40.json --artifacts-root .dist/study/artifacts_full --taxonomy closed --no-skip-existing --summary-output .dist/study/manifest40_rerun_summary.scientific-closed.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_40.json --artifacts-root .dist/study/artifacts_full --taxonomy free --strategy zero --no-skip-existing --summary-output .dist/study/manifest40_rerun_summary.zero-free.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_40.json --artifacts-root .dist/study/artifacts_full --taxonomy open --strategy few --no-skip-existing --summary-output .dist/study/manifest40_rerun_summary.few-open.json

python -m d4j_odc_pipeline study-drift  --prefix-dir .dist/study/artifacts_full/prefix --postfix-dir .dist/study/artifacts_full/postfix --manifest .dist/study/manifest_40.json
python -m d4j_odc_pipeline study-escape --prefix-dir .dist/study/artifacts_full/prefix --manifest .dist/study/manifest_40.json
python -m d4j_odc_pipeline study-ladder --prefix-dir .dist/study/artifacts_full/prefix --manifest .dist/study/manifest_40.json
```

**Cost:** 186 + 185 (177 + 2 retry attempts, see gotcha below) + 80 + 80 = 531
LLM calls, ~24 minutes wall-clock across the 4 `study-run` invocations. Well
inside a single key's ~1,500 RPD, let alone the 7-key rotation.

**Gotcha — transient per-bug LLM failure, not a pipeline bug:**
`scientific-closed`'s first pass completed 39/40 (`prefix_ok: 39`); `Jsoup_12`'s
prefix arm failed with `Could not parse a JSON object from the LLM response.`
(`parsing.py::extract_json_object` — the model's final turn didn't contain a
parseable JSON object). Its classification file was left at its pre-rerun
(stale) content rather than overwritten, since the write only happens on
success. A same-bug retry (`study-run` against a hand-built one-entry manifest,
`.dist/study/manifest_jsoup12_retry.json`, `--no-skip-existing`) failed
**again** with the identical error; a third attempt succeeded cleanly,
confirming this was LLM output flakiness for that one bug/condition, not a
structural problem with its evidence. Verified all 80/80 files (40 bugs × 2
arms) for `scientific-closed` carry a `created_at` timestamp from this run
before treating the condition as complete. Two operational lessons for future
reruns: (1) `study-run`'s per-bug failure handling degrades gracefully — one
bad bug doesn't abort the batch or corrupt the summary counts, but it also
silently leaves stale content in place, so **check `prefix_ok`/`postfix_ok`
against `total_entries` in the summary JSON, don't just check the process
exit code**; (2) there's no CLI flag to retarget a single bug from an
existing manifest — build a one-entry manifest by extracting the entry from
the original.

### Findings (effective n=44 — development-validation scale, still not final)

Comparing `analysis_40.json` / `taxonomy_coverage_40.json` /
`taxonomy_grounding_40.json` before (git `HEAD`, the 2026-07-09 run) vs. after
(this rerun):

| Metric (condition) | Before | After | Δ |
|---|---|---|---|
| Impact populated (few/scientific × both arms) | 0/176 | 176/176 | fixed is live |
| Impact distribution (prefix, all taxonomy-constrained) | n/a | Capability 84.1% (37/44), Reliability 15.9% (7/44) | only 2/13 categories used |
| **Impact** prefix↔postfix agreement (negative control) | n/a | 97.7% raw (43/44), κ=0.920 | new — see below |
| Type strict match (scientific-open, RQ3) | 81.8% (36/44) | 72.7% (32/44) | **−9.1 pts** |
| Type top-2 match | 97.7% (43/44) | 95.5% (42/44) | −2.3 pts |
| Type family match | 97.7% (43/44) | 93.2% (41/44) | −4.5 pts |
| Type Cohen's κ (scientific-open) | 0.726 | 0.601 | −0.125 |
| Type changed / drift rate | 18.2% (8/44) | 27.3% (12/44) | +9.1 pts |
| RQ2 escape rate (closed→open) | 0.0% | 0.0% | unchanged |
| RQ2 coverage rate | 100% | 100% | unchanged |
| RQ2 closed↔open shift κ (8-cat) | 0.709 | 0.668 | −0.041 |
| RQ2 shifted count | 8/44 | 9/44 | +1 |
| RQ4 vocabulary reduction ratio | 0.837 | 0.841 | ~unchanged |
| RQ4 `zero-free` unique labels | 43/44 | 44/44 | slightly more varied |

1. **Impact is fully populated and behaves exactly as the negative-control
   design predicted**: 97.7% prefix↔postfix agreement (κ=0.920) vs. Type's
   72.7% (κ=0.601) — Impact (opener, fix-independent per v5.2) stays stable
   across arms while Type (closer, fix-choice-dependent) genuinely drifts.
   This is the cleanest result of the rerun and directly supports the
   negative-control argument in `latex/jss/main.tex`. Impact is skewed hard
   toward Capability/Reliability (2 of 13 categories) — an honest limitation
   already flagged in the audit's Threats-to-Validity additions, not a
   surprise.
2. **Type prefix↔postfix agreement dropped, not improved — and this is the
   direction the audit predicted, not a regression.** The audit's finding 2
   was that leaked fix knowledge (modified-sources list, fix-era report text)
   was "softening RQ3/RQ5 prefix-vs-postfix contrast" — i.e. artificially
   inflating agreement by handing the prefix arm partial fix knowledge.
   Removing that leak should make the prefix arm a genuinely blind predictor
   again, and agreement dropping toward the true difficulty of blind
   prediction is exactly what happened, at a much more reliable n=44 (vs. the
   pilot's inconclusive n=6). **Do not read this as "the pipeline regressed"
   — read it as evidence the leak fix had a real, measurable effect.**
3. **The drop is not uniform** — 9 bugs flipped match→mismatch (`Cli_17`,
   `Cli_32`, `Compress_15`, `JacksonCore_24`, `JxPath_22`, `Lang_43`,
   `Lang_60`, `Math_34`, `Mockito_26`), 5 flipped mismatch→match (`Chart_10`,
   `Codec_3`, `Collections_21`, `Jsoup_12`, `Time_27`), netting 36→32. In most
   flips the **prefix** classification is what moved (postfix stayed put or
   moved less) — consistent with the sanitization change being prefix-arm-only
   by design. This has not been individually traced to confirm each flip's
   prefix payload actually contained a removed leak; it's the plausible
   mechanism given where the code changed, not a proven causal chain per bug.
4. **RQ2's headline (zero escapes to "Other") is untouched by the leak
   fix** — still 0/44 both before and after. That result was never
   leak-dependent, and this rerun corroborates it wasn't an artifact either.
5. **RQ4's taxonomy-grounding effect is untouched** (vocabulary reduction
   0.837→0.841, essentially flat) — collapsing free-form labels under a
   taxonomy is robust to the prior-removal, as expected (that fix targeted
   the instrument's *distributional* prior, not its vocabulary-narrowing
   mechanism).
6. **Lang-specific numbers are not reliable at this scale.** Only 3 Lang bugs
   exist in the effective 44 (`Lang_27`, `Lang_43`, `Lang_60`). Per-project
   Type κ for Lang swung **1.0 → −0.5** — driven by 2 of the 3 bugs
   (`Lang_43`, `Lang_60`) flipping from match to mismatch; with n=3, one or
   two flips produce wild kappa swings and this number should not be
   interpreted as "Lang got worse." This is the concrete argument for running
   the full 61-bug Lang corpus separately (already collected in
   `artifacts_full`, no re-collection needed) before drawing any Lang-specific
   conclusion for the supervisor.

**Do not cite any of this in the manuscript** — development-validation scale,
same status as every other number in `docs/JSS_HANDOFF.md`. Value here is
confirmatory: the audit fixes are live, they move the numbers in the
predicted direction at a much less noisy n=44, and the parts of the pipeline
that shouldn't have been leak-sensitive (RQ2 escape rate, RQ4 vocabulary
reduction) indeed didn't move.

---

## 2026-07-11 — Full Lang project run, all 5 valid conditions (manifest_lang61.json, 61 bugs)

Context: supervisor's specific interest is the Lang project; the 44-bug
dev-validation set above only contains 3 Lang bugs (too few for a reliable
per-project statistic — its own entry above shows Lang's κ swinging 1.0→−0.5
off 2 bug flips). Defects4J's Lang project has 61 non-deprecated bugs, all
already collected in `artifacts_full` (both arms) — no re-collection needed,
classification-only cost.

**Manifest built directly from the corpus, not via `study-plan`:**
`.dist/study/manifest_lang61.json` was hand-built by listing
`artifacts_full/prefix/Lang_*_prefix` (61 matches) and verifying `context.json`
exists in both arms for every one, rather than invoking `study-plan` (which
would call live Defects4J and risks a bug-list mismatch against what's
actually pre-collected, forcing an unplanned real collection). All 61 had
context already — zero collection calls.

**All 5 valid conditions run** (`docs/condition_model.md`'s full set — the
first time `few-closed` has ever been run in this study; the other 4 already
had 3 bugs — `Lang_27`, `Lang_43`, `Lang_60` — freshly classified from the
40-bug rerun above, which `--no-skip-existing`-less `study-run` correctly
auto-skipped rather than re-billed):

```bash
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_lang61.json --artifacts-root .dist/study/artifacts_full --summary-output .dist/study/lang61_run_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_lang61.json --artifacts-root .dist/study/artifacts_full --taxonomy open   --strategy few        --summary-output .dist/study/lang61_run_summary.few-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_lang61.json --artifacts-root .dist/study/artifacts_full --taxonomy free   --strategy zero       --summary-output .dist/study/lang61_run_summary.zero-free.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_lang61.json --artifacts-root .dist/study/artifacts_full --taxonomy closed --strategy scientific --summary-output .dist/study/lang61_run_summary.scientific-closed.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_lang61.json --artifacts-root .dist/study/artifacts_full --taxonomy closed --strategy few        --summary-output .dist/study/lang61_run_summary.few-closed.json
```

**Real pipeline bug found and fixed: `parsing.py::extract_json_object`
rejected valid-content LLM output that contained a literal unescaped
newline inside a JSON string value.** `Lang_41`'s prefix arm under
`zero-free` failed 3/3 times with the identical
`Could not parse a JSON object from the LLM response.` error — identical,
not just similar, because `zero-free`/single-sample calls run at
`temperature=0.0` (`pipeline.py::classify_bug_context`), so the model's
output is deterministic and blind retries can never succeed if the output
itself is malformed. Reproduced standalone (`load_context` +
`build_messages` + `LLMClient.complete` against the real context/prompt) and
found the model had embedded a raw `\n` byte inside its `"symptom"` string
field instead of escaping it — invalid per strict JSON (RFC 8259) but
recoverable. Fix: `json.JSONDecoder(strict=False)` in `extract_json_object`
(one line) — tolerates control characters inside string values without
weakening structural parsing. Verified against `tests/test_parsing.py` (2/2
pass) and the full suite (143/145, only the 2 pre-existing Windows/WSL-only
failures), then verified end-to-end: `Lang_41` classified cleanly on the next
attempt. **This bug is not Lang-specific or manifest-specific** — any bug in
the 854-corpus could trigger it in any future run (it depends on what the
model happens to write in a prose field, not on the bug's evidence content);
today's earlier runs (the pilot rerun, the 40-bug rerun) were checked and had
zero silently-swallowed failures of this kind before the fix landed — the
one real failure hit before this fix (`Jsoup_12`, `scientific-closed`) was
in the multi-turn agentic loop, where turn-to-turn API-level variation let a
retry eventually produce different (parseable) output; that mechanism
doesn't exist for single-shot conditions, which is exactly why `Lang_41`
couldn't self-resolve without the fix.

**Cost:** 249 (scientific-open, 58 new + 3 skipped) + 116 (few-open) + 116 + 3
(zero-free, incl. 2 failed + 1 successful `Lang_41` retry) + 244
(scientific-closed) + 122 (few-closed, all 61 new) = 850 calls for this run;
**1,381 calls total today** across both reruns. Still comfortably inside a
single key's ~1,500 RPD, and ~13% of the 7-key ~10,500/day aggregate.

### Results (n=61, Lang project only — most reliable project-level numbers produced so far)

Computed via `study-drift`/`study-escape`/`study-ladder` pointed at a
**symlink view** (`.dist/study/lang61_{prefix,postfix}_view/`, one symlink
per Lang bug folder back into `artifacts_full`) rather than
`artifacts_full/prefix` directly — `_discover_pairs` scans whichever
directory it's given non-recursively, and `artifacts_full` now holds
classifications for non-Lang bugs under the same tags (from the 40-bug
rerun), so scanning it directly would have mixed projects. No data was
copied, only symlinked; `--manifest` does not filter analysis scope in this
codebase (documented gotcha — worklist, not namespace), so this view trick is
the correct way to get a project-only cut of a shared artifact tree without
touching it.

```bash
python -m d4j_odc_pipeline study-drift  --prefix-dir .dist/study/lang61_prefix_view --postfix-dir .dist/study/lang61_postfix_view --manifest .dist/study/manifest_lang61.json --output .dist/study/analysis_lang61.json --report .dist/study/analysis_lang61.md
python -m d4j_odc_pipeline study-escape --prefix-dir .dist/study/lang61_prefix_view --manifest .dist/study/manifest_lang61.json --output .dist/study/taxonomy_coverage_lang61.json
python -m d4j_odc_pipeline study-ladder --prefix-dir .dist/study/lang61_prefix_view --manifest .dist/study/manifest_lang61.json --tags "zero-free,few-open,scientific-open,few-closed,scientific-closed" --output .dist/study/taxonomy_grounding_lang61.json
```

| Metric (scientific-open unless noted) | Value |
|---|---|
| Type strict match | 86.9% (53/61) |
| Type top-2 match | 100% (61/61) |
| Type family match | 100% (61/61) |
| Type Cohen's κ | 0.766 |
| Type changed / drift rate | 13.1% (8/61) |
| Type distribution (prefix) | Algorithm/Method 49.2%, Checking 45.9%, Assignment/Init 3.3%, Relationship 1.6% |
| Impact distribution (prefix) | Capability 70.5%, Reliability 27.9%, Serviceability 1.6% |
| Impact prefix↔postfix agreement | 95.1% (58/61), κ=0.890 |
| RQ2 coverage / escape rate (closed→open) | 100% / 0% |
| RQ2 shift κ (closed vs open, 8-cat) | 0.767 |
| RQ4 vocabulary reduction (5-tag ladder) | 0.870 |

1. **Lang's Type profile is narrower than the general corpus**: only 4 of 7
   ODC types appear at all, and Algorithm/Method + Checking alone account for
   95.1% (58/61). Whether that's a real property of Lang's bug population or
   an artifact of this instrument is not something a single project can
   answer — worth a cross-project comparison once other projects have n>30.
2. **The negative-control pattern holds at project scale, not just in
   aggregate**: Impact agreement (95.1%, κ=0.890) is well above Type
   agreement (86.9%, κ=0.766) — same direction as the 44-bug set, now on a
   cleaner single-project sample.
3. **n=61 makes Lang's numbers far more usable than the 44-set's n=3** — this
   was the actual point of the exercise. 86.9% strict match / κ=0.766 is a
   real, citable-scale project-level result (still development-validation
   status pending the confirmatory run, but no longer a small-n artifact).
4. `few-closed` ran for the first time anywhere in this study — no prior
   baseline to compare against, so no drift/before-after numbers for it here,
   only its contribution to the RQ4 ladder above.

**Do not cite any of this in the manuscript yet** — same development-
validation status as every other number in this log. The Lang-specific
numbers are more statistically usable than anything produced so far
project-scoped, but still pre-confirmatory-run.

---

## 2026-07-11 — Cross-condition drift/impact/ladder synthesis (44-set + Lang-61, all conditions)

Context: the runs above only ever computed `study-drift` for the *default*
condition (`scientific-open`) for each dataset. This pass fills in the other
conditions — `zero-free`, `few-open`, `scientific-closed` for both datasets,
plus `few-closed` for Lang-61 — so drift/impact can be compared across the
full condition space, not just one condition. Pure local computation, zero
LLM calls.

**Contamination guard:** by this point `artifacts_full` holds classifications
for the 44-set AND the 61 Lang bugs under the same tags (`zero-free`,
`few-open`, `scientific-open`, `scientific-closed`), since both reruns wrote
into the same shared tree. `study-drift`/`_discover_pairs` scans whichever
directory it's given non-recursively with no manifest-based filtering (the
`--manifest` flag only derives `expected_projects` — confirmed by reading
`analyze_batch_artifacts`'s signature directly, it takes no manifest/entries
parameter). Pointing it at `artifacts_full/prefix` directly for, say,
`zero-free` would now silently mix in the 58 new Lang bugs and produce a
102-bug analysis, not a clean 44-bug one. Fix: built a matching **44-set
symlink view** (`.dist/study/manifest44_{prefix,postfix}_view/`, 44 symlinks
each, union of `manifest_40.json` ∪ `manifest_pilot.json`) the same way the
Lang-61 view was built earlier, and ran every condition against the
appropriate view. Sanity-checked: `scientific-open` recomputed through the
44-set view reproduces `analysis_40.json` exactly (`type_changed: 12`,
matching the existing stored file) — confirms the view approach doesn't
alter results, only scope.

```bash
V44=.dist/study/manifest44_prefix_view; VP44=.dist/study/manifest44_postfix_view
VL=.dist/study/lang61_prefix_view; VPL=.dist/study/lang61_postfix_view

python -m d4j_odc_pipeline study-drift --prefix-dir $V44 --postfix-dir $VP44 --manifest .dist/study/manifest_40.json --taxonomy free   --strategy zero       --output .dist/study/analysis_44_zero-free.json         --report .dist/study/analysis_44_zero-free.md
python -m d4j_odc_pipeline study-drift --prefix-dir $V44 --postfix-dir $VP44 --manifest .dist/study/manifest_40.json --taxonomy open   --strategy few        --output .dist/study/analysis_44_few-open.json          --report .dist/study/analysis_44_few-open.md
python -m d4j_odc_pipeline study-drift --prefix-dir $V44 --postfix-dir $VP44 --manifest .dist/study/manifest_40.json --taxonomy closed --strategy scientific --output .dist/study/analysis_44_scientific-closed.json  --report .dist/study/analysis_44_scientific-closed.md

python -m d4j_odc_pipeline study-drift --prefix-dir $VL  --postfix-dir $VPL  --manifest .dist/study/manifest_lang61.json --taxonomy free   --strategy zero       --output .dist/study/analysis_lang61_zero-free.json        --report .dist/study/analysis_lang61_zero-free.md
python -m d4j_odc_pipeline study-drift --prefix-dir $VL  --postfix-dir $VPL  --manifest .dist/study/manifest_lang61.json --taxonomy open   --strategy few        --output .dist/study/analysis_lang61_few-open.json         --report .dist/study/analysis_lang61_few-open.md
python -m d4j_odc_pipeline study-drift --prefix-dir $VL  --postfix-dir $VPL  --manifest .dist/study/manifest_lang61.json --taxonomy closed --strategy scientific --output .dist/study/analysis_lang61_scientific-closed.json --report .dist/study/analysis_lang61_scientific-closed.md
python -m d4j_odc_pipeline study-drift --prefix-dir $VL  --postfix-dir $VPL  --manifest .dist/study/manifest_lang61.json --taxonomy closed --strategy few        --output .dist/study/analysis_lang61_few-closed.json       --report .dist/study/analysis_lang61_few-closed.md

python -m d4j_odc_pipeline study-ladder --prefix-dir $V44 --manifest .dist/study/manifest_40.json --tags "zero-free,few-open,scientific-open,scientific-closed" --output .dist/study/taxonomy_grounding_44_extended.json
```

### Findings

| Condition | 44-set strict / κ | Lang-61 strict / κ | 44-set impact κ | Lang-61 impact κ |
|---|---|---|---|---|
| zero-free | 11.4% / 0.111 | 24.6% / 0.240 | n/a (not prompted) | n/a |
| few-open | 79.5% / 0.651 | 78.7% / 0.608 | 0.835 | 0.836 |
| scientific-open | 72.7% / 0.601 | 86.9% / 0.766 | 0.920 | 0.890 |
| scientific-closed | 68.2% / 0.516 | 82.0% / 0.687 | 0.808 | 0.886 |
| few-closed | not run | 75.4% / 0.543 | not run | 0.762 |

1. **No single condition is "best" across both datasets** — `few-open` has
   the highest Type agreement on the 44-set (79.5%); `scientific-open` is
   clearly highest on Lang-61 (86.9%). Condition ranking is corpus-dependent;
   resist picking a universal "winner" from one dataset's ordering.
2. **Open taxonomy beats its Closed counterpart on Type agreement, 3/3 times
   it's directly comparable**: `few-open`>`few-closed` (Lang: 78.7% vs
   75.4%), `scientific-open`>`scientific-closed` (44-set: 72.7% vs 68.2%;
   Lang: 86.9% vs 82.0%). Forcing the closed 7-type taxonomy under two
   different evidence sets (prefix vs postfix) more often yields two
   *different* forced choices than leaving an "Other" escape open.
3. **Impact's κ beats Type's κ in all 8 measured condition/dataset cells**,
   not just the `scientific-open` cell reported earlier — this is now the
   best-supported finding of the whole audit follow-up. `few-closed` has the
   *weakest* Impact reliability of the four impact-bearing conditions
   (κ=0.762, Lang) — plausibly the least-grounded prompt combination (no
   open-taxonomy escape, no scientific-loop evidence probing), not
   independently verified further.
4. **`zero-free`'s numbers are not comparable to the others** — `family_match`
   reads as 100% in the raw output for both datasets, but that's a
   computation artifact: free-text labels have no ODC family, so
   `prefix_family=None`/`postfix_family=None` and the comparator counts
   `None == None` as a match. Ignore `zero-free` family/top-2 columns; its
   strict-match numbers alone are usable, and even those mostly measure
   text-rephrasing noise, not conceptual disagreement.
5. **Vocabulary reduction is condition-agnostic**: 0.841 (44-set, 3- or 4-tag
   ladder — identical either way) vs 0.870 (Lang-61, 5-tag,
   `taxonomy_grounding_lang61.json`, computed in the previous entry). Doesn't
   matter which taxonomy-constrained condition is compared against
   `zero-free` — the collapse from near-one-label-per-bug down to 4-5 total
   labels is essentially the same size regardless.

**scientific-open Type distribution, prefix vs postfix** (the condition drilled
into in chat afterward):

44-set (n=44): Checking 43.2%→31.8%, Algorithm/Method 40.9%→38.6%,
Function/Class/Object 9.1%→13.6%, Assignment/Initialization 6.8%→13.6%,
Interface/O-O Messages 0%→2.3%. 12 bugs drifted; 8 of the 12 started as
Checking in prefix (`Cli_32`, `Closure_140`, `JacksonCore_24`, `JacksonXml_3`,
`Jsoup_28`, `JxPath_22`, `Lang_60`, `Math_34`), matching the aggregate drop.

Lang-61 (n=61): Algorithm/Method 49.2%→45.9%, Checking 45.9%→45.9%
(unchanged count), Assignment/Initialization 3.3%→6.6%, Relationship
1.6%→1.6%. 8 bugs drifted (`Lang_21`, `Lang_26`, `Lang_29`, `Lang_34`,
`Lang_43`, `Lang_53`, `Lang_60`, `Lang_61`) — split evenly 3-and-3 between
Checking↔Algorithm/Method in both directions, plus `Lang_26`/`Lang_29` both
independently make the identical Algorithm/Method→Assignment/Initialization
move (not investigated further — worth a manual look if there's a shared fix
pattern).

**scientific-open Impact distribution, prefix vs postfix**: 44-set Capability
84.1%→81.8%, Reliability 15.9%→18.2%, 1 disagreement (`Gson_7`,
Capability→Reliability). Lang-61 Capability 70.5%→65.6%, Reliability
27.9%→32.8%, Serviceability 1.6%→1.6% (unchanged), 3 disagreements (`Lang_35`,
`Lang_56`, `Lang_65`, all Capability→Reliability). **Every Impact
disagreement in both datasets moves the same direction (Capability→
Reliability) — never the reverse, never involving Serviceability.** Part of
why Impact's κ is so much higher than Type's: not just fewer disagreements,
but the ones that exist are clustered on one transition instead of scattered.

**Also from this session**: found and fixed a real, non-corpus-specific
pipeline bug while running the Lang-61 conditions —
`parsing.py::extract_json_object` used strict-mode `json.JSONDecoder()`,
which rejects LLM output containing a literal unescaped control character
(e.g. a raw newline) inside a JSON string value. `Lang_41`'s prefix arm under
`zero-free` failed identically 3/3 times (deterministic at temperature=0, so
retries alone could never fix it). Fixed with `JSONDecoder(strict=False)`;
regression test added (`tests/test_parsing.py::test_extract_json_object_tolerates_unescaped_control_character`).
Full write-up in the "Full Lang project run" entry above.

**Do not cite any of this in the manuscript** — same development-validation
status as everything else in this log.

---

## 2026-07-25 — Chart/Time/Mockito project runs, scientific-open + few-open (manifest_chart26.json, manifest_time26.json, manifest_mockito38.json)

Context: supervisor wants results for the remaining Defects4J projects
(Chart, Math, Time, Mockito, Closure) in addition to Lang. Same approach as
the Lang-61 run: one hand-built, single-project manifest per project,
classified only under `scientific-open` (primary condition) and `few-open`
(strong static prompt) — `zero-free` explicitly deferred (low value when
every bug is unique; revisit later if budget allows). This session covers
only the three smallest projects (Chart, Time, Mockito); Math (106) and
Closure (174) are deferred pending review of these results.

**Active bug counts verified against the local Defects4J v3.0.1 clone**
(`defects4j bids -p <Project>`, not the commonly-cited nominal 2014-paper
counts) — these differ from nominal by each project's deprecated-bug count:
Chart 26 (0 deprecated), Time 26 (1 deprecated: Time-21,
`JVM8.Not.Reproducible`), Mockito 38 (0 deprecated). See
`framework/projects/<Project>/deprecated-bugs.csv` in the Defects4J clone.

**Manifests built directly from the corpus, not via `study-plan`** (same
rationale as Lang-61 — guarantees 100% context reuse against what's actually
pre-collected): for each project, listed
`artifacts_full/prefix/<Project>_*_prefix` and verified `context.json` exists
in both prefix and postfix arms for every bug. All matched the verified
active-bug counts exactly (26/26/38) with zero missing contexts — full corpus
was already collected, zero collection calls needed for any of the three
projects.

```bash
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_chart26.json   --artifacts-root .dist/study/artifacts_full --summary-output .dist/study/chart26_run_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_chart26.json   --artifacts-root .dist/study/artifacts_full --taxonomy open --strategy few --summary-output .dist/study/chart26_run_summary.few-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_time26.json    --artifacts-root .dist/study/artifacts_full --summary-output .dist/study/time26_run_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_time26.json    --artifacts-root .dist/study/artifacts_full --taxonomy open --strategy few --summary-output .dist/study/time26_run_summary.few-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_mockito38.json --artifacts-root .dist/study/artifacts_full --summary-output .dist/study/mockito38_run_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_mockito38.json --artifacts-root .dist/study/artifacts_full --taxonomy open --strategy few --summary-output .dist/study/mockito38_run_summary.few-open.json
```

**Transient rate-limit failures on Mockito's scientific-open run, resolved by
a plain rerun.** First attempt completed 35/38 (not interrupted, not a budget
stop): `Mockito_14` postfix, `Mockito_16` prefix, `Mockito_17` postfix each
failed with `LLM request failed after 5 attempts (last status: 429)`. This is
a single call exhausting its per-key retry/failover budget during a momentary
burst, not the 7-key aggregate daily quota (total run cost was 225 calls,
nowhere near the ~10,500/day aggregate — see
[[gemini-key-rotation-and-rate-limits]]). Re-running the identical
`study-run` command auto-skipped the 35 already-classified bugs (checkpoint +
file-existence skip-check) and reprocessed only the 3 failures, which
succeeded cleanly on the retry (8 calls,
`mockito38_run_summary.scientific-open.retry1.json`). Final state verified by
direct file count: 38/38 `classification.scientific-open.json` in both
prefix and postfix. No other project/condition in this session hit this
error.

**Cost and wall-clock** (measured from each run's summary JSON / progress
bar):

| Project | Condition | Calls | Wall-clock | Completed |
|---|---|---|---|---|
| Chart (26) | scientific-open | 109 | 6:01 | 26/26 |
| Chart (26) | few-open | 46 | 2:31 | 26/26 |
| Time (26) | scientific-open | 115 | 4:48 | 26/26 |
| Time (26) | few-open | 44 | 2:53 | 26/26 |
| Mockito (38) | scientific-open | 225 + 8 (retry) | 12:59 + 0:22 | 38/38 |
| Mockito (38) | few-open | 72 | 4:09 | 38/38 |

Total: **619 calls, ~34 minutes wall-clock** across all three projects/both
conditions. Comfortably inside the default `--daily-call-budget 1400` per
invocation (no override needed) and a small fraction of the 7-key ~10,500/day
aggregate.

**Verification**: for every project × condition × arm, direct
`find .../classification.<tag>.json | wc -l` matched the verified active bug
count exactly (26/26/38 in every one of the 12 project×condition×arm cells).
No manuscript-relevant results computed yet — this entry is classification-only;
`study-drift`/`study-escape`/`study-ladder` (via a per-project symlink view,
same pattern as `lang61_{prefix,postfix}_view`) and xlsx export are deferred
to a later, explicitly-requested step.

**Next**: Math (106 active bugs) and Closure (174 active bugs) remain,
pending review of these three projects' results. `zero-free` remains
deferred for all five projects pending a later budget/usefulness call.

**Drift analysis (same day)**: built per-project symlink views
(`.dist/study/{chart26,time26,mockito38}_{prefix,postfix}_view/`) and ran
`study-drift` for both `scientific-open` and `few-open` on all three
projects (`analysis_<project>_<tag>.{json,md}`). Headline: Impact drifts far
less than Type everywhere (consistent with [[odc-alignment-audit]]). Type
drift: Chart 7/26 (sci) / 9/26 (few), Time 3/26 (sci) / 8/26 (few), Mockito
20/38 (sci) / 9/38 (few). **Mockito scientific-open is an outlier** — 52.6%
type drift, κ=0.212, and 8 of its 20 drifted bugs cross ODC *family*
boundaries entirely (vs. 0-1 in every other cell). Traced all 8
family-crossing bugs (Mockito-5/14/16/17/20/23/30/32): every single one had
`code_snippets` sourced 100% from the `test/` tree in pre-fix `context.json`
— zero production-source code — confirming this is the known
[[frame-selection-gap-and-fix-plan]] gap (code_snippets misses the buggy
method for non-throwing bugs), not a new issue. Mechanism: prefix arm
classifies from test-behavior inference alone (lands on CDF-family types —
Algorithm/Method, Checking, Assignment/Initialization); postfix arm sees the
real diff and anchors on what the patch mechanically did, which for Mockito
often turns out to be a structural change (new wrapper class, changed method
signature, added settings capability) → Structural-family types. 5/8 follow
this CDF→Structural direction; the other 3 go the opposite way when the
diff-grounded fix turns out simpler than the blind guess. **Not yet fixed —
still flagged NOT YET IMPLEMENTED in memory.** Given Math/Closure both have
plenty of non-throwing, internals-heavy bugs too, expect this to inflate
their scientific-open drift similarly unless addressed first.

---

## 2026-07-25 — Math project run, all 3 currently-in-scope conditions (manifest_math106.json, 106 bugs)

Context: continuing the multi-project expansion after Chart/Time/Mockito.
User reviewed the Chart/Time/Mockito xlsx reports and the Mockito
frame-selection-gap finding, then asked to proceed to Math (the first of
the two "big" projects) running all three conditions
(`scientific-open`/`few-open`/`zero-free`) together rather than staging
zero-free separately again.

**Active bug count**: 106, 0 deprecated (`defects4j bids -p Math`, matches
nominal). Manifest hand-built the same way as the others —
`manifest_math106.json`, 106/106 bugs with `context.json` in both arms
already present in `artifacts_full`, zero collection calls.

```bash
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_math106.json --artifacts-root .dist/study/artifacts_full --summary-output .dist/study/math106_run_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_math106.json --artifacts-root .dist/study/artifacts_full --taxonomy open --strategy few --summary-output .dist/study/math106_run_summary.few-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_math106.json --artifacts-root .dist/study/artifacts_full --taxonomy free --strategy zero --summary-output .dist/study/math106_run_summary.zero-free.json
```

**Cost and wall-clock** — no failures/retries this time (unlike Mockito):

| Condition | Calls | Wall-clock | Completed |
|---|---|---|---|
| scientific-open | 486 | 19:13 | 106/106 |
| few-open | 208 | 11:36 | 106/106 |
| zero-free | 208 | 8:02 | 106/106 |

Total: **902 calls, ~38.85 min**. Combined with the Chart/Time/Mockito work
earlier the same day (781 calls across all three conditions/projects), the
day's running total is **1,683 calls** — ~16% of the 7-key ~10,500/day
aggregate, in line with the pre-run estimate (825-1,030 predicted for Math
vs. 902 actual — scientific-open landed mid-estimate at 4.58 calls/bug,
between Chart/Time's ~4.2-4.4 and Mockito's outlier 6.13).

**Verification**: direct file count confirmed 106/106
`classification.<tag>.json` in both prefix and postfix arms for all three
conditions (318 classification files total for this run).

**Not yet done for Math**: drift analysis (`study-drift` + symlink views,
same as Chart/Time/Mockito) and xlsx report. Closure (174 active bugs, 2
deprecated) remains the only project not yet started.

## 2026-07-26 — Closure project run, all 3 currently-in-scope conditions (manifest_closure174.json, 174 bugs)

Context: last remaining project of the five (Chart, Time, Mockito, Math done).
User asked to "repeat the process for closure" — same as Math: all three
in-scope conditions (`scientific-open`/`few-open`/`zero-free`) together,
followed by the log entry and xlsx report.

**Active bug count**: 174, 2 deprecated (Closure-63, Closure-93, both
"Duplicate" per the project plan's earlier `defects4j bids` check — not
re-queried live this run). Manifest hand-built the same way as the others —
`manifest_closure174.json`, built from the `artifacts_full/prefix/Closure_*`
folder listing rather than a live `defects4j bids` call; confirmed 63 and 93
are absent from that listing (consistent with them being deprecated) and that
all 174 selected bug folders have `context.json` in both prefix and postfix
arms already present in `artifacts_full`, zero collection calls needed.

```bash
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_closure174.json --artifacts-root .dist/study/artifacts_full --summary-output .dist/study/closure174_run_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_closure174.json --artifacts-root .dist/study/artifacts_full --taxonomy open --strategy few --summary-output .dist/study/closure174_run_summary.few-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_closure174.json --artifacts-root .dist/study/artifacts_full --taxonomy free --strategy zero --summary-output .dist/study/closure174_run_summary.zero-free.json
```

**Cost and wall-clock** — no failures/retries, all runs read directly off the
pipeline's own completion progress bar:

| Condition | Calls | Wall-clock | Completed |
|---|---|---|---|
| scientific-open | 897 | 38:33 | 174/174 |
| few-open | 342 | 19:32 | 174/174 |
| zero-free | 342 | 14:22 | 174/174 |

Total: **1,581 calls, ~72.4 min**. This is the first study activity of the
day (2026-07-26), so the day's running total is just **1,581 calls** — ~15%
of the 7-key ~10,500/day aggregate. Scientific-open landed at 5.16
calls/bug, the highest of the five projects so far (Chart/Time ~4.2-4.4,
Mockito 6.13 outlier, Math 4.58) — plausibly Closure's larger/more complex
codebase (JS compiler vs. Chart/Time/Math's smaller libraries) driving more
agentic-loop turns per bug on average.

**Verification**: direct file count confirmed 174/174
`classification.<tag>.json` in both prefix and postfix arms for all three
conditions (1,044 classification files total for this run).

**Not yet done for Closure**: drift analysis and xlsx report (queued next,
per the same "repeat the process" instruction). With this run, all five
projects (Chart, Time, Mockito, Math, Closure) now have classification data
for scientific-open/few-open/zero-free.

## 2026-09-15 — Closure project run, artifacts_v2 corpus, scientific-open + few-open (manifest_closure152_v2.json, 152 of 174 bugs)

Context: continuing the artifacts_v2 rerun (Chart/Lang/Math/Mockito/Time already
done, 2026-09-13/14) after teammates (Alvee + others) collected and pushed
Closure contexts via a separate WSL/Windows lane, merged into `fix_jss` at
commit `1fd5fe1`/`765a08f`. Closure was the one project not yet in `artifacts_v2`.

**Bug count**: 174 active (`defects4j bids -p Closure`, confirmed live with
`JAVA_HOME=java-11`). 152 have both prefix and postfix `context.json` in
`artifacts_v2` — the manifest (`manifest_closure152_v2.json`, hand-built from the
folder-listing intersection) covers exactly these. 22 active bugs are not yet
usable: `1` and `143` were collected but quarantined
(`.dist/study/quarantine_bad_fix_diff/`) for defective fix diffs; `49`-`69` except
`63` (one of the two known-deprecated ids, the other being `93`) were simply not
collected yet. Ran `scripts/check_contexts.py` against the 152-bug manifest first:
304/304 contexts usable, 0 missing, 0 stale (all collected on/after 2026-08-10,
i.e. post frame-selection-gap-fix) — confirmed before spending any LLM calls.

```bash
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_closure152_v2.json --artifacts-root .dist/study/artifacts_v2 --taxonomy open --strategy scientific --daily-call-budget 2000 --summary-output .dist/study/closure152_v2_run_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_closure152_v2.json --artifacts-root .dist/study/artifacts_v2 --taxonomy open --strategy few --daily-call-budget 2000 --summary-output .dist/study/closure152_v2_run_summary.few-open.json
```

**Cost and wall-clock**:

| Condition | Calls | Wall-clock | Completed |
|---|---|---|---|
| scientific-open | 702 | 44:05 | 152/152 |
| few-open | ~230 (single-call/bug, some 503 retries) | 24:10 | 152/152 |

Zero failed bugs in either run. A handful of transient Gemini `HTTP 503`s during
few-open, all recovered on same-key retry with backoff (503/500/502 are treated
as transient server errors in `llm.py`, not key-specific — unlike 429, which
triggers failover to the next of the 7 rotating keys). Not a rate-limit issue.

**Verification**: direct file count confirmed 152/152
`classification.<tag>.json` in both prefix and postfix arms for both conditions
(608 classification files total for this run).

**Drift analysis**: corrected the analysis scope to match the established
`artifacts_v2` convention (one combined `study-drift` run over the whole root,
per-project breakdown inside the JSON's `per_project`/`per_project_kappa` keys —
not the per-project symlink-view pattern used for the earlier `artifacts_full`
runs). Re-ran `study-drift` for scientific-open and few-open against the full
`artifacts_v2/{prefix,postfix}` (all 6 projects now), overwriting
`.dist/study/reports/artifacts_v2/analysis/analysis.{scientific-open,few-open}.{json,md}`
in place (257→409 bugs, 5→6 projects). Also re-ran `study-ladder` (few-open →
scientific-open) and a direct `analysis.py` `compute_project_type_correlation`
call for the RQ1 chi-squared test, now covering all 6 projects.

**Headline finding**: RQ1's few-open chi-squared test crossed into significance
once Closure was added — χ²=49.21, dof=25, p=0.0027 (was p=0.056, borderline, at
5 projects/257 bugs). scientific-open stayed not-significant (p=0.071, down
from p=0.38). Driven by Closure both leaning harder toward Algorithm/Method
(71.1% of its prefix labels vs. the 64.5% pooled average) than average, and by
Closure roughly doubling the total sample size (257→409), which sharpens
statistical power on the same underlying gap (Chart was already the
low-Algorithm/Method outlier at 5 projects). Full per-project findings,
including Closure's dominant Scientific→Checking/Few→Algorithm-Method
disagreement pattern (75.5% prefix / 82.8% postfix, the sharpest concentration
of any project) and its lowest-of-all-6 Cohen's κ (0.367, "fair" not
"moderate"), are in
`.dist/study/reports/artifacts_v2/interesting_findings.md`.

**Reports**: `scripts/reports/generate_per_project_report.py` and
`generate_combined_report.py` both had Closure hardcoded as excluded
("no artifacts_v2 data yet") — updated both `MANIFESTS`/`PROJECT_ORDER` to
include Closure via `manifest_closure152_v2` (152 bugs), then rebuilt all 6
per-project xlsx reports and the combined workbook (409 bugs, 6 projects,
`Combined_2026-09-15.xlsx`).

**Not yet done**: the remaining 20 uncollected Closure bugs (`49`-`69` except
`63`) and the 2 quarantined ones (`1`, `143`, need a fresh fix-diff collection
attempt) would bring Closure to its full 174 and the six-project corpus to the
full 431-bug target. `zero-free` and any `-closed` taxonomy pass remain
un-run for `artifacts_v2` (same scoping decision as the other 5 projects — see
`interesting_findings.md`'s RQ section).

## 2026-09-15 (later same day) — Closure_1 re-collected and classified, reports/findings updated to 153 bugs

A teammate re-collected `Closure_1`'s postfix context (fix_diff/coverage now
present, no longer needing quarantine) and pushed it directly into
`artifacts_v2/postfix/Closure_1_postfix/` (separate from the quarantined copy
under `.dist/study/quarantine_bad_fix_diff/`), landing on `fix_jss` at commit
`13bbe6c` while the 152-bug run above was already committed locally. Pulled,
merged clean, then extended the manifest to 153 bugs
(`manifest_closure153_v2.json`) and reran `study-run` for both conditions —
`study-run`'s skip-existing behavior correctly reclassified only the one new
bug (4 LLM calls total, ~30s) and left the other 152 untouched.

Reran `study-drift` (both conditions), `study-ladder`, and the RQ1
`compute_project_type_correlation` chi-squared call against the updated
410-bug (was 409) corpus — all deltas trivial (e.g. few-open chi-squared
p=0.0027→0.0025, still significant; Closure's own κ 0.367→0.359, still the
lowest of 6 projects). Updated `MANIFESTS` in both report scripts to
`manifest_closure153_v2`/153 and rebuilt all 6 per-project xlsx + the
combined workbook (410 bugs).

**Correction while updating `interesting_findings.md`'s Closure section**:
the original write-up mis-stated the postfix strategy-disagreement
concentration as "24 of 29 (82.8%)" — the actual postfix disagreement count
was 37, not 29 (`152 - 115 match = 37`), giving 24/37 = 64.9%, not 82.8%.
Fixed in place with an inline correction note; this also walks back the
"sharpest concentration of any project" claim, since 75.5%/64.9% is
comparable to, not higher than, Lang's 79%/62%. No other numbers in that
section were affected by the error — it was isolated to that one bullet's
postfix percentage and its downstream characterization.

Remaining gap unchanged in kind, off by one bug: 21 active Closure bugs
(`49`-`69` except `63`) still uncollected; `143` still quarantined.

## 2026-09-26 — Scientific loop audit (artifacts_v2) and loop v2: probe fixes + evidence gate (code only, NOT yet run)

**Why.** Reading the `scientific-open` transcripts in `artifacts_v2` showed the loop repeating the
same probe and then concluding "out of nowhere". Replaying every pre-fix probe of all 410 bugs
through the real `execute_probe` against each bug's `context.json` gave:

| Pre-fix probe behaviour (410 bugs, 764 probes) | Count |
| --- | --- |
| Distinct `snippet` probes | 463 |
| … returned exactly the production class asked for | **36** |
| … asked for a production class, got **only its test class** (substring bug: `Dfp`→`DfpTest`) | **232** |
| … got a production + test mix | 65 |
| … errored "no snippet matches" | 130 (115 of them: class was executed per coverage but has no source in the store; 68 were the actually-modified class) |
| Duplicate probe requests (same probe + argument again) | **198 in 185 bugs (45%)** — 171 re-asked after a *successful* serve (the test class came back, the model wanted production code) |
| … followed immediately by a conclusion | **147** |
| Runs that concluded on the turn right after an error/duplicate observation | **178 / 410** |
| Runs concluding with zero probes | 37 (post-fix: 126) |

The modified class is covered (executed by the failing test) in 429/431 contexts, but its source
is in the snippet store for only ~30%: snippets are ±12-line windows around stack frames, and for
assertion failures the buggy method is never on the stack. So the loop was **starved** (it could
not read the code its hypotheses were about), **mis-served** (test classes in place of production
code), and had **no stopping criterion** ("conclude as soon as the evidence supports one type" —
the model decided, typically right after a failed probe).

Three more asymmetries against `scientific`, found in the code, not the data:
1. The `scientific` system prompt had the taxonomy only — **not** `few`'s diagnostic decision process,
   worked examples, or post-fix "the diff is the ground truth" guidance. That explains the manual
   analysis's "scientific ignored the diff" (Chart_17, Math_90) and few post-fix 11/13 vs scientific
   6/13. "Only the loop differs" was not true.
2. Nothing asked the model for the *fix*, while ODC types the nature of the fix — hence "right
   mechanism, wrong label" (Time_3, Math_104).
3. (Shared by both arms, **not changed**) the seed's `coverage_summary` is `context.coverage[:6]`
   in file order: for 294/431 contexts all six are zero-hit classes and it contains the modified class
   in only 6. ✅ **Fixed 2026-09-27** (team decision): the seed now lists the 6 classes with the most
   executed lines, dropping never-executed ones. On the v2 contexts: 0 empty summaries, and the
   modified class appears in the summary for 265/431 (was 6). This is recorded failing-test coverage
   (spectrum-style evidence), not the `classes.modified` oracle, so it is legitimate pre-fix evidence.
   It changes the `few` and `zero` prompts too, so v2 `few-open` results no longer match the current
   prompt; `zero-free` would also need a rerun if it is compared again.

**What changed (loop v2 — `agent.py`, `prompting.py`, `pipeline.py`, `batch.py`, `models.py`):**
- **Class matching:** exact FQCN → simple name → substring; a production-class argument never
  receives a test class (`_match_classes`, used by `snippet`, `coverage`, `source`).
- **Tier-2 `source` probe** (RepairAgent's read tools): `Class` (whole file, or an outline with per-method
  executed-line counts when > 150 lines), `Class#method`, `Class:START-END`; lines the failing tests
  executed are marked `*` from recorded coverage. Reads a checkout of the **buggy** version only, so no
  fix leakage. `study-run` checks out `<work_root>/source/<P>_<bug>b` once per bug (shared by both
  modes, discarded unless `--keep-work`); `record["source_probe"]` in the checkpoint says whether it
  was available. Outline parser validated on real commons-lang 3.1 `StringUtils` and Closure
  `NodeUtil` (328 declarations, 0 missed, 0 false positives).
- `list_evidence` now names the production classes the failing tests executed (by executed-line count).
- **Duplicate probes** get an explanation pointing to where the result is and what to ask instead.
- **Shared ODC guidance:** the scientific system prompt now contains `few`'s decision process, worked
  examples and post-fix diff guidance *verbatim* (helpers `_fix_diff_guidance` / `_critical_rules` /
  `_decision_process` in prompting.py). `few`/`zero` prompts verified **byte-identical** before/after
  on 18 prompt variants, so existing `few-open` results stay valid.
- **Evidence gate — when the evidence is enough** (`_evidence_gate`, harness-enforced). Each turn now
  opens with a verdict on the previous experiment (AutoSD's Conclusion step: supported / refuted /
  inconclusive) plus a verbatim `evidence_quote`, and names `leading_type` vs `rival_type` (the
  prediction must discriminate them). A conclusion is accepted only if: (a) the previous probe
  returned evidence, (b) verdict = supported, (c) the quote is found verbatim in that observation,
  (d) `predicted_fix` states the concrete change, (e) the concluded type is the leading or rival type
  of that experiment. Otherwise it is rejected (`conclude_rejected` in the transcript), costing a turn.
  Budget raised 6 → 8 turns; if it runs out the forced conclusion is flagged `needs_human_review` and
  `evidence_gate_passed=false`. Grounding: AutoSD emits `<DONE>` only after a supported hypothesis that
  "leads to a concrete program fix", and its `<DONE>` runs were measurably more precise; RepairAgent's
  ablation found that without a state machine forcing information collection the agent jumps to a fix
  without collecting any, and without memory it repeats the same commands.
  The loop-iteration ordering is still AutoSD's (H → P → E → O → C); the verdict emitted at the start of
  turn k+1 is iteration k's Conclusion.
- New result fields: `gate_rejections`, `evidence_gate_passed`, `predicted_fix`; per-turn
  `verdict`, `evidence_quote`, `quote_verified` (exogenous confirm/refute record), `leading_type`,
  `rival_type`, `gate_failure`.

**Tests:** 235 pass (+21 new in `tests/test_agent.py`); the 2 known Windows-only WSL-path tests fail
on this macOS host as expected.

**Not done:** no classification has been run with loop v2 yet (this macOS host has no Defects4J and
no API key). The next run follows the decision below.

### ⛔ DECISION (2026-09-27, binding for the next classification run): classify into `artifacts_v3`

1. **`artifacts_v2` is frozen.** Never run `study-run` against `.dist/study/artifacts_v2` again. It stays
   as the record of the pre-gate (v1) loop behind every number in `RQ_standing_assessment.md`. Rerunning
   into it would skip every bug (skip-existing), and a partial rerun would mix v1 and v2 scientific
   results under the same `classification.scientific-open.json` filename.
2. **All new classification goes into `.dist/study/artifacts_v3`**, with `--work-root .dist/study/work_v3`.
3. **Contexts are copied, not re-collected.** Nothing in `deb9f29` touched collection: every hunk of
   the `pipeline.py` diff lands in `classify_bug_context` (line 257+) or the new `prepare_source_dirs`,
   and `collect_bug_context` (lines 28-256), `defects4j.py` and `parsing.py` are untouched across all
   14 commits. The v2 `context.json` files are current and complete — the prompt changed, the evidence
   did not. Copy ONLY the `context.json` files, keeping the folder tree.
   Windows (PowerShell or cmd; robocopy exit code 1 means "files copied" and is success):
   `robocopy .dist\study\artifacts_v2 .dist\study\artifacts_v3 context.json /S`
   Linux/macOS:
   `rsync -a --include='*/' --include='context.json' --exclude='*' .dist/study/artifacts_v2/ .dist/study/artifacts_v3/`
   Do not copy any `classification.*`, `report.*`, `prompt.*` or `checkpoint.*` file into v3.
4. **Run BOTH conditions, `few-open` and `scientific-open`, fresh in v3**, with the same provider and
   model, at the same time. Do not reuse the v2 `few-open` results as the baseline: the model is a
   rolling `-preview` alias, so a baseline months older than the treatment is confounded by model drift.
5. **The classify machine SHOULD have Defects4J working** (`/doctor` in the REPL) — it is not a
   requirement, and classification is still an API-key-only role. The loop checks out each bug's
   buggy version for the `source` probe; that `defects4j checkout` is the only Defects4J call in the
   whole classification path (**no compile, no test run, no coverage** — those live only in
   `collect_bug_context`, which classification never calls). Without Defects4J nothing fails: the
   checkout is skipped, `source` answers `"source unavailable"`, and the loop falls back to the tier-1
   probes exactly as the v1 loop did. After every scientific run, check the checkpoint for
   `"source_probe"`. `false` means **that bug ran without the new evidence source**, not that it
   failed — rerunning it is a quality decision (you want the treatment the v3 design is testing),
   not error recovery.
6. **Pilot first on the 13 manual-analysis bugs** (`manifest_alvee13.json` is exactly that set), both
   conditions:
   `python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_alvee13.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy scientific --daily-call-budget 2000 --prompt-output --summary-output .dist/study/v3_alvee13_summary.scientific-open.json`
   `python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_alvee13.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy few --daily-call-budget 2000 --prompt-output --summary-output .dist/study/v3_alvee13_summary.few-open.json`
   Before scaling up, read the pilot transcripts and record in this log: gate rejections per bug, the
   share of forced conclusions, `source_probe` per bug, calls per bug, and the labels against the
   manual ground truth in `analysis_v2/manual_analysis/shortlist.csv`.
7. **Then the full 410 bugs**, the same two commands per project manifest: `manifest_chart26.json`,
   `manifest_closure153_v2.json`, `manifest_lang61.json`, `manifest_math106.json`,
   `manifest_mockito38.json`, `manifest_time26.json`. Always pass `--summary-output` with a
   project-and-condition name (`summary.json` is not condition-tagged and would be overwritten).
   Budget: scientific now uses up to 8 calls per bug per mode.
8. **The seed coverage-summary fix IS part of v3** (adopted 2026-09-27, in `prompting._context_payload`).
   It needs no re-collection: the full coverage is already in every `context.json`; only the prompt
   changes. Both v3 conditions run with it, which is one more reason rule 4 reruns `few-open`.
9. Every v3 run gets its own section in this log (commands, model, result matrix).

**Confound to disclose.** `source` gives the loop evidence `few` never sees. That is the treatment
(an agent that can go and read the code, against a single call that cannot), but a reviewer will
ask; the control is a `few` arm given the source of the executed methods.

## 2026-10-04 — Taxonomy definitions and examples are now IBM ODC v5.2 verbatim (code only, no run)

**Why.** `taxonomy_markdown` prints each type's `summary` (as "Definition") and `examples` from
`odc.py::ODC_TYPES` into every `few` and `scientific` prompt. Those two fields were a paraphrase,
written 2026-04-13 (`c1f24c0`, with Codex) and rewritten 2026-04-21 (`f79c7b2`, "as per odc v5.2"),
before the IBM text was added to the repo as `docs/odc_doc.md` (2026-04-23, `a4dfa28`). Nothing ever
compared them. Against IBM ODC v5.2 §4.2.1 the paraphrase had:
- 4 examples missing: Assignment/Initialization #3 (resetting a variable's value), Algorithm/Method #4
  (method not made public in a class specification), Relationship #2 (inheritance relationship between
  two classes missing or wrong) and Relationship #3 (wrong limit on objects instantiated from a class).
- 1 invented example: Relationship's "A fix corrected the association constraints ..." is not IBM.
- Definition drift: Algorithm/Method and Function/Class/Object each lost their second sentence;
  Interface/O-O Messages dropped "macros" and "call statements" and added "messages"; Relationship
  added "cross-cutting".

**What changed.**
- `odc.py`: `summary` and `examples` for all 7 types are now IBM's text word for word, examples
  numbered `(1) ... (2) ...`. Interface/O-O Messages is written by IBM as two numbered lists; it is
  joined into one sentence with IBM's words unchanged. `indicators` and `distinguish_from` (rendered as
  "When to choose" / "When NOT to choose") are our own guidance and were not changed.
- `tests/test_odc.py::IbmDefinitionTests` parses `docs/odc_doc.md` §4.2.1 and fails if any definition
  or example in `ODC_TYPES` differs from it. Checked by deliberately changing one definition and one
  example: each made the test fail and named the type.

**Effect.** One more prompt change in v3 that v2 does not have, for `few` and `scientific` (not
`zero`). Like the seed `coverage_summary` fix, it is a reason v3 reruns `few-open` instead of reusing
v2. Tests: 239 pass (the 2 known Windows-only WSL tests fail on Linux).

## 2026-10-05 — Prompt `v3-2026-10-05`: real worked examples, IBM-only taxonomy, pre-July guidance removed (code only; pilot pending)

**Decided by the user on 2026-10-05**, decisions 1–10 in `docs/prompt_review_v3.md` (the full
rationale, every line's source, and the conflict test against the worked examples). The worked
examples themselves were approved one by one: `docs/worked_examples_draft.md`.

**What changed** (`few` and `scientific`, both evidence modes; `zero` untouched):
1. The 5 invented worked examples were replaced by 7 real Coimbra bugs, one per type
   (`prompting._WORKED_EXAMPLES`), in `<worked_examples>` / `<example>` tags, still the last block.
2. The taxonomy shows IBM ODC v5.2's Definition and Examples only, in `<odc_taxonomy>` tags. Our April
   2026 `indicators` / `distinguish_from` ("When to choose / When NOT to choose") are no longer
   rendered (the fields stay in `odc.py`).
3. The Classification Decision Process (7 ranked diagnostic questions) was removed.
4. Post-fix guidance: the 7 "If the diff … → type" lines were removed; IBM §4.2's rule ("the actual
   correction that was made") was added; the "GROUND TRUTH" line stays.
5. CRITICAL RULES keeps one bullet: no benchmark familiarity / project reputation / hidden fix knowledge.
6. The pre-fix task line is now shared by `few` and `scientific` (it used to exist only in `few`) and
   reads "exactly one type from the taxonomy below" (correct in open mode) plus the IBM rule.
7. User message (`few`): the FCO line and the decision-process reference were removed. The first line
   "Classify this bug into one ODC defect type." became "… exactly one type from the taxonomy." — applied
   by Claude for the same reason as 6 (open mode allows Other), not a separately approved decision.
8. Other: only the dangling reference to "the 7 diagnostic questions" was removed; "LAST RESORT" stays.
9. Every `few` / `scientific` classification now records `prompt_version: "v3-2026-10-05"`
   (`prompting.PROMPT_VERSION`). `zero` results and all older artifacts have none.

**Tests.** 244 pass; the 2 known Windows-only WSL tests fail on Linux. New tests: 7 worked examples in
the decided order, one per type, none for Other; the same block in both modes; no reference to the
worked examples outside their block; IBM-only taxonomy; removed guidance cannot return; the shared task
line; `prompt_version`. Checked by sabotage (swapping an example's type, re-adding "Do NOT default to"):
each made a test fail.

**Rollback.** `git apply -R docs/patches/prompt_v3-2026-10-05.patch` reverts the code and tests of this
change only (verified on a copy: restores the pre-v3 code, 239 pass; yesterday's IBM-verbatim taxonomy
text stays). The docs stay as the record.

**Effects to watch.** FCO may be chosen more often (the "Do NOT default" rule is gone; v2's low FCO rate
cannot show the rule was unnecessary). The system prompt is about 3,300 tokens longer. v3 differs from
v2 in several prompt changes at once (plus loop v2), so differences are not attributable change by change.

### Runbook: the v3 pilot (13 bugs) — written for the session that runs it

Run from the repo root on this Linux machine. Do not change code or prompts; if something fails, stop
and report.

1. **Setup.**
   - `source .venv/bin/activate && pip install -e .` (the package was not installed; without it, prefix
     commands with `PYTHONPATH=.`).
   - Optional, for the scientific `source` probe: `export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64 && export PATH=$JAVA_HOME/bin:$PATH`
     (`.env` already has `DEFECTS4J_CMD=perl /home/ay4n/Thesis/defects4j/framework/bin/defects4j`).
   - `.env`: `DEFAULT_LLM_PROVIDER=gemini`, `GEMINI_MODEL=gemini-3.1-flash-lite-preview` (the v2 model).
     Use the same provider and model for both conditions and record them in the run section.
2. **Pre-flight checks** (all must hold):
   - `python -c "from d4j_odc_pipeline.prompting import PROMPT_VERSION; print(PROMPT_VERSION)"` prints `v3-2026-10-05`.
   - `python -m pytest -q` → 244 passed, 2 failed (the two `test_defects4j.py` WSL tests).
   - `find .dist/study/artifacts_v3 -type f ! -name context.json | head` prints nothing (no old results in v3).
2b. **One-call smoke test** (every unit test mocks the LLM; this checks a real reply parses with the
   longer prompt). Writes outside `artifacts_v3`:
   `python -m d4j_odc_pipeline classify --context .dist/study/artifacts_v3/prefix/Chart_9_prefix/context.json --output .dist/smoke_v3/classification.json --report .dist/smoke_v3/report.md --prompt-output .dist/smoke_v3/prompt.json --taxonomy open --strategy few`
   Then `python -c "import json; d=json.load(open('.dist/smoke_v3/classification.json')); print(d['odc_type'], d['prompt_version'])"`
   must print a type and `v3-2026-10-05`. Open `.dist/smoke_v3/prompt.json` once and confirm the system
   prompt ends with the `<worked_examples>` block. Then delete `.dist/smoke_v3/`. If it fails, stop and report.
3. **Run** (budgets sized to this run: scientific ≤ 13 bugs × 2 modes × 8 calls = 208; few = 26):
   `python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_alvee13.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy scientific --daily-call-budget 250 --prompt-output --summary-output .dist/study/v3_alvee13_summary.scientific-open.json`
   `python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_alvee13.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy few --daily-call-budget 40 --prompt-output --summary-output .dist/study/v3_alvee13_summary.few-open.json`
   Keep each command on one line. If a run stops on the budget or a rate limit, rerun the same command:
   it resumes and skips finished bugs.
4. **Collect the results** against the manual ground truth and the v2 labels (both are columns of
   `analysis_v2/manual_analysis/shortlist.csv`: `manual_ground_truth`, and v2's `sci_prefix`,
   `sci_postfix`, `few_prefix`, `few_postfix`):
   ```python
   import csv, json, pathlib
   root = pathlib.Path(".dist/study/artifacts_v3")
   rows = list(csv.DictReader(open("analysis_v2/manual_analysis/shortlist.csv")))
   cols = [("sci", "scientific-open"), ("few", "few-open")]
   score = {f"{s}_{m}": [0, 0] for s, _ in cols for m in ("prefix", "postfix")}
   for r in rows:
       out = [r["bug_id"], "truth=" + r["manual_ground_truth"]]
       for s, tag in cols:
           for m in ("prefix", "postfix"):
               f = root / m / f"{r['bug_id']}_{m}" / f"classification.{tag}.json"
               d = json.loads(f.read_text()) if f.exists() else {}
               v3, v2 = d.get("odc_type", "MISSING"), r[f"{s}_{m}"]
               score[f"{s}_{m}"][0] += v3 == r["manual_ground_truth"]
               score[f"{s}_{m}"][1] += v2 == r["manual_ground_truth"]
               extra = f" gate={d.get('evidence_gate_passed')} rej={d.get('gate_rejections')} end={d.get('termination_reason')} calls={d.get('llm_calls_used')}" if s == "sci" else ""
               out.append(f"{s}_{m}: v3={v3} v2={v2} pv={d.get('prompt_version')}{extra}")
       print(" | ".join(out))
   print({k: f"v3 {a}/13 vs v2 {b}/13" for k, (a, b) in score.items()})
   ```
   Every new file must show `pv=v3-2026-10-05`. Also check `"source_probe"` per bug in
   `.dist/study/artifacts_v3/checkpoint.pairs.scientific-open.json` (`false` = ran without the source probe).
5. **Record** a new section in this log: date, commands, provider/model, the per-bug table, the four
   scores against the manual ground truth, forced conclusions, gate rejections, calls per bug,
   `source_probe`, and any Other. The v2 scores on these 13 (scientific pre-fix 6/13, few pre-fix 4/13,
   scientific post-fix 6/13, few post-fix 11/13) are context only, NOT a test of the prompt: between v2
   and v3 the loop (gate, `source` probe), the taxonomy text, the seed coverage fix and possibly the
   rolling `-preview` model changed too, and rolling back the prompt restores none of them. n = 13, one
   rater, bugs chosen to show failure modes: report it as a signal, not accuracy.
5b. **Optional control run (only if the user asked for it):** the same 13 bugs with the pre-v3 prompt,
   same day, same model, so the prompt's own effect is visible.
   `git apply -R docs/patches/prompt_v3-2026-10-05.patch`, then copy the 13 bugs' folders (context.json
   only) from `artifacts_v3/{prefix,postfix}/` into `.dist/study/artifacts_v3_ctrl/` (same tree), run the
   two step-3 commands with `--artifacts-root .dist/study/artifacts_v3_ctrl --work-root .dist/study/work_v3_ctrl`
   and summary names `v3ctrl_alvee13_summary.<tag>.json`, then `git apply docs/patches/prompt_v3-2026-10-05.patch`
   and confirm `PROMPT_VERSION` prints `v3-2026-10-05` again and `python -m pytest -q` gives 244 passed.
   Control files have no `prompt_version` field, which marks them. Point the step-4 snippet at
   `artifacts_v3_ctrl` to score them.
6. **Stop there.** Whether to run the full 410 bugs or roll back is the user's decision, made on the
   pilot together with the types those 13 bugs cover. The order check (2–3 worked-example orders,
   research doc Q6.1 decision 7) is not part of this pilot and needs its own setup.


## 2026-10-05 — v3 pilot (13 bugs, `manifest_alvee13.json`), prompt `v3-2026-10-05`

Run by a Sonnet session following "Runbook: the v3 pilot". No code or prompt changes. Not committed.

**Environment.** Linux, git `9c985ab`, provider `gemini`, model `gemini-3.1-flash-lite-preview` (same for both conditions), 31 `GEMINI_API_KEYS`, `JAVA_HOME=java-11` so the `source` probe could check out the buggy version. Pre-flight: `PROMPT_VERSION` = `v3-2026-10-05`; tests 244 passed + the 2 known WSL failures; `artifacts_v3` held only `context.json`. One-call smoke test (Chart_9, few-open) parsed (`Algorithm/Method`, `v3-2026-10-05`) and the system prompt ends with `<worked_examples>`; `.dist/smoke_v3/` deleted.

**Commands** (one line each, run one after the other in a single `sh -c 'A; B'`, never in parallel):
```
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_alvee13.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy scientific --daily-call-budget 250 --prompt-output --summary-output .dist/study/v3_alvee13_summary.scientific-open.json
python -m d4j_odc_pipeline study-run --manifest .dist/study/manifest_alvee13.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy few --daily-call-budget 40 --prompt-output --summary-output .dist/study/v3_alvee13_summary.few-open.json
```
Scientific ran 21:05–21:14 UTC (86 LLM calls), few-open started 21:14:25. Math_23 post-fix failed in the first scientific pass: HTTP 429 on all 31 keys, then 5 same-key backoff retries (2.5 s to 32.6 s) also 429, so the entry was skipped. After few-open finished I reran the identical scientific command alone; it resumed, skipped the 25 finished files, and Math_23 post-fix completed with no 429. That rerun overwrote `v3_alvee13_summary.scientific-open.json` (it now describes only the retry: "Paired compare 1"). The 26 classification files are intact. Total 429 responses in the first pass: ~119 log lines. The 429 response body is not logged, so which limit was hit (per-minute tokens, per-minute requests, per-day, or preview-model load) is **unknown**. A tiny test request to two keys returned 200, so those keys were not out of daily quota.

**Results against manual ground truth** (every file shows `prompt_version = v3-2026-10-05`; all 4 conditions complete, 13/13):

| bug | truth | sci pre | sci post | few pre | few post | sci calls pre/post | gate |
|---|---|---|---|---|---|---|---|
| Chart_9 | Checking | Algorithm/Method | Checking | Algorithm/Method | Checking | 2 / 8 | post forced |
| Lang_40 | Algorithm/Method | Algorithm/Method | Algorithm/Method | Algorithm/Method | Algorithm/Method | 2 / 2 | ok |
| Chart_17 | Algorithm/Method | Checking | Algorithm/Method | Checking | Algorithm/Method | 2 / 2 | ok |
| Math_90 | Interface/O-O Messages | Checking | Interface/O-O Messages | Checking | Interface/O-O Messages | 2 / 2 | ok |
| Math_23 | Algorithm/Method | Algorithm/Method | Algorithm/Method | Algorithm/Method | Algorithm/Method | 3 / 3 | ok |
| Math_17 | Checking | Algorithm/Method | Algorithm/Method | Algorithm/Method | Algorithm/Method | 3 / 2 | ok |
| Time_3 | Checking | Checking | Checking | Algorithm/Method | Checking | 3 / 8 | post forced |
| Chart_11 | Assignment/Initialization | Algorithm/Method | Assignment/Initialization | Algorithm/Method | Assignment/Initialization | 3 / 3 | ok |
| Time_27 | Checking | Algorithm/Method | Algorithm/Method | Algorithm/Method | Algorithm/Method | 4 / 8 | post forced |
| Lang_20 | Assignment/Initialization | Checking | Algorithm/Method | Checking | Algorithm/Method | 2 / 2 | ok |
| Math_104 | Assignment/Initialization | Assignment/Initialization | Assignment/Initialization | Algorithm/Method | Assignment/Initialization | 3 / 8 | post forced |
| Mockito_26 | Assignment/Initialization | Assignment/Initialization | Assignment/Initialization | Assignment/Initialization | Assignment/Initialization | 2 / 2 | ok |
| Chart_7 | Assignment/Initialization | Algorithm/Method | Algorithm/Method | Algorithm/Method | Assignment/Initialization | 4 / 3 | pre: 1 rejection |

**Scores (v3 vs v2, out of 13):** scientific pre-fix 5 vs 6; scientific post-fix 9 vs 6; few pre-fix 3 vs 4; few post-fix 10 vs 11.

**Loop facts.**
- Forced conclusions (`forced_max_turns`, 8 calls, 6 gate rejections, `evidence_gate_passed=False`): 4, all scientific post-fix: Chart_9, Time_3, Time_27, Math_104. Three of the four (Chart_9, Time_3, Math_104) were still correct on the forced answer; Time_27 was wrong.
- Other gate rejections: Chart_7 pre-fix, 1. Every other scientific run concluded in 2–4 calls with 0 rejections.
- `source` probe: used 35 times across the 26 scientific runs, never answered "unavailable" (one `full_stack_trace`, one `list_evidence`). The checkpoint has no `source_probe` key; the evidence is each artifact's `turns[].probe`.
- No "Other" label anywhere in the 52 results.

**Reading.** n = 13, one rater, bugs picked to show failure modes: a signal, not accuracy. v2 vs v3 is NOT a test of the prompt (loop gate, `source` probe, taxonomy text, seed coverage fix and the rolling `-preview` model all changed too). Pre-fix is flat to slightly lower (5 vs 6, 3 vs 4), post-fix scientific is up (9 vs 6), post-fix few is flat (10 vs 11). The pre-fix misses cluster on Checking→Algorithm/Method (Chart_9, Math_17, Time_27 and Time_3 few) and Assignment/Initialization→Algorithm/Method or Checking (Chart_11, Lang_20, Chart_7 sci pre). The decision on running the 410 bugs or rolling back is the user's. The optional control run (5b) was not requested and was not done.

## 2026-10-06/07 — Full v3 run started (Chart, scientific-open), stopped at 23/52; 15 new files invalid; 429 logging added

**Plan (user, 2026-10-06).** Full v3 run one project at a time, smallest first (Chart 26, Time 26, Mockito 38, Lang 61, Math 106, Closure 174), scientific-open first. Chart first.

**Command.** `study-run --manifest .dist/study/manifest_chart26.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy scientific --daily-call-budget 450 --prompt-output --summary-output .dist/study/v3_chart26_summary.scientific-open.json`, log `.dist/study/v3_chart26_scientific-open.log`. Ran 17:20–17:36 UTC, stopped by the user with Ctrl+C (graceful) after 12/26 entries.

**The 15 Chart files written on 2026-10-06 are invalid and must be redone.** Only `JAVA_HOME` was set to java-11; `java` on PATH was still 21, and Defects4J checks PATH ("Java 11 is required!", exit 255). So every `source` probe in those 15 runs answered "unavailable"; the 8 pilot files (2026-10-04) are fine. Fix: also `export PATH=$JAVA_HOME/bin:$PATH` (checked 2026-10-07: `defects4j checkout -p Chart -v 1b` then succeeds). To redo them: remove the 15 files (`classification`/`report`/`prompt.scientific-open.*` with `created_at` 2026-10-06: Chart_1, 2, 4, 5, 6, 10 both modes, Chart_3, 8 postfix, Chart_12 prefix) AND `checkpoint.pairs.scientific-open.json` — the checkpoint lists Chart_1, 2, 4, 5, 6, 10 as complete and skips them even when their files are gone; the file-existence skip still protects the valid files. `work_v3/source/` is empty, so no stale checkout blocks a new one.

**429s.** 14 bursts in 16 minutes. 11 recovered on a later key (after 1 to 16 failed keys); 3 failed on all 31 keys plus 5 backoff retries, and the entry was skipped. The 429 body was not logged, so the exceeded limit is unknown. On 2026-10-07 07:20 UTC all 31 keys returned 200 to a tiny request, but that was after the Pacific-midnight daily reset, so it says nothing about the day of the run. The pattern (1 to 16 keys failing, then one working) fits both a per-minute limit and some keys being out of daily quota. Open question: on 429 the failover sends the same ~15k-token request to the next key at once, up to 31 times in a few seconds; if the keys share one quota pool, that burst feeds the limit.

**Token measurement** (Gemini `countTokens`, model `gemini-3.1-flash-lite-preview`; countTokens gave the same number with and without the response schema, but it may ignore `generationConfig` — the first real `usageMetadata` line will show):
- scientific first call, Chart_1 prefix: 14,033 tokens = system 5,515 + evidence 8,520. few-open, Chart_9 prefix: 13,706.
- Chars per token: ~4.2 for the English system prompt, ~3.1 for the JSON/Java evidence.
- Whole scientific run, rebuilt from the 26 valid pilot artifacts (the 15 invalid Chart runs left out; every call resends the whole conversation; observation sizes from `turns[].observation_chars`, assistant turns estimated): calls mean 3.3, p50 3, p90 8; first call mean 12.9k; largest call mean 15.3k, max 24k; input tokens per run mean 51k, p50 40k, p90 130k, max 176k.
- Rate during the run: 5.8 calls/min, so about 80k–90k input tokens/min in total. Spread over 31 keys that is ~0.2 calls/min and ~3k tokens/min per key. These are usage numbers; the limits themselves are not measured (AI Studio's rate-limit page or a real 429 body would give them).
- Full v3 (431 bugs × prefix/postfix = 862 runs per condition): scientific-open ~2,850 calls / ~44M input tokens; few-open ~860 calls / ~12M.

**Code change (not committed).** `llm.py` now writes every HTTP error, with its full body, to `.dist/study/llm_http_errors.jsonl` (gitignored), and prints the quota id, quota value and `retryDelay` in the console warning. Gemini `usageMetadata` is now written to `.dist/study/token_usage_log.jsonl` per call. Keys appear only as an 8-character sha256 prefix. `tests/conftest.py` keeps tests out of both logs. Tests: 246 passed + the 2 known WSL failures. Retry behaviour is unchanged; Gemini sends its wait in the body (`RetryInfo.retryDelay`), not in a `Retry-After` header, so the current 2–32 s backoff ignores it.

## 2026-10-07 — v3 pilot rerun on `gemini-3.1-flash-lite` (stable, not preview)

**Decisions (user, 2026-10-07).** Keep the `source` probe on. Switch the model to `gemini-3.1-flash-lite`; `.env` `DEFAULT_LLM_MODEL` and `GEMINI_MODEL` changed from the `-preview` name. Rate limits from the user's AI Studio page, per key (31 keys, separate projects and accounts): 15 RPM, 250K TPM, 500 RPD.

**Preview-model results moved, not deleted.** Every non-`context.json` file in `artifacts_v3` (41 scientific + 26 few classifications with their prompts and reports, both checkpoints, `runs.jsonl`; 207 files) moved to `.dist/study/artifacts_v3_preview/`, same layout. This includes the 15 invalid Chart files from 2026-10-06. `artifacts_v3` now holds only the new model, under plain filenames.

**Commands.** As in the 2026-10-05 pilot, with `--summary-output .dist/study/v3ga_alvee13_summary.<tag>.json`, budgets 220 (scientific) and 30 (few), `JAVA_HOME` java-11 AND `PATH=$JAVA_HOME/bin:$PATH`. Two scientific entries failed on all keys (Math_104 prefix, Math_23 postfix); two reruns of the same command finished them (`…summary.scientific-open.retry.json`, `…retry2.json`). Git `9c985ab` + the uncommitted logging change.

**Results** (manual ground truth from the 2026-10-05 table; * = correct):

| bug | truth | sci pre | sci post | few pre | few post | sci calls pre/post |
|---|---|---|---|---|---|---|
| Chart_9 | Checking | Checking* | Checking* | Checking* | Checking* | 2 / 8 |
| Lang_40 | Algorithm/Method | Alg* | Alg* | Alg* | Alg* | 2 / 2 |
| Chart_17 | Algorithm/Method | Checking | Alg* | Checking | Alg* | 2 / 2 |
| Math_90 | Interface/O-O Messages | Checking | Alg | Checking | Alg | 2 / 2 |
| Math_23 | Algorithm/Method | Alg* | Alg* | Alg* | Alg* | 3 / 8 |
| Math_17 | Checking | Alg | Alg | Alg | Alg | 7 / 2 |
| Time_3 | Checking | Alg | Checking* | Alg | Checking* | 8 / 3 |
| Chart_11 | Assignment/Initialization | Alg | Alg | Alg | Asg* | 3 / 3 |
| Time_27 | Checking | Checking* | Alg | Alg | Alg | 4 / 8 |
| Lang_20 | Assignment/Initialization | Checking | Alg | Checking | Alg | 2 / 2 |
| Math_104 | Assignment/Initialization | Asg* | Asg* | Alg | Asg* | 3 / 6 |
| Mockito_26 | Assignment/Initialization | Asg* | Asg* | Asg* | Asg* | 2 / 2 |
| Chart_7 | Assignment/Initialization | Alg | Asg* | Alg | Asg* | 4 / 5 |

**Scores out of 13 (stable / preview / v2):** scientific pre-fix 6 / 5 / 6; scientific post-fix 8 / 9 / 6; few pre-fix 4 / 3 / 4; few post-fix 9 / 10 / 11. Same picture as the preview pilot; n = 13, one rater, a signal not accuracy.

**Loop.** 4 forced conclusions (Chart_9 post, Math_23 post, Time_3 pre, Time_27 post); 33 gate rejections in total; `source` probe used 38 times, never "unavailable"; no "Other" label in 52 results.

**Tokens (real `usageMetadata`, 127 calls incl. retries).** Prompt tokens per call mean 15.5k, p90 22.4k, max 29.4k; output mean 486; 1.96M prompt tokens in total. Peak rate ~19 calls/min and ~280K tokens/min across 31 keys, i.e. ~0.6 RPM and ~9K TPM per key — about 4% of each key's limit.

**429/503 bodies (first ones ever captured).** 111 × 429 with body `{"code": 429, "message": "Resource has been exhausted (e.g. check quota).", "status": "RESOURCE_EXHAUSTED"}` — no `QuotaFailure` details, no `RetryInfo`, no `Retry-After` header — and 7 × 503 "This model is currently experiencing high demand". A project-quota 429 names the quota; this one does not. With per-key use at ~4% of every limit, the reading is server-side load on Google's side, not our quota. Shortening the prompt would not fix it. Not changed: the 2–32 s backoff when all keys fail.

## 2026-10-07 — Evidence gate, Fix 1: quote matching ignores layout (code only, not yet run)

**Finding** (the 26 scientific pilot runs of the stable-model rerun). All 37 gate rejections were rule (c), "quote not found verbatim"; they changed 0 final labels (in all 9 runs with rejections the first rejected type equals the final type) and cost 37 calls. Causes: 26 are post-fix runs quoting the fix diff from the first message, while the gate searches only the last probe's output; the rest are pre-fix, where some are layout (a statement the source splits over two lines, quoted as one line, e.g. Chart_7 pre: `...getStart()` / `*   287: .getTime();` quoted as `...getStart().getTime();`), and Time_3 pre quoted an earlier probe after the last probe returned only an outline. Separately: the model never answered `refuted` (70 `supported`, 27 `none`).

**Change (user decision, 2026-10-07).** `agent.py::_quote_found` now removes the `_render_lines` prefixes (`*   286: `) and all whitespace from both the quote and the observation before matching. The characters must still match exactly. Nothing else in the gate changed. Tests: 4 new in `tests/test_agent.py::QuoteMatchingTests`; 250 passed + the 2 known WSL failures.

**Replay** on the 37 rejected pilot quotes (against the stored observations, which are cut at 2000 chars, so this is a lower bound): 8 would now be accepted (Chart_7 pre and post, Math_17 pre, Time_27 pre).

**Still open:** Fix 2 (post-fix: accept quotes from the fix diff) and the "quote from an earlier probe" case. The scientific pilot is rerun after these decisions.

## 2026-10-07 — Prompt `v3.1-2026-10-07`: evidence gate reads outlines as their class, observations numbered, backtracking (`evidence_from`)

**Why** (the 37 rejections of the stable-model pilot, checked against fresh checkouts of the 7 affected bugs): every rejected quote was real code. 15 were in the code lines the last probe returned and failed only on layout (Fix 1, logged above); 17 were in the class whose **outline** the last probe returned — the probe examined the whole class but sent only method signatures, and the gate compared the quote with the outline text; 5 (Time_3 pre, turns 4–8) quoted the class of an EARLIER probe after the model moved its hypothesis to `BasicChronology`, got only an outline, and then fell back to the earlier `MutableDateTime` evidence while calling the new probe "supported" — the loop had no way to go back. 0 quotes were invented. The earlier explanations in this log of post-fix rejections as "quoting the diff" were incomplete: the quoted text is also in the buggy class; the outline was the cause.

**Change (user decision, 2026-10-07).** `agent.py`:
- An outline observation counts as its whole class: when the quote is not in what was sent, the gate searches the full buggy source file of the outlined class. Each turn records `quote_matched` = `observation` / `class_file` / null.
- Observations are numbered in the message to the model: `Observation #2 (probe 'source', argument 'MutableDateTime:763-765'):`; the transcript records `observation_number`.
- New turn-schema field `evidence_from` (integer or null): the observation a conclusion rests on; null = the latest that returned evidence (today's rule). An EARLIER observation k is accepted only if it returned evidence, the model's first verdict on it was `supported`, the quote is in it, the concluded type was under test in it, and the verdict on the latest observation is `refuted` or `inconclusive`. Recorded per conclusion turn as `evidence_from`.
- Rejection messages name the observation (`observation #3 (source org.Foo, an outline)`) and the way back (`set evidence_from ... give observation #3 a verdict of refuted or inconclusive`).
- Scientific system prompt, gate block a–d → a–e (approved wording): a. rest on one experiment, default the latest, `evidence_from` for an earlier one; b. supported + verbatim quote, "if it returned an outline of a class, you may quote any line of that class"; c./d. unchanged; e. backtracking requires the latest judged refuted or inconclusive. Schema list in the prompt gains `evidence_from?`.

`PROMPT_VERSION` → `v3.1-2026-10-07`. The few/zero prompts are byte-identical (66 prompt variants fingerprinted before and after). Tests: 6 new in `tests/test_agent.py::OutlineAndBacktrackingGateTests`; 256 passed + the 2 known WSL failures. Rollback: `git apply -R docs/patches/prompt_v3.1-2026-10-07.patch` (also reverts Fix 1, which is in the same uncommitted diff).

## 2026-10-07 — v3.1 scientific pilot rerun (13 bugs, `gemini-3.1-flash-lite`)

**Command.** As the 2026-10-07 stable-model rerun, scientific only, budget 220, `--summary-output .dist/study/v31_alvee13_summary.scientific-open.json`, log `v31_alvee13_scientific-open.log`; Java 11 on PATH. Math_104 post failed on all keys (87 × 429/503 log lines in the run) and was finished by one rerun (`…summary.scientific-open.retry.json`). All 26 files carry `prompt_version = v3.1-2026-10-07`. Baseline = the v3 stable-model results moved to `.dist/study/artifacts_v3_gatefix0/` (same model, same few-open, gate before Fix 1 / v3.1).

| | v3 (gatefix0) | v3.1 |
|---|---|---|
| LLM calls, pre-fix / post-fix | 44 / 53 | 35 / 33 |
| gate rejections | 33 | 4 |
| forced conclusions | 4 | 0 |
| correct vs manual labels, pre-fix / post-fix (of 13) | 6 / 8 | 4 / 8 |
| probes in total / runs with exactly 1 probe | 38 / 15 | 38 / 16 |
| final quote matched in the class file (outline expansion) | — | 1 (Math_104 post) |
| backtracking (`evidence_from` earlier than the latest) | — | 0 |
| verdict `refuted` | 0 | 0 |

- The 4 remaining rejections are substantive: Lang_20 post (concluded before any probe; then no `predicted_fix`), Mockito_26 post (no `predicted_fix`), Time_3 post (quote not in the outlined `MutableDateTime`; passed on the next turn).
- Previously forced runs: Chart_9 post 8→2 calls, Math_23 post 8→3, Time_27 post 8→2, Time_3 pre 8→3; labels unchanged.
- Label changes: Chart_9 pre Checking→Algorithm/Method and Time_27 pre Checking→Algorithm/Method (both now differ from the manual label), Math_90 post Algorithm/Method→Checking (manual: Interface). Neither pre-fix change involves the gate: Chart_9 pre had 0 rejections in both runs and ran the same single probe (`TimeSeries#createCopy`) but wrote a different fix; Time_27 pre took a different probe path. Whether this is the prompt wording or run-to-run variation cannot be told from one run each; no same-model repeat exists yet.

## 2026-10-07 — v3.1 scientific pilot repeated (run-to-run variation check)

**Command.** The same v3.1 scientific pilot again into a separate root, `.dist/study/artifacts_v3_repeat1/` (only the 13 bugs' `context.json` copied in), `--summary-output .dist/study/v31_repeat1_summary.scientific-open.json`, log `v31_repeat1_scientific-open.log`; one entry failed on all keys (77 × 429/503 lines) and was finished by one rerun (`…retry.json`). Real API calls were made (token log grew).

**Result: the two runs are identical.** All 26 runs: same label, same number of calls, and the same text in every turn (hypothesis, prediction, quote) and in the final raw response. At `temperature = 0` this model (`gemini-3.1-flash-lite`) answered deterministically here: run-to-run variation 0/26.

**Consequences.**
- The v3 → v3.1 label changes (Chart_9 pre and Time_27 pre Checking → Algorithm/Method; Math_90 post Algorithm/Method → Checking) are NOT noise. The only input difference is the v3.1 scientific prompt text (gate block a–e, schema list) and the numbered observation headers, so these flips are caused by that wording. 3 of 26 labels moved on a wording change that did not touch the ODC guidance.
- A same-strategy run-to-run agreement measured at temperature 0 on this model would be ~100% and says nothing about stability. The RQ3 ceiling defined in `69c4371` ("same-strategy run-to-run agreement") needs revisiting before it is reported for v3.

**Fix vs label (2026-10-07).** Reading each v3.1 `predicted_fix` against the real patch: pre-fix, 8/13 fixes are right in substance, but 5 of those 8 carry a label different from the manual one; post-fix, all 13 fixes are right and 5 labels still differ. 9 of the 10 right-fix-wrong-label cases are labelled Algorithm/Method. Table, judgment rules and caveats: `docs/fix_vs_label_v31_pilot.md`.

## 2026-10-07 — Full v3.1 run, project 1: Chart (26 bugs), scientific-open + few-open

**Commands** (`JAVA_HOME` java-11 and `PATH=$JAVA_HOME/bin:$PATH`, model `gemini-3.1-flash-lite`, git `9c985ab` + uncommitted v3.1 changes): `study-run --manifest .dist/study/manifest_chart26.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy scientific --daily-call-budget 360 --prompt-output --summary-output .dist/study/v31_chart26_summary.scientific-open.json`, then the same with `--strategy few --daily-call-budget 50` and `…few-open.json`. Scientific 13:30–13:59 UTC (139 calls), few 13:59–14:10 UTC (44 calls). 3 entries failed on all keys during 429 bursts (scientific Chart_1 pre and Chart_13 pre, few Chart_22 post) and were finished by one rerun of each command (`…retry.json` summaries). The 4 pilot bugs (Chart_7, 9, 11, 17) were skipped as existing; their few-open files carry `prompt_version v3-2026-10-05` (few text identical to v3.1).

**Result: 52/52 scientific-open, 52/52 few-open.** Scientific: 161 calls (3.1 per run), 21 gate rejections, 0 forced, `source` never unavailable, 5 conclusions quoted from an outline's class file, 0 backtracking. Labels — scientific: Algorithm/Method 26, Checking 19, Assignment/Initialization 7; few: Checking 24, Algorithm/Method 18, Assignment/Initialization 6, Interface/O-O Messages 3, Relationship 1. Scientific and few agree on 41/52.

**429 bursts and speed** (`llm_http_errors.jsonl`, first 17 min of the scientific pass): 3 bursts of 1.7–2.5 min (8, 18, 54 errors) across all 31 keys, bodies bare `RESOURCE_EXHAUSTED` plus 503 "high demand"; per-key use ~1% of each limit. The retry gives up after ~62 s (31 keys, then 2+4+8+16+32 s), shorter than a burst, so the run in flight is skipped. Between bursts, turn time rose from 2–6 s to 10–31 s without errors. Not changed: the retry timing.

**Why scientific turns are slower than in September** (median 9.0 s per turn vs 3.0 s in `artifacts_v2`). A timing test, 9 calls on Chart_9 pre, same model, same minute (run while the few pass was running, ~0.06% of the daily quota): few call (13.7k input, 376 output tokens) 3.1–4.2 s; scientific turn 1 (14.1k input, 208 output) 6.2–35.2 s; scientific turn 2 (14.9k input, 748 output) 17.1–43.6 s. Input and output size do not explain the gap, and few calls are as fast as in September. Leading hypothesis (not yet tested): the scientific turn's response schema — large, nested (the whole classification schema inside `conclusion`), many nullable fields, most added in `deb9f29` (2026-09-27) after the fast September runs. Test: the same scientific prompt with the few schema vs the turn schema.

**Schema hypothesis tested and rejected (2026-10-07, 14:1x UTC, no run active).** 2×2 on Chart_9 pre, 3 rounds, interleaved: few prompt + few schema 2.9–3.8 s; few prompt + turn schema 4.0–4.9 s; scientific prompt + few schema 3.1–5.2 s; scientific prompt + turn schema 2.7–4.0 s. The scientific turn-2 call that took 17.1–43.6 s at ~13:55 UTC took 3.8–3.9 s (×3) at 14:19 UTC. The schema is not the cause; the slow turns during the Chart run were Google-side load at that time (the same window had the 429/503 bursts). Outputs were identical across rounds (deterministic). Remaining real differences from September: 3.1 vs 2.3 calls per scientific run, and one Defects4J checkout per bug.

**Retry change (user decision, 2026-10-07; code only).** `llm.py::_request_with_key_failover`: when every key fails with 429 or 503 (model-wide overload), it now waits 30 s, 60 s, then 120 s and tries the whole key rotation again before giving up (`_OVERLOAD_WAITS`); the per-key failover and the last key's own 2–32 s backoff are unchanged. Worst case per request ≈ 7.5 min instead of ≈ 1 min, longer than the 2–2.5 min bursts measured on Chart. 401/403 still fail at once. Tests: 3 new in `tests/test_llm.py::OverloadRoundsTests`; 259 passed + the 2 known WSL failures. Classification is unaffected.

## 2026-11-27 — Full v3.1 run, project 2: Time (26 bugs), scientific-open + few-open

**Commands** (java-11 first on `PATH`, model `gemini-3.1-flash-lite`, git `19c52cf`, prompt `v3.1-2026-10-07`): `study-run --manifest .dist/study/manifest_time26.json --artifacts-root .dist/study/artifacts_v3 --work-root .dist/study/work_v3 --taxonomy open --strategy scientific --daily-call-budget 390 --prompt-output --summary-output .dist/study/v31_time26_summary.scientific-open.json`, then the same with `--strategy few --daily-call-budget 55` and `…few-open.json`. Scientific 08:11–10:12 UTC (124 calls, 2 h), few 10:12–10:35 UTC (48 calls). 4 scientific pre-fix runs (Time_16, 17, 20, 22) were skipped after the whole key rotation returned 503 even with the new overload waits (30 s, 60 s, 120 s: the overload lasted longer than ~7.5 min); one rerun of the scientific command with `--daily-call-budget 40` (`…retry.json`, 10:35–10:49 UTC, 23 calls) finished them. The 4 pilot bugs (Time_3, Time_27) were skipped as existing; their few-open files carry `prompt_version v3-2026-10-05` (few text identical to v3.1).

**Result: 52/52 scientific-open, 52/52 few-open**, all `gemini-3.1-flash-lite`, scientific all `v3.1-2026-10-07`, `source` never unavailable (0 "No source checkout"). Scientific: 3.3 calls per pre-fix run, 2.7 per post-fix run (max 8); 15 gate rejections (9 of them "evidence_quote not found verbatim", 3 "observation judged None", 2 "predicted_fix is missing", 2 verdict inconclusive/refuted); 2 forced_max_turns (Time_20 pre, Time_22 post, both Algorithm/Method, `evidence_gate_passed` false); 11 conclusions quoted from an outline's class file; 5 `refuted` verdicts (first ones seen in the v3 runs); 0 backtracking, 0 `evidence_from: 0`; probes: `source` 85, `list_evidence` 3, `full_stack_trace` 1; "Other" never chosen.

**Labels** — scientific pre-fix: Algorithm/Method 18, Checking 8; post-fix: Algorithm/Method 16, Checking 7, Assignment/Initialization 3. Few pre-fix: Algorithm/Method 15, Checking 10, Assignment/Initialization 1; post-fix: Algorithm/Method 15, Checking 7, Assignment/Initialization 3, Interface/O-O Messages 1. v2 for comparison (pre-gate loop, different prompt, so context only): scientific pre-fix Checking 15 / Algorithm/Method 9 / Assignment 2 — the Chart shift toward Algorithm/Method repeats on Time (9→18).
**Pre→post drift:** scientific 19/26 agree (7 drift: Checking→Algorithm/Method ×2, Checking→Assignment ×1, Algorithm/Method→Checking ×2, Algorithm/Method→Assignment ×2); few 17/26 (9 drift).
**Strategy agreement:** 22/26 pre-fix (85%), 23/26 post-fix (88%). 11 of 26 bugs have at least one of the four cells (scientific/few × pre/post) disagreeing: Time_2, 3, 4, 5, 6, 7, 11, 16, 18, 19, 23.

Fix-vs-label for Time: `docs/fix_vs_label_time26.md` (right fix for 15 of 26 pre-fix; 3 right-fix cases labelled Algorithm/Method that flip with the patch). Report: `.dist/study/reports/artifacts_v3/per_project/Time_2026-11-27.xlsx`. Nothing committed.

## 2026-11-27 — Full v3.1 run, project 3: Mockito (38 bugs), scientific-open + few-open

**Commands** (java-11 first on `PATH`, `gemini-3.1-flash-lite`, git `19c52cf`, prompt `v3.1-2026-10-07`): same `study-run` as Time with `--manifest .dist/study/manifest_mockito38.json`, `--daily-call-budget 600` (scientific) and `80` (few), summaries `v31_mockito38_summary.{scientific,few}-open.json`. Scientific 12:19–14:30 UTC (200 calls, 2 h 11 min), few 14:30–15:07 UTC (74 calls, 37 min). One scientific run skipped on 503 overload (Mockito_16 pre-fix), finished by one rerun with `--daily-call-budget 12` (`…retry.json`, 3 calls, 10 s). Mockito_26 (pilot) skipped as existing; its few-open files carry `v3-2026-10-05`.

**Result: 76/76 scientific-open, 76/76 few-open**, `gemini-3.1-flash-lite`, scientific all `v3.1-2026-10-07`, 0 "No source checkout". Scientific: 3.0 calls per pre-fix run, 2.4 per post-fix (max 8); 21 gate rejections (8 quote not verbatim, 7 `predicted_fix` missing, 5 "concluded type 'Function/Class/Object' was not under test", 1 backtracking-format); 2 forced_max_turns (1 pre, 1 post); 5 conclusions quoted from an outline's class file; 1 `refuted`; 0 backtracking, 0 `evidence_from: 0`; probes: `source` 99, `full_stack_trace` 9, `list_evidence` 2. "Other" never chosen. 240 HTTP 429/503 lines in the scientific log, 81 in the few log.

**Labels** — scientific pre-fix: Algorithm/Method 23, Checking 11, Assignment/Initialization 2, Relationship 1, Function/Class/Object 1; post-fix: Algorithm/Method 21, Checking 13, Relationship 2, Interface/O-O Messages 1, Assignment/Initialization 1. Few pre-fix: Algorithm/Method 18, Checking 11, Function/Class/Object 4, Assignment/Initialization 2, Interface/O-O Messages 2, Relationship 1; post-fix: Algorithm/Method 20, Checking 13, Interface/O-O Messages 2, Relationship 2, Assignment/Initialization 1. v2 scientific pre-fix (pre-gate loop, context only): Algorithm/Method 17, Checking 16, Assignment/Initialization 4, Relationship 1 — the Algorithm/Method rise is smaller on Mockito (17→23) than on Chart or Time (9→18).
**Pre→post drift:** scientific 27/38 agree; few 22/38.
**Strategy agreement:** 31/38 pre-fix (82%), 36/38 post-fix (95%). 17 of 38 bugs have at least one of the four cells disagreeing: Mockito_4, 6, 8, 10, 12, 14, 16, 17, 18, 20, 22, 23, 27, 30, 32, 33, 35.

Fix-vs-label for Mockito: `docs/fix_vs_label_mockito38.md` (right fix or effect for 24 of 38 pre-fix; 5 of those labels change with the patch, 3 Algorithm/Method→Checking and 2 the other way). Report: `.dist/study/reports/artifacts_v3/per_project/Mockito_2026-11-27.xlsx`. Nothing committed.

## 2026-11-27/28 — Full v3.1 run, projects 4-5: Lang (61 bugs) and Math (106 bugs), scientific-open + few-open

**Commands** (java-11 first on `PATH`, `gemini-3.1-flash-lite`, git `19c52cf`, prompt `v3.1-2026-10-07`): same `study-run` as Time and Mockito with `--manifest manifest_lang61.json` (budgets 950 scientific / 125 few) and `manifest_math106.json` (1640 / 210). The retries and the Math start were chained by a detached script (`overnight_chain.sh`, log `.dist/study/overnight_chain.log`) so the run went on while the team slept; the script waits for the previous job, reruns the missing entries with a budget of 8 per missing scientific run (+8) or 2 per missing few run (+6), up to two rounds, then writes the per-project report. Closure was not started.
**Lang:** scientific 16:48–21:10 UTC (311 calls), few 21:10–22:36 UTC (118 calls); 4 scientific and 1 few runs skipped on overload, finished by one retry each (22:37 UTC, 9 and 1 calls). **Math:** scientific 22:37–06:15 UTC (523 calls, 16 skipped), few 06:15–10:03 UTC (204 calls, 11 skipped), retries 10:03–10:18 UTC. Pilot bugs (Lang_20, 40; Math_17, 23, 90, 104) skipped as existing; their few-open files carry `v3-2026-10-05`.

**Daily-quota stall (Math few pass).** From 00:01 UTC on 2026-11-28 all 31 keys answered 429 `GenerateRequestsPerDayPerProjectPerModel-FreeTier` (limit 500 per project per model for `gemini-3.1-flash-lite`; 6,071 such answers, "retry in 7h58m"). The Math few pass crawled (9 new runs in the first 1 h 44 min) until the quota reset at 08:00 UTC, then resumed. The calls we made since 08:00 UTC the day before were about 1,450 (summed from run summaries), far below 31 × 500, and the keys hit the error at different times (7 at 12:27–12:31 UTC on 11-27, the other 24 between 01:26 and 04:08 UTC on 11-28). So the keys do not each hold an independent 500/day; why (shared projects, other users of the same keys, or failed requests counting) was not checked. Classification is unaffected, but the retries during the stall were slow.

**Result: Lang 122/122 and Math 212/212 for both scientific-open and few-open**, all `gemini-3.1-flash-lite`, scientific all `v3.1-2026-10-07`, 0 "No source checkout".
- **Lang scientific:** 326 calls (2.7 per pre-fix run, 2.6 post-fix), 34 gate rejections (13 "no experiment has returned evidence yet", 11 `predicted_fix` missing, 8 quote not verbatim), 1 forced_max_turns (Lang_10 pre), 10 conclusions quoted from an outline's class file, 2 `refuted`, probes `source` 165 / `full_stack_trace` 3 / `list_evidence` 2, no backtracking, no `evidence_from: 0`, "Other" never.
- **Math scientific:** 573 calls (2.9 pre, 2.5 post), 56 gate rejections (27 quote not verbatim, 12 `predicted_fix` missing, 9 no evidence yet, 6 "observation returned no evidence"), 3 forced_max_turns (Math_32 pre, Math_71 pre, one post), 38 conclusions quoted from an outline's class file, 5 `refuted`, 5 turns with `evidence_from: 0` (the open "observation #0" question), probes only `source` (305), no backtracking, "Other" never.
- **Labels, Lang** — scientific pre: Algorithm/Method 42, Checking 16, Assignment/Initialization 2, Function/Class/Object 1; post: Algorithm/Method 34, Checking 25, Assignment/Initialization 1, Relationship 1. Few pre: Algorithm/Method 37, Checking 19, Assignment/Initialization 3, Function/Class/Object 2; post: Algorithm/Method 31, Checking 28, Assignment/Initialization 1, Function/Class/Object 1. v2 scientific pre: Checking 33, Algorithm/Method 22 — the Algorithm/Method rise is the largest of the five projects (22→42).
- **Labels, Math** — scientific pre: Algorithm/Method 74, Checking 26, Assignment/Initialization 5, Function/Class/Object 1; post: Algorithm/Method 68, Checking 29, Assignment/Initialization 6, and one each of Relationship, Function/Class/Object, Interface/O-O Messages. Few pre: Algorithm/Method 75, Checking 24, Assignment/Initialization 3, Interface/O-O Messages 2, Function/Class/Object 1, Timing/Serialization 1; post: Algorithm/Method 66, Checking 28, Assignment/Initialization 10, Relationship 1, Interface/O-O Messages 1. v2 scientific pre: Algorithm/Method 53, Checking 42 (53→74).
- **Pre→post drift:** Lang scientific 44/61 agree, few 41/61; Math scientific 86/106, few 80/106.
- **Strategy agreement:** Lang 50/61 pre-fix (82%), 53/61 post-fix (87%); Math 96/106 (91%) and 93/106 (88%). Bugs with at least one of the four cells disagreeing: Lang 26 of 61, Math 34 of 106.

Fix-vs-label: `docs/fix_vs_label_lang61.md` (right fix or effect for 41 of 59 judged pre-fix; 8 of the 10 label changes are Algorithm/Method→Checking) and `docs/fix_vs_label_math106.md` (72 of 106; 11 label changes, 9 starting from Algorithm/Method). Reports: `.dist/study/reports/artifacts_v3/per_project/Lang_2026-11-28.xlsx`, `Math_2026-11-28.xlsx`. Nothing committed.

## 2026-11-28/29 — Full v3.1 run, project 6: Closure (153 bugs), scientific-open + few-open

**Manifest and commands.** `manifest_closure153_v2.json` (153 of the 174 active Closure bugs; the other 21 have no usable pre+post contexts, see the manifest note). All 153 have pre-fix and post-fix contexts in `artifacts_v3`, and every post-fix context has a `fix_diff`. Same `study-run` as the other projects (java-11 first on `PATH`, `gemini-3.1-flash-lite`, git `19c52cf`, prompt `v3.1-2026-10-07`), budgets 2450 (scientific) and 310 (few), run by a detached script (`closure_chain.sh`, log `.dist/study/closure_chain.log`): scientific, few, up to 3 retry rounds, then the report. Scientific 2026-11-28 11:06 – 2026-11-29 08:01 UTC (949 calls, 21 runs skipped), few 08:01–10:53 UTC (306 calls, 1 skipped), retries 10:53–11:21 UTC (scientific 176 budget, few 8).

**The laptop suspended during the run.** At 01:31 local time on 2026-11-29 (19:31 UTC on 11-28) the machine went to deep sleep (S3; `HandleLidSwitch=suspend`, logged by systemd-logind) and woke at 06:35 local (00:35 UTC). The study process stayed alive but did nothing for about 5 hours; its log had no entry between 19:31 and 00:35 UTC. Turning the screen off does not do this; closing the lid or the idle suspend does. After the wake-up a `systemd-inhibit` lock (sleep, idle, lid switch) was started for the rest of the run. Classification is unaffected, only the wall-clock time (about 21 h elapsed instead of about 16 h of work).

**Daily quota again.** After the 08:00 UTC reset on 11-28, the same 7 keys (not the other 24) returned the `GenerateRequestsPerDayPerProjectPerModel-FreeTier` error from 11:25 UTC on (about 200 per hour, 4,557 in total up to the end); the other 24 kept answering. The first 429s were bare "Resource has been exhausted" (6,561). Cause not checked (see the Lang/Math entry).

**Result: 306/306 scientific-open, 306/306 few-open**, all `gemini-3.1-flash-lite`, all `v3.1-2026-10-07` (Closure has no pilot bugs), 0 "No source checkout". Scientific: 1,003 calls (3.7 per pre-fix run, 2.9 post-fix — the highest of the projects), 87 gate rejections (62 quote not verbatim, 17 `predicted_fix` missing, 5 "observation returned no evidence", 4 no evidence yet, 3 verdict `refuted`), 9 forced_max_turns (5 pre, 4 post), 45 conclusions quoted from an outline's class file, 18 `refuted`, 5 turns with `evidence_from: 0`, 0 backtracking, probes `source` 579 / `list_evidence` 30 / `full_stack_trace` 1, "Other" never. 1,971 HTTP 429/503 lines in the scientific log, 337 in the few log.

**Labels** — scientific pre-fix: Algorithm/Method 115, Checking 35, Relationship 2, Assignment/Initialization 1; post-fix: Algorithm/Method 84, Checking 62, Assignment/Initialization 3, Relationship 3, Function/Class/Object 1. Few pre-fix: Algorithm/Method 110, Checking 36, Function/Class/Object 3, Relationship 2, Assignment/Initialization 1, Interface/O-O Messages 1; post-fix: Algorithm/Method 85, Checking 60, Assignment/Initialization 4, Function/Class/Object 3, Relationship 1. v2 scientific pre-fix: Checking 77, Algorithm/Method 69 — the Algorithm/Method rise (69→115) is the biggest in absolute size, and Algorithm/Method now makes up 75% of Closure pre-fix labels.
**Pre→post drift:** scientific 99/153 agree, few 96/153. **Strategy agreement:** 124/153 pre-fix (81%), 134/153 post-fix (88%). 76 of 153 bugs have at least one of the four cells disagreeing (half).

Fix-vs-label for Closure: `docs/fix_vs_label_closure153.md` (right fix or effect for 73 of 153 pre-fix, 48%, the lowest of the six; 25 label changes among them, 20 of them Algorithm/Method→Checking). Report: `.dist/study/reports/artifacts_v3/per_project/Closure_2026-11-29.xlsx`. Nothing committed. All six projects (Chart, Time, Mockito, Lang, Math, Closure) now have 100% of their v3.1 scientific-open and few-open runs.

## 2026-12-06 — Analysis (no new run): pre-fix vs post-fix label drift in v3.1, and six damaged context files

**No LLM calls.** Read-only analysis of `.dist/study/artifacts_v3` with the new
`scripts/analysis/label_drift_dossier.py` (`python scripts/analysis/label_drift_dossier.py --root .dist/study/artifacts_v3`).
Write-up: `docs/label_drift_analysis_2026-12.md`.

**Findings (scientific-open, 410 bugs):** 115 label changes pre→post, 69 of them Algorithm/Method → Checking. In
22 of those 69 the pre-fix `predicted_fix` is the same change as the patch (one reader's judgment, unconfirmed),
e.g. Lang_16 and Closure_73 line for line, yet the label differs. The turn-1 leading type equals the final label
for 386/410 pre-fix and 403/410 post-fix runs, so probes rarely change the type. Few-open shows the same
Algorithm/Method → Checking drift on 48 of the 69 bugs. Lang_51 pre-fix switched from Checking to
Algorithm/Method at the turn where the `source` probe returned the wrong overload of `toBoolean`.

**Damaged files.** A full comparison of every tracked file with its git blob (SHA-1 of the bytes on disk against
`git ls-files -s`) found six `context.json` files that differ from the committed copy by 1 to 6 single-bit
changes each, while keeping their old modification times, so `git status` does not show them:
`artifacts_v3/postfix/Closure_99_postfix`, `artifacts_v3/prefix/Closure_61_prefix`, `.../Closure_103_prefix`,
`.../Closure_166_prefix`, `artifacts_v2/postfix/Closure_50_postfix`, `artifacts_full/postfix/Time_14_postfix`.
Three no longer parse as JSON (Closure_99 post-fix, Closure_61 and Closure_166 pre-fix). The committed copies are
intact; `artifacts_v3` was committed on 2026-11-29 after the runs finished. Together with the 5,309 empty git
objects after the reboot on 2026-11-29, this points to a storage or memory problem on the laptop; not checked
(no SMART or memory test run). All six restored on 2026-12-06 with `git show HEAD:<path> > <path>` (plain `git checkout` may skip such files
because the index stat data still matches) and checked against the git hashes. To find such files again, compare
the SHA-1 of each file on disk with `git ls-files -s`.
