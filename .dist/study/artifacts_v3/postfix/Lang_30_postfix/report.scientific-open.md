# Defects4J ODC Classification Report: Lang-30

- Version: `30b`
- Work directory: `C:\d4j-work\study-work\postfix\Lang_30b`
- Generated: `2026-11-27T18:01:38+00:00`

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
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic algorithmic error where the procedure for matching characters fails to account for the multi-char representation of Unicode supplementary characters. The fix requires changing the algorithm to correctly validate surrogate pairs.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `7.467s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the loop in containsAny to correctly check for surrogate pairs by verifying the low surrogate when a high surrogate is found, and ensure the logic handles the end of the string/array correctly.

### Turn 1

**Hypothesis.** The StringUtils methods (like containsAny, containsNone, indexOfAny) are failing because they treat Unicode supplementary characters (represented as surrogate pairs in Java) as two independent characters. When a high surrogate is encountered, the current implementation does not verify if the subsequent low surrogate matches the corresponding part of the search pattern, leading to incorrect partial matches or mismatches.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for StringUtils.containsAny will show a loop that iterates over characters of the input string and compares them individually against the search characters without checking for surrogate pairs.

**Probe.** `source` `org.apache.commons.lang3.StringUtils`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.StringUtils",
  "total_lines": 6152,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 169,
      "end_line": 171,
      "signature": "public StringUtils() {",
      "executed_lines": 0
    },
    {
      "line": 193,
      "end_line": 195,
      "signature": "public static boolean isEmpty(CharSequence cs) {",
      "executed_lines": 1
    },
    {
      "line": 211,
      "end_line": 213,
      "signature": "public static boolean isNotEmpty(CharSequence cs) {",
      "executed_lines": 0
    },
    {
      "line": 230,
      "end_line": 241,
      "signature": "public static boolean isBlank(CharSequence cs) {",
      "executed_lines": 0
    },
    {
      "line": 259,
      "end_line": 261,
      "signature": "public static boolean isNotBlank(CharSequence cs) {",
      "executed_lines": 0
    },
    {
      "line": 288,
      "end_line": 290,
      "signature": "public static String trim(String str) {",
      "executed_lines": 0
    },
    {
      "line": 314,
      "end_line": 317,
      "signature": "public static String trimToNull(String str) {",
      "executed_lines": 0
    },
    {
      "line": 340,
      "end_line": 342,
      "signature": "public static String trimToEmpty(String str) {",
      "executed_lines": 0
    },
    {
      "line": 368,
      "end_line": 370,
      "signature": "public static String strip(String str) {",
      "executed_lines": 0
    },
    {
      "line": 395,
      "end_line": 401,
      "signature": "public static String stripToNull(String str) {",
      "executed_lines": 0
    },
    {
      "line": 425,
      "end_line": 427,
      "signature": "public static String stripToEmpty(String str) {",
      "executed_lines": 0
    },
    {
      "line": 455,
      "end_line": 461,
      "signature": "public static String strip(String str, String stripChars) {",
      "executed_lines": 0
    },
    {
      "line": 487,
      "en
... [truncated — full observation was 27430 chars]
```

_2.153s_

### Turn 2

**Hypothesis.** The StringUtils methods (like containsAny, containsNone, indexOfAny) are failing because they treat Unicode supplementary characters (represented as surrogate pairs in Java) as two independent characters. When a high surrogate is encountered, the current implementation does not verify if the subsequent low surrogate matches the corresponding part of the search pattern, leading to incorrect partial matches or mismatches.

**Verdict on previous experiment.** `supported` (quote verified)
> public static boolean containsAny(CharSequence cs, char[] searchChars) {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for StringUtils.containsAny will show a loop that iterates over characters of the input string and compares them individually against the search characters without checking for surrogate pairs.

**Probe.** `source` `org.apache.commons.lang3.StringUtils:1443-1468`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.StringUtils",
  "total_lines": 6152,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   1443:     public static boolean containsAny(CharSequence cs, char[] searchChars) {\n*  1444:         if (isEmpty(cs) || ArrayUtils.isEmpty(searchChars)) {\n   1445:             return false;\n   1446:         }\n*  1447:         int csLength = cs.length();\n*  1448:         int searchLength = searchChars.length;\n*  1449:         int csLast = csLength - 1;\n*  1450:         int searchLast = searchLength - 1;\n*  1451:         for (int i = 0; i < csLength; i++) {\n*  1452:             char ch = cs.charAt(i);\n*  1453:             for (int j = 0; j < searchLength; j++) {\n*  1454:                 if (searchChars[j] == ch) {\n*  1455:                     if (i < csLast && j < searchLast && ch >= Character.MIN_HIGH_SURROGATE && ch <= Character.MAX_HIGH_SURROGATE) {\n   1456:                             // missing low surrogate, fine, like String.indexOf(String)\n   1457:                         if (searchChars[j + 1] == cs.charAt(i + 1)) {\n   1458:                             return true;\n   1459:                         }\n   1460:                     } else {\n   1461:                         // ch is in the Basic Multilingual Plane\n*  1462:                         return true;\n   1463:                     }\n   1464:                 }\n   1465:             }\n   1466:         }\n*  1467:         return false;\n   1468:     }"
}
```

_2.073s_

### Turn 3

**Hypothesis.** The current implementation of containsAny incorrectly handles supplementary characters because it returns true as soon as a high surrogate matches, without verifying if the low surrogate also matches, or it fails to account for cases where the high surrogate is the last character in the search array. The logic at lines 1455-1462 is flawed because it returns true for any high surrogate match without ensuring the full surrogate pair is matched correctly.

**Verdict on previous experiment.** `supported` (quote verified)
> if (i < csLast && j < searchLast && ch >= Character.MIN_HIGH_SURROGATE && ch <= Character.MAX_HIGH_SURROGATE) {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve modifying the loop logic to correctly identify and validate surrogate pairs, ensuring that a high surrogate match is only considered a full match if the subsequent low surrogate also matches the corresponding character in the search sequence.

**Concluded**: `Algorithm/Method`

_3.239s_
