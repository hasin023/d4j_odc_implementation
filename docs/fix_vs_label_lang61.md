# Predicted fix vs ODC label — v3.1 scientific, Lang (61 bugs), pre-fix

Same question and method as `docs/fix_vs_label_v31_pilot.md`, `fix_vs_label_time26.md` and
`fix_vs_label_mockito38.md`: `predicted_fix` from `classification.scientific-open.json` (pre-fix run, prompt
`v3.1-2026-10-07`, `gemini-3.1-flash-lite`) read against the real patch (`fix_diff` in the post-fix
`context.json`). Judged by reading, by one reader (Claude, 2026-11-28) — for the team to check.

**Limits.** Only scientific has `predicted_fix`. Manual labels exist for two Lang bugs only (Lang_20, Lang_40,
from the pilot). I read only the changed lines. Lang_21 and Lang_35 have no changed lines in `fix_diff`
(empty patch text), so they are left out: 59 bugs judged.

## Fix quality (pre-fix, 59 bugs)

- **Right, or same effect (41):** Lang_3, 4, 5, 8, 9, 10 (vague), 11, 12, 14, 15, 16, 17, 19, 22, 23, 24, 26, 28, 30, 31, 33, 36, 37, 38, 39, 41, 42, 43, 45, 47, 49, 50, 51, 52, 54, 55, 56, 59, 60, 63, 64. Exact one-liners: 4, 8, 11, 12, 16, 24, 26, 38, 43, 45, 47, 52, 59, 60.
- **Same place, different change or vague (17):** Lang_1, 6, 7, 13, 20, 27, 32, 34, 40, 44, 46, 53, 57, 58, 61 (off by one: `size - strLen` vs `size - strLen + 1`), 62, 65.
- **Wrong (1):** Lang_29 (the patch changes a return type; the prediction adds a null guard).

Right fix or right effect: 41 of 59 (69%). Time 58%, Mockito 63%, pilot 62%.

## Fix vs label

Among the 41 right-fix bugs, 31 keep the same label pre and post. 10 change once the patch is visible:
- **Algorithm/Method → Checking (8):** Lang_16, 22, 37, 49, 51, 54, 55, 64. In Lang_16, 49, 51 and 55 the pre-fix fix is the exact one-line change and the patch adds a condition or an early return; those are the clearest cases.
- Assignment/Initialization → Algorithm/Method: Lang_26 (`new GregorianCalendar(mTimeZone, mLocale)`). Function/Class/Object → Relationship: Lang_56.

So the Time pattern is back: when the fix is right and the patch adds a check, the pre-fix run labels it Algorithm/Method and the post-fix run labels it Checking (8 of 10 flips). Lang has the strongest Algorithm/Method skew of the five projects: scientific pre-fix 42 of 61 (v2: 22).
Manual labels exist only for Lang_20 and Lang_40, so I cannot say which side is right; I only know the two runs disagree.
