# Defects4J ODC Classification Report: Lang-62

- Version: `62b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_62b`
- Generated: `2026-11-27T21:07:15+00:00`

## Failure Summary
- `org.apache.commons.lang.EntitiesTest::testNumberOverflow`: junit.framework.ComparisonFailure: expected:<[&#12345678;]> but was:<[慎]>

## Suspicious Frames
- `org.apache.commons.lang.EntitiesTest.doTestUnescapeEntity` at `EntitiesTest.java:101`
- `org.apache.commons.lang.EntitiesTest.testNumberOverflow` at `EntitiesTest.java:201`
- `org.apache.commons.lang.exception.Nestable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.IntHashMap.` at `org/apache/commons/lang/IntHashMap.java:268`
- `org.apache.commons.lang.Entities.` at `org/apache/commons/lang/Entities.java:701`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic missing validation check. The code parses a numeric entity and immediately casts it to a char. When the number is too large (like 12345678), the cast results in an incorrect character. The fix is to check if the value is within the valid range [0, 0xFFFF] before casting.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `13.279s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: if (entityValue > 0xFFFF) { buf.append('&'); buf.append(entityName); buf.append(';'); } else { buf.append((char) (entityValue)); }

### Turn 1

**Hypothesis.** The `Entities.unescape` method attempts to parse numeric character references (like `&#12345678;`) into characters without checking if the parsed integer value exceeds the maximum valid character value (0xFFFF), leading to an incorrect character conversion instead of returning the original string.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The `Entities.unescape` method (or the method it calls to parse numeric entities) will lack a conditional check that validates if the parsed integer value is within the range [0, 0xFFFF] before attempting to cast it to a char.

**Probe.** `source` `Entities`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang.Entities",
  "total_lines": 947,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 387,
      "end_line": 391,
      "signature": "static void fillWithHtml40Entities(Entities entities) {",
      "executed_lines": 4
    },
    {
      "line": 400,
      "end_line": 400,
      "signature": "void add(String name, int value);",
      "executed_lines": 0
    },
    {
      "line": 408,
      "end_line": 408,
      "signature": "String name(int value);",
      "executed_lines": 0
    },
    {
      "line": 416,
      "end_line": 416,
      "signature": "int value(String name);",
      "executed_lines": 0
    },
    {
      "line": 426,
      "end_line": 429,
      "signature": "public void add(String name, int value) {",
      "executed_lines": 0
    },
    {
      "line": 434,
      "end_line": 436,
      "signature": "public String name(int value) {",
      "executed_lines": 0
    },
    {
      "line": 441,
      "end_line": 447,
      "signature": "public int value(String name) {",
      "executed_lines": 0
    },
    {
      "line": 458,
      "end_line": 461,
      "signature": "public void add(String name, int value) {",
      "executed_lines": 0
    },
    {
      "line": 466,
      "end_line": 468,
      "signature": "public String name(int value) {",
      "executed_lines": 0
    },
    {
      "line": 473,
      "end_line": 479,
      "signature": "public int value(String name) {",
      "executed_lines": 0
    },
    {
      "line": 486,
      "end_line": 489,
      "signature": "public HashEntityMap() {",
      "executed_lines": 0
    },
    {
      "line": 496,
      "end_line": 499,
      "signature": "public TreeEntityMap() {",
      "executed_lines": 0
    },
    {
      "line": 509,
      "end_line": 514,
      "signature": "public String name(int value) {",
      "executed_lines": 0
    },
    {
      "line": 522,
      "end_line": 527,
      "sig
... [truncated — full observation was 5047 chars]
```

_5.494s_

### Turn 2

**Hypothesis.** The `Entities.unescape` method parses numeric character references without validating if the parsed integer value is within the valid character range (0xFFFF), causing it to incorrectly convert large numbers into characters.

**Verdict on previous experiment.** `supported` (quote verified)
> public String unescape(String str) {

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The `unescape` method will contain a loop or parsing logic that converts the numeric string to an integer and immediately casts it to a char without checking if the integer is > 0xFFFF.

**Probe.** `source` `Entities:813-870`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang.Entities",
  "total_lines": 947,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    813:     public String unescape(String str) {\n*   814:         int firstAmp = str.indexOf('&');\n*   815:         if (firstAmp < 0) {\n    816:             return str;\n    817:         }\n    818: \n*   819:         StringBuffer buf = new StringBuffer(str.length());\n*   820:         buf.append(str.substring(0, firstAmp));\n*   821:         for (int i = firstAmp; i < str.length(); ++i) {\n*   822:             char ch = str.charAt(i);\n*   823:             if (ch == '&') {\n*   824:                 int semi = str.indexOf(';', i + 1);\n*   825:                 if (semi == -1) {\n    826:                     buf.append(ch);\n    827:                     continue;\n    828:                 }\n*   829:                 int amph = str.indexOf('&', i + 1);\n*   830:                 if( amph != -1 && amph < semi ) {\n    831:                     // Then the text looks like &...&...;\n    832:                     buf.append(ch);\n    833:                     continue;\n    834:                 }\n*   835:                 String entityName = str.substring(i + 1, semi);\n    836:                 int entityValue;\n*   837:                 if (entityName.length() == 0) {\n    838:                     entityValue = -1;\n*   839:                 } else if (entityName.charAt(0) == '#') {\n*   840:                     if (entityName.length() == 1) {\n    841:                         entityValue = -1;\n    842:                     } else {\n*   843:                         char charAt1 = entityName.charAt(1);\n    844:                         try {\n*   845:                             if (charAt1 == 'x' || charAt1=='X') {\n    846:                                 entityValue = Integer.valueOf(entityName.substring(2), 16).intValue();\n    847:                             } else {\n*   848:                       
... [truncated — full observation was 2977 chars]
```

_4.361s_

### Turn 3

**Hypothesis.** The `Entities.unescape` method parses numeric character references into integers and casts them directly to `char` at line 862 without checking if the value exceeds the maximum valid character value (0xFFFF), causing overflow and incorrect character conversion for large numeric entities.

**Verdict on previous experiment.** `supported` (quote verified)
> buf.append((char) (entityValue));

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** Adding a check `if (entityValue > 0xFFFF)` before the `buf.append((char) (entityValue))` line will prevent the incorrect conversion and allow the original string to be preserved, fixing the test failure.

**Concluded**: `Checking`

_3.424s_
