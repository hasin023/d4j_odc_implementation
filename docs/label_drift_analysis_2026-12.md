# Pre-fix vs post-fix label drift in the v3.1 run: "right fix, different type"

Written 2026-12-06. Data: `.dist/study/artifacts_v3` (prompt `v3.1-2026-10-07`, `gemini-3.1-flash-lite`,
scientific-open and few-open, pre-fix and post-fix). Counts come from
`scripts/analysis/label_drift_dossier.py` (reads saved artifacts only, no LLM calls). The fix judgments and the
22-bug list were made by one reader (Claude) by reading each predicted fix against the patch; a person has not
checked them yet. Nothing here is a conclusion: it is what the loop's logs show, collected to decide what to
study next.

## Framing

The scientific loop is the main object of study. Its turn log (`turns` in `classification.scientific-*.json`)
records each hypothesis, leading and rival type, probe, observation, quoted evidence and conclusion, so it shows
how the LLM reasons, and because the loop is our own code it is easy to change and test. The other strategies
are ablations of the loop's components and are read against it. The team's naming for the ablations
(2026-12-06): the old few-closed/few-open prompts, which had no worked examples taken from labelled bugs, are
treated as zero-closed/zero-open; the current few-* prompts carry the 7 Coimbra worked examples; zero-free is
no longer used. `docs/few_shot_terminology.md` records the older position (the old prompts had 5 invented
one-line worked examples, so they were few-shot by Brown's definition); the two need to be reconciled before
the paper names the conditions. `docs/condition_model.md` is unchanged.

## 1. Where the drift is

All 410 bugs have both scientific-open runs. The label changes on 115:

| Pre-fix → post-fix | Bugs |
|---|---|
| Algorithm/Method → Checking | 69 |
| Checking → Algorithm/Method | 26 |
| Algorithm/Method → Assignment/Initialization | 7 |
| Assignment/Initialization → Algorithm/Method | 4 |
| other | 9 |

## 2. Algorithm/Method → Checking (69 bugs)

- The patch adds a condition (`if`, `&&`, `||`, ternary) in 64 of 69, against 127 of 205 for bugs that stay
  Algorithm/Method and 66 of 76 that stay Checking.
- Checking is the loop's final rival type in 59 of 69: the model considered Checking and rejected it.
- In 48 of 69 the last prediction already mentions a check, guard or `if`.
- Few-open on the same 69 bugs: 48 also go Algorithm/Method → Checking, 10 are Checking already pre-fix, 6 stay
  Algorithm/Method. The drift does not come from the loop; the loop shares it.

### Right fix, different type (22 bugs)

In 22 of the 69 the pre-fix `predicted_fix` is the same change as the Defects4J patch (often the same line,
character for character), yet the pre-fix label is Algorithm/Method and the post-fix label is Checking:
Chart_9, Time_3, Mockito_12, Lang_16, Lang_22, Lang_49, Lang_51, Lang_54, Lang_55, Math_15, Math_19, Math_26,
Math_39, Closure_5, Closure_15, Closure_20, Closure_73, Closure_91, Closure_96, Closure_132, Closure_147,
Closure_161. About 11 more have a fix with the same effect written differently; the rest have a wrong or vague
fix. Exact one-line matches: Closure_73 (`<=` → `<`), Lang_16 (`0X`/`-0X` prefixes), Closure_161, Lang_55,
Lang_51.

Few-open on these 22: 15 go Algorithm/Method → Checking, 3 are Checking in both modes (Chart_9, Lang_51,
Math_39), 2 stay Algorithm/Method (Math_15, Closure_96), 2 other (Closure_91, Closure_147). Few-open saves no
predicted fix, but its pre-fix reasons say "While the fix might involve adding a check …, the root cause is …"
(14 of its 17 Algorithm/Method labels reject Checking while naming a check).

Example, Lang_16 (bug report: "NumberUtils does not handle upper-case hex: 0X and -0X"). Patch and both
predicted fixes are the line
`if (str.startsWith("0x") || str.startsWith("-0x") || str.startsWith("0X") || str.startsWith("-0X")) {`.
- Pre-fix: Algorithm/Method. `why_not_primary` for Checking: "While the fix involves a conditional check, the
  error is in the algorithm's logic for identifying hex numbers, not in validating input parameters for
  correctness."
- Post-fix: Checking. `why_not_primary` for Algorithm/Method: "The fix does not involve changing the logic or
  algorithm for parsing numbers, but simply expands the set of valid inputs accepted by an existing conditional
  check."

The pre-fix runs repeat one argument: the fix is a check, but "the root cause" is the algorithm, and Checking
is only for "validating input parameters". Post-fix the same edit is "a simple conditional check" or "a guard
condition". The system prompt states that a defect type describes "the actual correction that was made" (IBM
ODC v5.2); the pre-fix reasoning argues from root cause instead. IBM's Checking text covers "missing or
incorrect validation of parameters or data in conditional statements".

