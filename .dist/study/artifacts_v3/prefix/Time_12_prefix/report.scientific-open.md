# Defects4J ODC Classification Report: Time-12

- Version: `12b`
- Work directory: `C:\d4j-work\study-work\prefix\Time_12b`
- Generated: `2026-11-27T08:28:46+00:00`

## Failure Summary
- `org.joda.time.TestLocalDateTime_Constructors::testFactory_fromDateFields_beforeYearZero1`: junit.framework.AssertionFailedError: expected:<0000-02-03T04:05:06.007> but was:<0001-02-03T04:05:06.007>
- `org.joda.time.TestLocalDateTime_Constructors::testFactory_fromDateFields_beforeYearZero3`: junit.framework.AssertionFailedError: expected:<-0002-02-03T04:05:06.007> but was:<0003-02-03T04:05:06.007>
- `org.joda.time.TestLocalDateTime_Constructors::testFactory_fromCalendarFields_beforeYearZero1`: junit.framework.AssertionFailedError: expected:<0000-02-03T04:05:06.007> but was:<0001-02-03T04:05:06.007>
- `org.joda.time.TestLocalDateTime_Constructors::testFactory_fromCalendarFields_beforeYearZero3`: junit.framework.AssertionFailedError: expected:<-0002-02-03T04:05:06.007> but was:<0003-02-03T04:05:06.007>
- `org.joda.time.TestLocalDate_Constructors::testFactory_fromDateFields_beforeYearZero1`: junit.framework.AssertionFailedError: expected:<0000-02-03> but was:<0001-02-03>
- `org.joda.time.TestLocalDate_Constructors::testFactory_fromDateFields_beforeYearZero3`: junit.framework.AssertionFailedError: expected:<-0002-02-03> but was:<0003-02-03>
- `org.joda.time.TestLocalDate_Constructors::testFactory_fromCalendarFields_beforeYearZero1`: junit.framework.AssertionFailedError: expected:<0000-02-03> but was:<0001-02-03>
- `org.joda.time.TestLocalDate_Constructors::testFactory_fromCalendarFields_beforeYearZero3`: junit.framework.AssertionFailedError: expected:<-0002-02-03> but was:<0003-02-03>

## Suspicious Frames
- `org.joda.time.TestLocalDateTime_Constructors.testFactory_fromDateFields_beforeYearZero1` at `TestLocalDateTime_Constructors.java:155`
- `org.joda.time.TestLocalDateTime_Constructors.testFactory_fromDateFields_beforeYearZero3` at `TestLocalDateTime_Constructors.java:163`
- `org.joda.time.TestLocalDateTime_Constructors.testFactory_fromCalendarFields_beforeYearZero1` at `TestLocalDateTime_Constructors.java:117`
- `org.joda.time.TestLocalDateTime_Constructors.testFactory_fromCalendarFields_beforeYearZero3` at `TestLocalDateTime_Constructors.java:125`
- `org.joda.time.TestLocalDate_Constructors.testFactory_fromDateFields_beforeYearZero1` at `TestLocalDate_Constructors.java:147`
- `org.joda.time.TestLocalDate_Constructors.testFactory_fromDateFields_beforeYearZero3` at `TestLocalDate_Constructors.java:155`
- `org.joda.time.Chronology.` at `org/joda/time/Chronology.java:63`
- `org.joda.time.DateTimeField.` at `org/joda/time/DateTimeField.java:33`
- `org.joda.time.ReadWritableDateTime.` at `coverage: line_rate=1.00`
- `org.joda.time.ReadWritableInstant.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic case of an incorrect algorithm for date conversion. The code fails to account for the era, which is a fundamental part of the date representation in `java.util.Calendar`. The fix requires modifying the calculation logic (the algorithm) to correctly map the year based on the era.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `6.372s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: if (calendar.get(Calendar.ERA) == GregorianCalendar.BC) { yearOfEra = 1 - yearOfEra; }

### Turn 1

**Hypothesis.** The conversion from java.util.Calendar to Joda-Time objects (LocalDate/LocalDateTime) fails to correctly handle the BC era, resulting in an off-by-one or incorrect year calculation when the input calendar is in the BC era.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for LocalDate.fromCalendarFields or LocalDateTime.fromCalendarFields will show that it extracts the year from the Calendar object without checking the Calendar.ERA field, leading to an incorrect year value for BC dates.

