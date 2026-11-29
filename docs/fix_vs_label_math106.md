# Predicted fix vs ODC label — v3.1 scientific, Math (106 bugs), pre-fix

Same question and method as the pilot, Time, Mockito and Lang notes (`docs/fix_vs_label_*.md`):
`predicted_fix` from `classification.scientific-open.json` (pre-fix run, prompt `v3.1-2026-10-07`,
`gemini-3.1-flash-lite`) read against the real patch (`fix_diff`, post-fix `context.json`). Judged by reading,
by one reader (Claude, 2026-11-28) — for the team to check.

**Limits.** Only scientific has `predicted_fix`. Manual labels exist for Math_17, 23, 90 and 104 only (pilot).
I read only the changed lines, and for Math I did **not** separate "right effect, different place" from
"right": both are counted as right here, so this number is a little more generous than the Time and Mockito ones.

## Fix quality (pre-fix, 106 bugs)

- **Right or same effect (72):** Math_1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 15, 16, 17, 18, 19, 23, 24, 25, 26, 27, 29, 30, 34, 35, 36, 38, 39, 40, 41, 43, 44, 45, 47, 49, 51, 53, 54, 57, 59, 61, 62, 65, 67, 69, 70, 72, 73, 74, 75, 77, 80, 84, 85, 86, 87, 89, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104 (right constant and direction, written 10× off, as in the pilot), 105, 106.
- **Same place, different change or vague (25):** Math_7, 10, 13, 14, 20, 21, 22, 31, 32, 33, 37, 48, 52, 55, 56, 60, 63, 64, 68, 71, 78, 81, 82, 83, 90.
- **Wrong (9):** Math_28, 42, 46 (the prediction goes the opposite way from the patch), 50 (adds the stuck-handler block the patch removes), 58, 66, 76, 79, 88.

Right fix or same effect: 72 of 106 (68%). Lang 69%, Mockito 63%, Time 58%, pilot 62%.

## Fix vs label

Among the 72 right-fix bugs, 61 keep the same label pre and post. 11 change once the patch is visible:
- **Algorithm/Method → Checking (5):** Math_1, 15, 19, 26, 39.
- Algorithm/Method → Assignment/Initialization (2): Math_5, 72. Algorithm/Method → Relationship: Math_44. Algorithm/Method → Interface/O-O Messages: Math_70.
- **Checking → Algorithm/Method (2):** Math_86, 105.

9 of the 11 flips start from Algorithm/Method pre-fix, so the lean is the same as on Time and Lang, weaker than on Lang. Math_105 is the exact one-line `Math.max(0d, …)` fix; the pre-fix run said Checking and the post-fix run said Algorithm/Method, so the lean is not one-way.
Only Math_17, 23, 90 and 104 have manual labels (all pilot), so for the other 7 flips I cannot say which label is right.
