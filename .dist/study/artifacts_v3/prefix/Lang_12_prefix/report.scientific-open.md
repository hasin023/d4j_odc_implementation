# Defects4J ODC Classification Report: Lang-12

- Version: `12b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_12b`
- Generated: `2026-11-27T17:30:17+00:00`

## Failure Summary
- `org.apache.commons.lang3.RandomStringUtilsTest::testExceptions`: java.lang.ArrayIndexOutOfBoundsException: Index 1255094914 out of bounds for length 0
- `org.apache.commons.lang3.RandomStringUtilsTest::testLANG805`: java.lang.ArrayIndexOutOfBoundsException: Index 2082536530 out of bounds for length 1

## Suspicious Frames
- `org.apache.commons.lang3.RandomStringUtils.random` at `RandomStringUtils.java:248`
- `org.apache.commons.lang3.RandomStringUtils.random` at `RandomStringUtils.java:321`
- `org.apache.commons.lang3.builder.Builder.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.concurrent.ConcurrentInitializer.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.exception.ExceptionContext.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.text.FormatFactory.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.time.DateParser.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.time.DatePrinter.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a missing validation of input data (the 'chars' array). The ODC taxonomy defines 'Checking' as 'Errors caused by missing or incorrect validation of parameters or data in conditional statements'. This fits perfectly.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `15.188s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: if (chars != null && chars.length == 0) { throw new IllegalArgumentException("The chars array must not be empty"); }

### Turn 1

**Hypothesis.** The method RandomStringUtils.random(int, int, int, boolean, boolean, char[], Random) fails because it does not validate that the provided 'chars' array is non-empty when 'chars' is not null, leading to an ArrayIndexOutOfBoundsException when attempting to access it.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The source code for RandomStringUtils.random will show that there is no check for 'chars.length == 0' before the code attempts to access the 'chars' array, and the fix will involve adding this validation.

**Probe.** `source` `org.apache.commons.lang3.RandomStringUtils`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.RandomStringUtils",
  "total_lines": 324,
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
      "executed_lines": 1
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
      "executed_lines": 1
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
      "end_line": 282,
      "signature": "public static String random(int count, int start, int end, boolean letters, boolean numbers,",
      "executed_lines": 11
    },
    {
      "line": 298,
      "end_line": 303,
      "signature": "public static String random(int count, String chars) {",
      "executed_lines": 0
    
... [truncated — full observation was 2262 chars]
```

_7.145s_

### Turn 2

**Hypothesis.** The method RandomStringUtils.random(int, char...) calls the internal random method with 'chars.length' as the 'end' parameter. When 'chars' is empty, 'end' is 0. The internal method then uses 'end' to calculate a range, and if 'chars' is not null, it attempts to access 'chars[random.nextInt(gap) + start]'. If 'chars' is empty, this access is invalid, causing an ArrayIndexOutOfBoundsException. The fix is to add a check for 'chars.length == 0' in the public method or the internal method.

**Verdict on previous experiment.** `supported` (quote verified)
> public static String random(int count, char... chars) {

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The internal method 'random(int, int, int, boolean, boolean, char[], Random)' will lack a check for 'chars.length == 0' when 'chars' is not null, and the fix will be to add this validation.

**Probe.** `source` `org.apache.commons.lang3.RandomStringUtils:223-282`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.RandomStringUtils",
  "total_lines": 324,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    223:     public static String random(int count, int start, int end, boolean letters, boolean numbers,\n    224:                                 char[] chars, Random random) {\n*   225:         if (count == 0) {\n    226:             return \"\";\n*   227:         } else if (count < 0) {\n*   228:             throw new IllegalArgumentException(\"Requested random string length \" + count + \" is less than 0.\");\n    229:         }\n    230: \n*   231:         if (start == 0 && end == 0) {\n*   232:                 if (!letters && !numbers) {\n*   233:                     end = Integer.MAX_VALUE;\n    234:                 } else {\n    235:                     end = 'z' + 1;\n    236:                     start = ' ';                \n    237:                 }\n    238:         }\n    239: \n*   240:         char[] buffer = new char[count];\n*   241:         int gap = end - start;\n    242: \n*   243:         while (count-- != 0) {\n    244:             char ch;\n*   245:             if (chars == null) {\n    246:                 ch = (char) (random.nextInt(gap) + start);\n    247:             } else {\n*   248:                 ch = chars[random.nextInt(gap) + start];\n    249:             }\n    250:             if (letters && Character.isLetter(ch)\n    251:                     || numbers && Character.isDigit(ch)\n    252:                     || !letters && !numbers) {\n    253:                 if(ch >= 56320 && ch <= 57343) {\n    254:                     if(count == 0) {\n    255:                         count++;\n    256:                     } else {\n    257:                         // low surrogate, insert high surrogate after putting it in\n    258:                         buffer[count] = ch;\n    259:                         count--;\n    260:                         buffer[coun
... [truncated — full observation was 3057 chars]
```

_3.14s_

### Turn 3

**Hypothesis.** The method RandomStringUtils.random(int, int, int, boolean, boolean, char[], Random) fails because it does not validate that the provided 'chars' array is non-empty when 'chars' is not null. Specifically, when 'chars' is provided, 'gap' is calculated as 'end - start' (which is 'chars.length - 0' in the public method), and 'random.nextInt(gap) + start' is used as an index into 'chars'. If 'chars' is empty, 'gap' is 0, 'random.nextInt(0)' throws an IllegalArgumentException, or if 'gap' is positive but 'start' is large, it causes an ArrayIndexOutOfBoundsException. The fix is to add a check for 'chars.length == 0' and throw an IllegalArgumentException.

**Verdict on previous experiment.** `supported` (quote verified)
> ch = chars[random.nextInt(gap) + start];

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** Adding a check 'if (chars != null && chars.length == 0) { throw new IllegalArgumentException(...); }' at the beginning of the method will prevent the ArrayIndexOutOfBoundsException.

**Concluded**: `Checking`

_4.903s_
