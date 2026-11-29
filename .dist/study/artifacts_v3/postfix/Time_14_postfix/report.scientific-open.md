# Defects4J ODC Classification Report: Time-14

- Version: `14b`
- Work directory: `C:\d4j-work\study-work\postfix\Time_14b`
- Generated: `2026-11-27T08:39:32+00:00`

## Failure Summary
- `org.joda.time.TestMonthDay_Basics::testPlusMonths_int_negativeFromLeap`: org.joda.time.IllegalFieldValueException: Value 29 for dayOfMonth must be in the range [1,28]
- `org.joda.time.TestMonthDay_Basics::testMinusDays_int_negativeFromLeap`: org.joda.time.IllegalFieldValueException: Value 29 for dayOfMonth must be in the range [1,28]
- `org.joda.time.TestMonthDay_Basics::testPlusMonths_int_fromLeap`: org.joda.time.IllegalFieldValueException: Value 29 for dayOfMonth must be in the range [1,28]
- `org.joda.time.TestMonthDay_Basics::testPlusMonths_int_negativeEndOfMonthAdjust`: junit.framework.AssertionFailedError: expected:<--02-29> but was:<--02-28>
- `org.joda.time.TestMonthDay_Basics::testMinusMonths_int_endOfMonthAdjust`: junit.framework.AssertionFailedError: expected:<--02-29> but was:<--02-28>
- `org.joda.time.TestMonthDay_Basics::testMinusMonths_int_negativeFromLeap`: org.joda.time.IllegalFieldValueException: Value 29 for dayOfMonth must be in the range [1,28]
- `org.joda.time.TestMonthDay_Basics::testMinusMonths_int_fromLeap`: org.joda.time.IllegalFieldValueException: Value 29 for dayOfMonth must be in the range [1,28]
- `org.joda.time.TestMonthDay_Basics::testPlusDays_int_fromLeap`: org.joda.time.IllegalFieldValueException: Value 29 for dayOfMonth must be in the range [1,28]

## Suspicious Frames
- `org.joda.time.field.FieldUtils.verifyValueBounds` at `FieldUtils.java:220`
- `org.joda.time.field.PreciseDurationDateTimeField.set` at `PreciseDurationDateTimeField.java:78`
- `org.joda.time.chrono.BasicMonthOfYearDateTimeField.add` at `BasicMonthOfYearDateTimeField.java:213`
- `org.joda.time.MonthDay.withFieldAdded` at `MonthDay.java:519`
- `org.joda.time.MonthDay.plusMonths` at `MonthDay.java:592`
- `org.joda.time.field.BaseDateTimeField.add` at `BaseDateTimeField.java:324`
- `org.joda.time.MonthDay.minusDays` at `MonthDay.java:672`
- `org.joda.time.MonthDay.minusMonths` at `MonthDay.java:652`
- `org.joda.time.MonthDay.plusDays` at `MonthDay.java:612`
- `org.joda.time.Chronology.` at `org/joda/time/Chronology.java:63`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The `add` method for `ReadablePartial` is fundamentally flawed for `MonthDay` objects representing February 29th because it forces them into a non-leap year (1970) during the conversion to `instant`. This is an algorithmic error in how the partial is processed. The fix is to implement a direct arithmetic path for `MonthDay` that avoids this invalid conversion.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `312.004s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: In BasicMonthOfYearDateTimeField.add(ReadablePartial, int, int[], int), add a check for MonthDay (or similar partials) that performs the month addition directly on the values array instead of converting to an instant.

### Turn 1

**Hypothesis.** The bug occurs because BasicMonthOfYearDateTimeField.add() attempts to perform arithmetic on a MonthDay object by converting it to a full instant (using a default year), which fails when the MonthDay is February 29th because the default year is not a leap year. The fix implements a specialized path for MonthDay that performs month arithmetic directly on the month field without converting to an instant, thus avoiding the invalid date validation.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code of BasicMonthOfYearDateTimeField.add() will show that it currently relies on converting the partial to a long instant, which triggers the validation error when the date is February 29th, and the fix will introduce a new branch that handles month arithmetic for MonthDay objects without this conversion.

**Probe.** `source` `org.joda.time.chrono.BasicMonthOfYearDateTimeField#add`

**Observation.**

```json
{
  "class_name": "org.joda.time.chrono.BasicMonthOfYearDateTimeField",
  "total_lines": 361,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "     91:     public long add(long instant, int months) {\n*    92:         if (months == 0) {\n     93:             return instant; // the easy case\n     94:         }\n     95:         //\n     96:         // Save time part first.\n     97:         //\n*    98:         long timePart = iChronology.getMillisOfDay(instant);\n     99:         //\n    100:         //\n    101:         // Get this year and month.\n    102:         //\n*   103:         int thisYear = iChronology.getYear(instant);\n*   104:         int thisMonth = iChronology.getMonthOfYear(instant, thisYear);\n    105:         // ----------------------------------------------------------\n    106:         //\n    107:         // Do not refactor without careful consideration.\n    108:         // Order of calculation is important.\n    109:         //\n    110:         int yearToUse;\n    111:         // Initially, monthToUse is zero-based\n*   112:         int monthToUse = thisMonth - 1 + months;\n*   113:         if (monthToUse >= 0) {\n*   114:             yearToUse = thisYear + (monthToUse / iMax);\n*   115:             monthToUse = (monthToUse % iMax) + 1;\n    116:         } else {\n    117:             yearToUse = thisYear + (monthToUse / iMax) - 1;\n    118:             monthToUse = Math.abs(monthToUse);\n    119:             int remMonthToUse = monthToUse % iMax;\n    120:             // Take care of the boundary condition\n    121:             if (remMonthToUse == 0) {\n    122:                 remMonthToUse = iMax;\n    123:             }\n    124:             monthToUse = iMax - remMonthToUse + 1;\n    125:             // Take care of the boundary condition\n    126:             if (monthToUse == 1) {\n    127:                 yearToUse += 1;\n    128:             }\n    129:         }\n    130:         // En
... [truncated — full observation was 6061 chars]
```

_1.831s_

### Turn 2

**Hypothesis.** The bug is caused by the `add` method in `BasicMonthOfYearDateTimeField` converting a `MonthDay` (which lacks a year) into a full `instant` by setting its fields on a default `instant` (which defaults to year 1970). When the `MonthDay` is February 29th, setting the month to 2 and day to 29 on a non-leap year (1970) triggers an `IllegalFieldValueException` during the `set` operation, as February 29th is invalid in 1970. The fix is to handle `MonthDay` arithmetic directly without converting to an `instant`.

**Verdict on previous experiment.** `supported` (quote verified)
> instant = partial.getFieldType(i).getField(iChronology).set(instant, values[i]);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will introduce a special case in `add(ReadablePartial, int, int[], int)` that checks if the partial is a `MonthDay` (or similar) and performs the month arithmetic directly on the `values` array, bypassing the `instant` conversion logic.

**Concluded**: `Algorithm/Method`

_310.172s_
