# Predicted fix vs ODC label — v3.1 scientific, Time (26 bugs), pre-fix

Same question and method as `docs/fix_vs_label_v31_pilot.md`: `predicted_fix` from
`classification.scientific-open.json` (pre-fix run, prompt `v3.1-2026-10-07`, `gemini-3.1-flash-lite`)
read against the real patch (`fix_diff` in the post-fix `context.json`). Judged by reading, by one reader
(Claude, 2026-11-27) — for the team to check.

**Limits.** (1) Only `scientific` has `predicted_fix`; `few` has none (the field is null), so the
fix-vs-label comparison exists for scientific only. (2) Manual ODC labels exist for just two Time bugs
(`shortlist.csv`: Time_3 and Time_27, both Checking), so "right fix, wrong label" cannot be counted the
way it was in the pilot. Where I say a label looks wrong I mean: the post-fix run, with the patch in hand,
chose a different label than the pre-fix run. (3) I read only the changed lines, not the surrounding code;
judgments marked (?) are uncertain.

## Fix quality (pre-fix, 26 bugs)

- **Right (13):** Time_3 (one method of many), 5, 6 (vague), 8, 9, 10 (vague), 12, 13, 15, 16, 18, 20 (run was forced at max turns), 23 (one entry of many).
- **Right effect, different place (2):** Time_11 (null check in `verbose()` vs `initialValue()` on the ThreadLocal), Time_22 (UTC chronology in `BaseDuration.toPeriod` vs the `BasePeriod(long)` constructor).
- **Same place, different change (9):** Time_1 (?), 2 (?), 4 (adds a uniqueness check in `with`; patch swaps constructor arguments), 14, 17 (vague), 19 (vague), 24 (?), 25 (?), 26 (?).
- **Wrong (2):** Time_7 (names `DateTimeParserBucket.computeMillis`; patch is in `DateTimeFormatter.parseInto`), Time_27 (`parseLong`; patch adds a null-parser condition in `toFormatter` — same miss as in the pilot).

So the model found the right fix (strict or same effect) for 15 of 26 (58%); the pilot was 8 of 13 (62%).

## Fix vs label

Right fix, and the pre-fix label differs from what the same model says with the patch visible:
- **Time_3:** pre Algorithm/Method, post Checking. Patch adds `if (x != 0)` guards; manual label Checking.
- **Time_16:** pre Algorithm/Method, post Assignment/Initialization. Patch replaces the `iDefaultYear` argument.
- **Time_23:** pre Algorithm/Method, post Assignment/Initialization. Patch edits timezone map entries.

All 3 lean the way the pilot did: right fix, labelled Algorithm/Method pre-fix. Only Time_3 has a manual label; the other two rest on the post-fix run and my reading of the patch (a changed argument and map entries, which fit Assignment/Initialization).

Right fix and label consistent with the patch: Time_8, 9, 15 (Checking, range or overflow checks), Time_20 (Algorithm/Method).

Not every pre→post flip is a fix-vs-label case. Time_2 (Checking → A/M) and Time_19 (A/M → Checking) flip once the patch is visible, but their pre-fix fixes are only "same place, different change" or vague, so the flip may come from the fix, not the label rule.

## Four-cell disagreements (11 bugs)

Time_2, 3, 4, 5, 6, 7, 11, 16, 18, 19, 23. Scientific and few split pre-fix on Time_6, 7, 18 (scientific Algorithm/Method, few Checking) and Time_11 (scientific Checking, few Assignment/Initialization). On Time_11 the patch sets an initial value, which fits few's label; scientific's fix has the same effect but is framed as a null check. For Time_6, 7 and 18 I did not judge which label is right.
