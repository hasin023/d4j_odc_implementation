# Defects4J ODC Classification Report: Lang-30

- Version: `30b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_30b`
- Generated: `2026-11-27T18:01:30+00:00`

## Failure Summary
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsNone_CharArrayWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<true> but was:<false>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsNone_StringWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<true> but was:<false>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsAny_StringCharArrayWithBadSupplementaryChars`: junit.framework.AssertionFailedError: expected:<false> but was:<true>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testIndexOfAnyBut_StringStringWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<2> but was:<3>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsAny_StringWithBadSupplementaryChars`: junit.framework.AssertionFailedError: expected:<false> but was:<true>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testIndexOfAny_StringCharArrayWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<2> but was:<0>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testIndexOfAnyBut_StringCharArrayWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<2> but was:<3>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsNone_StringWithBadSupplementaryChars`: junit.framework.AssertionFailedError: expected:<true> but was:<false>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testIndexOfAny_StringStringWithSupplementaryChars`: junit.framework.AssertionFailedError: expected:<2> but was:<0>
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest::testContainsNone_CharArrayWithBadSupplementaryChars`: junit.framework.AssertionFailedError: expected:<true> but was:<false>

## Suspicious Frames
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testContainsNone_CharArrayWithSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:327`
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testContainsNone_StringWithSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:381`
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testContainsAny_StringCharArrayWithBadSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:138`
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testIndexOfAnyBut_StringStringWithSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:616`
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testContainsAny_StringWithBadSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:186`
- `org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.testIndexOfAny_StringCharArrayWithSupplementaryChars` at `StringUtilsEqualsIndexOfTest.java:528`
- `org.apache.commons.lang3.exception.ExceptionContext.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.text.FormatFactory.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.ArrayUtils.` at `org/apache/commons/lang3/ArrayUtils.java:3279`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic case of incorrect handling of Unicode supplementary characters in a string processing algorithm. The implementation uses char-based iteration, which is fundamentally flawed for characters outside the Basic Multilingual Plane. This is an algorithmic error in the procedure.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `7.603s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the loop in containsNone to use Character.codePointAt(cs, i) and increment the index by Character.charCount(cp) instead of 1, and compare code points instead of chars.

### Turn 1

**Hypothesis.** The StringUtils methods (like containsAny, containsNone, indexOfAny) are manually iterating over characters in the input strings using char-based logic (e.g., charAt), which fails to correctly handle Unicode supplementary characters represented as surrogate pairs (two chars). The implementation likely treats each surrogate as an independent character, leading to incorrect matches or mismatches when a surrogate pair is split or partially matched.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for StringUtils.containsAny and related methods will show a loop that iterates over the string using charAt(i) and compares individual chars, failing to use Character.isSupplementaryCodePoint or Character.codePointAt to correctly identify and process full Unicode characters.

**Probe.** `source` `org.apache.commons.lang3.StringUtils:1670-1720`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.StringUtils",
  "total_lines": 6152,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   1670:      * @return true if it contains none of the invalid chars, or is null\n   1671:      * @since 2.0\n   1672:      */\n   1673:     public static boolean containsNone(CharSequence cs, char[] searchChars) {\n*  1674:         if (cs == null || searchChars == null) {\n   1675:             return true;\n   1676:         }\n*  1677:         int csLen = cs.length();\n*  1678:         int searchLen = searchChars.length;\n*  1679:         for (int i = 0; i < csLen; i++) {\n*  1680:             char ch = cs.charAt(i);\n*  1681:             for (int j = 0; j < searchLen; j++) {\n*  1682:                 if (searchChars[j] == ch) {\n   1683:                             // missing low surrogate, fine, like String.indexOf(String)\n   1684:                         // ch is in the Basic Multilingual Plane\n*  1685:                         return false;\n   1686:                 }\n   1687:             }\n   1688:         }\n*  1689:         return true;\n   1690:     }\n   1691: \n   1692:     /**\n   1693:      * <p>Checks that the CharSequence does not contain certain characters.</p>\n   1694:      *\n   1695:      * <p>A <code>null</code> CharSequence will return <code>true</code>.\n   1696:      * A <code>null</code> invalid character array will return <code>true</code>.\n   1697:      * An empty String (\"\") always returns true.</p>\n   1698:      *\n   1699:      * <pre>\n   1700:      * StringUtils.containsNone(null, *)       = true\n   1701:      * StringUtils.containsNone(*, null)       = true\n   1702:      * StringUtils.containsNone(\"\", *)         = true\n   1703:      * StringUtils.containsNone(\"ab\", \"\")      = true\n   1704:      * StringUtils.containsNone(\"abab\", \"xyz\") = true\n   1705:      * StringUtils.containsNone(\"ab1\", \"xyz\")  = true\n   1706:      * StringUtils.co
... [truncated — full observation was 2656 chars]
```

_4.359s_

### Turn 2

**Hypothesis.** The StringUtils.containsNone method iterates over the CharSequence using charAt(i), which treats each 16-bit char independently. When a supplementary character (represented as a surrogate pair) is present, the method incorrectly compares each surrogate against the search characters, leading to false positives or negatives. The fix requires using Character.codePointAt(cs, i) and Character.isSupplementaryCodePoint(cp) to correctly process full Unicode characters.

**Verdict on previous experiment.** `supported` (quote verified)
> for (int i = 0; i < csLen; i++) { char ch = cs.charAt(i); for (int j = 0; j < searchLen; j++) { if (searchChars[j] == ch) {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve replacing the char-based loop with a code-point-based loop using Character.codePointAt and Character.charCount to correctly skip or process surrogate pairs.

**Concluded**: `Algorithm/Method`

_3.244s_