### Counter-cases

Bugs whose patch also adds a condition but stay Algorithm/Method post-fix: Mockito_18 (an `else if` case in a
dispatch chain; the model says it is "not a 'Checking' error because the issue is not a missing validation of
input"), Math_33 (comparison threshold `maxUlps` → `epsilon`), Lang_14, Math_42. So "the patch adds an `if`"
does not decide the label; what the condition does (validate data, dispatch a case, set a threshold) is the
open question for manual labelling.

## 3. The loop rarely changes the type

The leading type at turn 1, before any probe, equals the final pre-fix label for 386 of 410 bugs (403 of 410
post-fix). It equals the few-open pre-fix label for 342 of 410. Probes reshape the hypothesis and the predicted
fix, but the type is mostly set from the bug report, failing test and stack trace in the first message.

In Lang_16, Lang_49 and Lang_55 the pre-fix and post-fix runs make the same hypothesis, read the same method,
quote the same line and give the same fix; only the turn-1 leading type differs.

Lang_51 is different: the pre-fix run led with Checking at turn 1, then switched to Algorithm/Method at turn 2,
when the `source` probe for `BooleanUtils#toBoolean` returned another overload without the `switch`. Few-open
labels Lang_51 Checking in both modes. So here a probe miss came with a drift that few-open does not have, and
the `source` probe still misses some overloaded methods.

## 4. Other drift

- Checking → Algorithm/Method (26): the pre-fix guess was "add a check" in all 26; the patch adds a condition in
  only 13. These look like wrong pre-fix guesses rather than a naming change.
- Algorithm/Method ↔ Assignment/Initialization (11): wrong variable or constant swaps (Chart_7 `min` → `max`,
  Math_5 `NaN` → `INF`, Math_72, Time_16), added statements, map entries. Already noted as arguable in
  `docs/fix_vs_label_v31_pilot.md`.

## 5. Next steps (as proposed to the supervisor, 2026-12-06)

1. Find what drives the label change when the fix is right: rerun the 22-bug subset several times and with
   other models. At temperature 0 this model gives identical output, so repeats need a higher temperature or a
   different model. Possible memorization: the model may recall Defects4J fixes from training, while ODC labels
   are not in Defects4J and must be inferred.
2. Extend the manual study (13 pilot bugs so far), starting with these bugs.

## 6. Related reading

`docs/related_work_literature_leads.md`, addendum 2026-12-06: two 2025-2026 papers (Cotroneo, Improta, Liguori;
ISSRE 2025 and a journal preprint) that use ODC Defect Type as a tool-independent standard to compare
human-written and AI-written code, map findings to ODC by hand without reporting kappa, and name automated
classification as future work.

## 7. Data integrity note

On 2026-12-06 six tracked `context.json` files differed from their committed copies by single-bit changes
(for example a space `0x20` read as `(` `0x28`), with old modification times, so `git status` did not show
them: `artifacts_v3/postfix/Closure_99_postfix`, `artifacts_v3/prefix/Closure_61_prefix`,
`artifacts_v3/prefix/Closure_103_prefix`, `artifacts_v3/prefix/Closure_166_prefix`,
`artifacts_v2/postfix/Closure_50_postfix`, `artifacts_full/postfix/Time_14_postfix`. The committed copies are
intact; the `artifacts_v3` ones were committed on 2026-11-29, after the v3.1 runs had finished, so those runs
read intact files. All six were restored from git on 2026-12-06 and checked against the git hashes. See `docs/study_execution_log.md`, 2026-12-06.
