# Predicted fix vs ODC label — v3.1 scientific, Mockito (38 bugs), pre-fix

Same question and method as `docs/fix_vs_label_v31_pilot.md` and `docs/fix_vs_label_time26.md`:
`predicted_fix` from `classification.scientific-open.json` (pre-fix run, prompt `v3.1-2026-10-07`,
`gemini-3.1-flash-lite`) read against the real patch (`fix_diff` in the post-fix `context.json`). Judged by
reading, by one reader (Claude, 2026-11-27) — for the team to check.

**Limits.** Only scientific has `predicted_fix` (few stores null). The only manual label for Mockito is
Mockito_26 (Assignment/Initialization; the model agrees pre and post). I read the changed lines only, not the
surrounding code, so "same place" calls are rougher than "right" calls.

## Fix quality (pre-fix, 38 bugs)

- **Right (19):** Mockito_1, 3, 4, 5, 6 (vague), 9, 10, 11, 12, 18, 21, 24 (run forced at max turns), 26, 29, 31, 34, 36, 37, 38. Several are exact (12, 18, 26, 29, 34, 38).
- **Right effect, different place (5):** 2 (negative-duration check in `after()`/`timeout()` vs in `Timer`), 14 (stop nested mock calls clearing the verification mode, in `MockingProgressImpl` vs `MockHandler`/`MockitoCore`), 15 (setter injection in `DefaultInjectionEngine` vs `FinalMockCandidateFilter`), 27 (copy listeners/settings to the new handler vs rebuild the filter from the old handler's settings), 33 (compare name and parameter types in `Invocation.equals` vs `InvocationMatcher`).
- **Same place, different change or vague (8):** 7, 8 (visited-set vs `typeParameter != actualTypeArgument`), 13, 19, 22, 23 (make the inner class Serializable vs make fields transient and lazy), 25, 32.
- **Wrong (6):** 16, 17, 20, 28, 30, 35.

Right fix or right effect: 24 of 38 (63%). Time was 15 of 26 (58%), the pilot 8 of 13 (62%).

## Fix vs label

Among the 24 right-fix or right-effect bugs, 19 keep the same label pre and post. 5 change once the patch is visible:
- Algorithm/Method → Checking: Mockito_4, 12, 14. Mockito_12's patch adds an `if (actual instanceof Class) … else if ParameterizedType` check; the pre-fix fix was the same line.
- Checking → Algorithm/Method: Mockito_6, 10.

So the Time pattern (right fix, Algorithm/Method pre-fix, a more specific type post-fix) shows up here (3 cases) but is not one-way: 2 go the other way. I judged only the fix, not which label is right; with no manual labels I cannot say whether the pre-fix or the post-fix label is wrong in these 5.

Unlike Chart and Time, scientific pre-fix is Algorithm/Method on 23 of 38, and Checking on 11. The 6 wrong-fix bugs are mostly Algorithm/Method (16, 17, 20, 28, 30) plus Checking (35).
