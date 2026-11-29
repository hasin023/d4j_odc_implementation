# Defects4J ODC Classification Report: Lang-11

- Version: `11b`
- Work directory: `.dist/study/work_v2/prefix/Lang_11b`
- Generated: `2026-11-27T17:25:06+00:00`

## Failure Summary
- `org.apache.commons.lang3.RandomStringUtilsTest::testLANG807`: junit.framework.AssertionFailedError: Message (bound must be positive) must contain 'start'

## Suspicious Frames
- `org.apache.commons.lang3.RandomStringUtilsTest.testLANG807` at `RandomStringUtilsTest.java:139`
- `org.apache.commons.lang3.builder.Builder.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.concurrent.ConcurrentInitializer.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.exception.ExceptionContext.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.text.FormatFactory.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.time.DateParser.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.time.DatePrinter.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.RandomStringUtils.` at `org/apache/commons/lang3/RandomStringUtils.java:43`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic missing validation check. The code performs a calculation (end - start) and uses it as a bound for a random number generator without verifying the input parameters, leading to an unhelpful exception from the JDK. Adding a check for 'end <= start' is a standard 'Checking' fix.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `7.094s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: if (end <= start) { throw new IllegalArgumentException("Parameter end (" + end + ") must be greater than start (" + start + ")"); }

### Turn 1

**Hypothesis.** The RandomStringUtils.random method does not validate that the 'end' parameter is greater than the 'start' parameter before passing the difference to Random.nextInt(n), causing an unhelpful IllegalArgumentException from the JDK instead of a descriptive one from the library.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The source code for RandomStringUtils.random will show a call to Random.nextInt(end - start) without a preceding check that end > start.

**Probe.** `source` `org.apache.commons.lang3.RandomStringUtils`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.RandomStringUtils",
  "total_lines": 331,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 53,
      "end_line": 55,
      "signature": "public RandomStringUtils() {",
      "executed_lines": 0
    },
    {
      "line": 68,
      "end_line": 70,
      "signature": "public static String random(int count) {",
      "executed_lines": 0
    },
    {
      "line": 82,
      "end_line": 84,
      "signature": "public static String randomAscii(int count) {",
      "executed_lines": 0
    },
    {
      "line": 96,
      "end_line": 98,
      "signature": "public static String randomAlphabetic(int count) {",
      "executed_lines": 0
    },
    {
      "line": 110,
      "end_line": 112,
      "signature": "public static String randomAlphanumeric(int count) {",
      "executed_lines": 0
    },
    {
      "line": 124,
      "end_line": 126,
      "signature": "public static String randomNumeric(int count) {",
      "executed_lines": 0
    },
    {
      "line": 142,
      "end_line": 144,
      "signature": "public static String random(int count, boolean letters, boolean numbers) {",
      "executed_lines": 0
    },
    {
      "line": 162,
      "end_line": 164,
      "signature": "public static String random(int count, int start, int end, boolean letters, boolean numbers) {",
      "executed_lines": 1
    },
    {
      "line": 186,
      "end_line": 188,
      "signature": "public static String random(int count, int start, int end, boolean letters, boolean numbers, char... chars) {",
      "executed_lines": 0
    },
    {
      "line": 223,
      "end_line": 289,
      "signature": "public static String random(int count, int start, int end, boolean letters, boolean numbers,",
      "executed_lines": 9
    },
    {
      "line": 305,
      "end_line": 310,
      "signature": "public static String random(int count, String chars) {",
      "executed_lines": 0
    }
... [truncated — full observation was 2261 chars]
```

_2.043s_

### Turn 2

**Hypothesis.** The RandomStringUtils.random method does not validate that the 'end' parameter is greater than the 'start' parameter before passing the difference to Random.nextInt(n), causing an unhelpful IllegalArgumentException from the JDK instead of a descriptive one from the library.

**Verdict on previous experiment.** `supported` (quote verified)
> public static String random(int count, int start, int end, boolean letters, boolean numbers) {

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The implementation of the random method at lines 223-289 will show that it calculates the range without checking if end > start.

**Probe.** `source` `org.apache.commons.lang3.RandomStringUtils:223-289`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.RandomStringUtils",
  "total_lines": 331,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    223:     public static String random(int count, int start, int end, boolean letters, boolean numbers,\n    224:                                 char[] chars, Random random) {\n*   225:         if (count == 0) {\n    226:             return \"\";\n*   227:         } else if (count < 0) {\n    228:             throw new IllegalArgumentException(\"Requested random string length \" + count + \" is less than 0.\");\n    229:         }\n*   230:         if (chars != null && chars.length == 0) {\n    231:             throw new IllegalArgumentException(\"The chars array must not be empty\");\n    232:         }\n    233: \n*   234:         if (start == 0 && end == 0) {\n    235:             if (chars != null) {\n    236:                 end = chars.length;\n    237:             } else {\n    238:                 if (!letters && !numbers) {\n    239:                     end = Integer.MAX_VALUE;\n    240:                 } else {\n    241:                     end = 'z' + 1;\n    242:                     start = ' ';                \n    243:                 }\n    244:             }\n    245:         }\n    246: \n*   247:         char[] buffer = new char[count];\n*   248:         int gap = end - start;\n    249: \n*   250:         while (count-- != 0) {\n    251:             char ch;\n*   252:             if (chars == null) {\n*   253:                 ch = (char) (random.nextInt(gap) + start);\n    254:             } else {\n    255:                 ch = chars[random.nextInt(gap) + start];\n    256:             }\n    257:             if (letters && Character.isLetter(ch)\n    258:                     || numbers && Character.isDigit(ch)\n    259:                     || !letters && !numbers) {\n    260:                 if(ch >= 56320 && ch <= 57343) {\n    261:                     if(count == 0)
... [truncated — full observation was 3378 chars]
```

_1.683s_

### Turn 3

**Hypothesis.** The RandomStringUtils.random method fails to validate that the 'end' parameter is greater than the 'start' parameter. This causes the 'gap' variable to be zero or negative, which leads to an IllegalArgumentException from Random.nextInt(gap) when gap <= 0. The fix is to add a check that ensures end > start and throws a descriptive IllegalArgumentException.

**Verdict on previous experiment.** `supported` (quote verified)
> int gap = end - start;

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** Adding a check 'if (end <= start) throw new IllegalArgumentException(...)' before line 248 will resolve the issue and satisfy the test's requirement for a descriptive error message.

**Concluded**: `Checking`

_3.368s_