**Probe.** `source` `org.joda.time.LocalDate`

**Observation.**

```json
{
  "class_name": "org.joda.time.LocalDate",
  "total_lines": 2102,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 123,
      "end_line": 125,
      "signature": "public static LocalDate now() {",
      "executed_lines": 0
    },
    {
      "line": 135,
      "end_line": 140,
      "signature": "public static LocalDate now(DateTimeZone zone) {",
      "executed_lines": 0
    },
    {
      "line": 150,
      "end_line": 155,
      "signature": "public static LocalDate now(Chronology chronology) {",
      "executed_lines": 0
    },
    {
      "line": 167,
      "end_line": 169,
      "signature": "public static LocalDate parse(String str) {",
      "executed_lines": 0
    },
    {
      "line": 178,
      "end_line": 180,
      "signature": "public static LocalDate parse(String str, DateTimeFormatter formatter) {",
      "executed_lines": 0
    },
    {
      "line": 206,
      "end_line": 216,
      "signature": "public static LocalDate fromCalendarFields(Calendar calendar) {",
      "executed_lines": 5
    },
    {
      "line": 239,
      "end_line": 249,
      "signature": "public static LocalDate fromDateFields(Date date) {",
      "executed_lines": 5
    },
    {
      "line": 260,
      "end_line": 262,
      "signature": "public LocalDate() {",
      "executed_lines": 0
    },
    {
      "line": 274,
      "end_line": 276,
      "signature": "public LocalDate(DateTimeZone zone) {",
      "executed_lines": 0
    },
    {
      "line": 288,
      "end_line": 290,
      "signature": "public LocalDate(Chronology chronology) {",
      "executed_lines": 0
    },
    {
      "line": 301,
      "end_line": 303,
      "signature": "public LocalDate(long instant) {",
      "executed_lines": 0
    },
    {
      "line": 315,
      "end_line": 317,
      "signature": "public LocalDate(long instant, DateTimeZone zone) {",
      "executed_lines": 0
    },
    {
      "line": 329,
      "end_line": 336,

... [truncated — full observation was 17003 chars]
```

_1.749s_

### Turn 2

**Hypothesis.** The method `LocalDate.fromCalendarFields` (and likely `LocalDateTime.fromCalendarFields`) does not account for the `Calendar.ERA` field when converting from a `java.util.Calendar` to a Joda-Time object, causing BC dates to be incorrectly interpreted as AD dates.

**Verdict on previous experiment.** `supported` (quote verified)
> public static LocalDate fromCalendarFields(Calendar calendar) {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The implementation of `fromCalendarFields` will show that it extracts the year using `calendar.get(Calendar.YEAR)` without checking `calendar.get(Calendar.ERA)`, which is necessary to correctly handle BC years.

**Probe.** `source` `org.joda.time.LocalDate:206-216`

**Observation.**

```json
{
  "class_name": "org.joda.time.LocalDate",
  "total_lines": 2102,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    206:     public static LocalDate fromCalendarFields(Calendar calendar) {\n*   207:         if (calendar == null) {\n    208:             throw new IllegalArgumentException(\"The calendar must not be null\");\n    209:         }\n*   210:         int yearOfEra = calendar.get(Calendar.YEAR);\n*   211:         return new LocalDate(\n    212:             yearOfEra,\n*   213:             calendar.get(Calendar.MONTH) + 1,\n*   214:             calendar.get(Calendar.DAY_OF_MONTH)\n    215:         );\n    216:     }"
}
```

_1.931s_

### Turn 3

**Hypothesis.** The method `fromCalendarFields` incorrectly assumes that `Calendar.YEAR` represents the absolute year, ignoring the `Calendar.ERA` field. When the era is `GregorianCalendar.BC`, the year should be adjusted (e.g., 1 BC is year 0, 2 BC is year -1).

**Verdict on previous experiment.** `supported` (quote verified)
> int yearOfEra = calendar.get(Calendar.YEAR);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve checking `calendar.get(Calendar.ERA)` and adjusting the `yearOfEra` value accordingly before passing it to the `LocalDate` constructor.

**Concluded**: `Algorithm/Method`

_2.691s_
