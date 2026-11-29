# Defects4J ODC Classification Report: Lang-31

- Version: `31b`
- Work directory: `C:\d4j-work\study-work\postfix\Lang_31b`
- Generated: `2026-11-27T18:01:51+00:00`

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
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is an algorithmic flaw where the method treats high surrogates as standalone characters. The fix involves modifying the search algorithm to correctly handle surrogate pairs, which fits the Algorithm/Method definition.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `4.891s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Add a check for high surrogate characters within the loop and verify the next character pair before returning true.

### Turn 1

**Hypothesis.** The StringUtils.containsAny method incorrectly treats high surrogate characters as standalone matches, failing to account for the fact that supplementary characters are represented as surrogate pairs in Java. The fix should involve checking if a matched character is a high surrogate and, if so, verifying that the subsequent character also matches the corresponding low surrogate.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for StringUtils.containsAny will show a simple nested loop that compares individual characters without checking for surrogate pairs, and the fix will introduce a conditional check for surrogate pairs.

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

_2.03s_

### Turn 2

**Hypothesis.** The current implementation of containsAny performs a simple character-by-character comparison, which incorrectly identifies a match when only the high surrogate of a supplementary character matches, without verifying the low surrogate. The fix requires adding logic to detect high surrogates and verify the subsequent character pair.

**Verdict on previous experiment.** `supported` (quote verified)
> 1449: 					if (searchChars[j] == ch) {
   1450: 						// ch is a supplementary character
   1451: 						// ch is in the Basic Multilingual Plane
*  1452: 						return true;

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve modifying the loop body to check if the matched character is a high surrogate and, if so, verify the next character in both the source and search arrays.

**Concluded**: `Algorithm/Method`

_2.861s_
