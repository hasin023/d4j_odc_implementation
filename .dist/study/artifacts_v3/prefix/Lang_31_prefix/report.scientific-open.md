# Defects4J ODC Classification Report: Lang-31

- Version: `31b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_31b`
- Generated: `2026-11-27T18:01:46+00:00`

## Failure Summary
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsAnyCharArrayWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<false> but was:<true>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsAnyStringWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<false> but was:<true>

## Suspicious Frames
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testContainsAnyCharArrayWithSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:696`
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testContainsAnyStringWithSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:680`
- `org.apache.commons.lang3.exception.ExceptionContext.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.text.FormatFactory.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.ArrayUtils.` at `org/apache/commons/lang3/ArrayUtils.java:3279`
- `org.apache.commons.lang3.StringUtils.` at `org/apache/commons/lang3/StringUtils.java:194`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic Unicode handling error where the algorithm assumes 1 char = 1 character, which is false for supplementary characters. The fix requires changing the algorithm to use code-point-based iteration.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `5.161s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the loop in `containsAny(CharSequence cs, char[] searchChars)` to iterate using code points: use `Character.codePointAt(cs, i)` to get the character, and increment the index `i` by `Character.charCount(codePoint)` instead of `i++`.

### Turn 1

**Hypothesis.** The StringUtils.containsAny method incorrectly handles Unicode supplementary characters because it likely iterates over the string using char-based indexing (e.g., charAt) instead of code-point-based indexing, causing it to incorrectly match surrogate pairs.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for StringUtils.containsAny will show a loop that iterates over the input string using charAt() or similar char-based logic, failing to account for surrogate pairs.

**Probe.** `source` `org.apache.commons.lang3.StringUtils#containsAny`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.StringUtils",
  "total_lines": 6134,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   1440: \tpublic static boolean containsAny(CharSequence cs, char[] searchChars) {\n*  1441: \t\tif (isEmpty(cs) || ArrayUtils.isEmpty(searchChars)) {\n   1442: \t\t\treturn false;\n   1443: \t\t}\n*  1444: \t\tint csLength = cs.length();\n*  1445: \t\tint searchLength = searchChars.length;\n*  1446: \t\tfor (int i = 0; i < csLength; i++) {\n*  1447: \t\t\tchar ch = cs.charAt(i);\n*  1448: \t\t\tfor (int j = 0; j < searchLength; j++) {\n*  1449: \t\t\t\tif (searchChars[j] == ch) {\n   1450: \t\t\t\t\t\t// ch is a supplementary character\n   1451: \t\t\t\t\t\t// ch is in the Basic Multilingual Plane\n*  1452: \t\t\t\t\t\treturn true;\n   1453: \t\t\t\t}\n   1454: \t\t\t}\n   1455: \t\t}\n   1456: \t\treturn false;\n   1457: \t}\n\n   1486:     public static boolean containsAny(CharSequence cs, String searchChars) {\n*  1487:         if (searchChars == null) {\n   1488:             return false;\n   1489:         }\n*  1490:         return containsAny(cs, searchChars.toCharArray());\n   1491:     }"
}
```

_1.922s_

### Turn 2

**Hypothesis.** The method `containsAny` iterates over the `CharSequence` using `charAt(i)`, which treats each 16-bit char individually. When a supplementary character (represented as a surrogate pair) is present, the loop processes each surrogate as a separate character, leading to incorrect matches when the search array contains only one of the surrogates or when the logic fails to identify the full character.

**Verdict on previous experiment.** `supported` (quote verified)
> for (int i = 0; i < csLength; i++) {
*  1447: 			char ch = cs.charAt(i);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve changing the iteration logic to use `Character.codePointAt(cs, i)` and `Character.charCount(codePoint)` to correctly handle supplementary characters, rather than iterating by `char` index.

**Concluded**: `Algorithm/Method`

_3.238s_
