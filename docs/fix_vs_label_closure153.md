# Predicted fix vs ODC label — v3.1 scientific, Closure (153 bugs), pre-fix

Same question and method as the other notes (`docs/fix_vs_label_v31_pilot.md`, `_time26`, `_mockito38`,
`_lang61`, `_math106`): `predicted_fix` from `classification.scientific-open.json` (pre-fix run, prompt
`v3.1-2026-10-07`, `gemini-3.1-flash-lite`) read against the real patch (`fix_diff`, post-fix `context.json`).
Judged by reading, by one reader (Claude, 2026-11-29) — for the team to check.

**Limits.** Only scientific has `predicted_fix`. There are no manual labels for any Closure bug. I read only
the changed lines, and Closure Compiler patches often need code I did not open, so many "same place, different
change" calls are rough; the right-fix rate is probably a little too low or too high in places. Closure
bug numbers are not contiguous (1–176), the 153 are the bugs of `manifest_closure153_v2.json`.
As for Math, "right" includes "right effect in a different place".

## Fix quality (pre-fix, 153 bugs)

- **Right or same effect (73):** Closure_2, 3, 5, 8, 9, 11, 12, 14, 15, 17, 18, 19, 20 (forced run), 21, 22, 23, 25, 26, 27, 28, 32, 34, 38, 40, 43, 44, 72, 73, 76 (forced run), 77, 78, 80, 81, 84, 86, 87, 88, 89, 90, 91, 94, 95, 96, 97, 101, 103, 109, 110, 111, 112, 113, 114, 116, 117, 119, 123, 125, 126, 127, 131, 132, 144, 145, 147, 151, 152, 155, 156, 161, 162, 164, 166, 172.
- **Wrong (29):** Closure_6, 13 (forced), 30, 35, 36, 47 (the prediction removes the `+1` the patch adds), 79, 82, 100 (the prediction widens a check the patch narrows), 102, 106, 108, 115 (opposite of the patch), 118, 134, 135, 136, 140, 141, 148 (forced), 154, 157, 160, 163, 165, 167, 168, 174, 175.
- **Same place, different change or vague (51):** the other bugs.

Right fix or same effect: 73 of 153 (48%) — the lowest of the six projects (Time 58%, pilot 62%, Mockito 63%, Math 68%, Lang 69%). Closure is the largest and most abstract code base here (a compiler: type inference, scope handling, peephole passes), and a fifth of the predictions go the wrong way.

## Fix vs label

Among the 73 right-fix bugs, 48 keep the same label pre and post. 25 change once the patch is visible:
- **Algorithm/Method → Checking (20):** Closure_5, 15, 18, 20, 23, 26, 38, 73, 87, 90, 91, 96, 113, 114, 116, 131, 132, 147, 161, 172.
- Checking → Algorithm/Method (3): Closure_110, 119, 145. Algorithm/Method → Function/Class/Object: 151. Checking → Assignment/Initialization: 101.

This is the strongest form of the pattern so far: 21 of the 25 flips start from Algorithm/Method, and 20 end in Checking. Several are exact one-line fixes that add a condition (Closure_5 `isDelProp`, 15 `isDelProp`, 73 `<` for `<=`, 161 an early return) which the pre-fix run labelled Algorithm/Method and the post-fix run labelled Checking. Scientific pre-fix is Algorithm/Method on 115 of 153 bugs (75%), against 62 Checking post-fix. With no manual labels I only know the two runs disagree, not which is right.
