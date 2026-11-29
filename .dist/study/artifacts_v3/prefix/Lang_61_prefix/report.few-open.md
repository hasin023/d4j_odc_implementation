# Defects4J ODC Classification Report: Lang-61

- Version: `61b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_61b`
- Generated: `2026-11-27T22:26:04+00:00`

## Failure Summary
- `org.apache.commons.lang.text.StrBuilderTest::testIndexOfLang294`: junit.framework.AssertionFailedError: expected:<-1> but was:<6>
- `org.apache.commons.lang.text.StrBuilderTest::testLang294`: java.lang.ArrayIndexOutOfBoundsException: arraycopy: length -6 is negative

## Suspicious Frames
- `org.apache.commons.lang.text.StrBuilder.deleteImpl` at `StrBuilder.java:1114`
- `org.apache.commons.lang.text.StrBuilder.deleteAll` at `StrBuilder.java:1188`
- `org.apache.commons.lang.exception.Nestable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.text.StrMatcher.` at `org/apache/commons/lang/text/StrMatcher.java:216`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The bug is caused by missing validation of the indices used in the delete operation. The deleteImpl method performs a System.arraycopy without checking if the calculated indices are within the bounds of the buffer, which is a classic 'Checking' defect where the code fails to validate parameters or data before performing an operation that relies on them being valid.

## ODC Attribute Mapping (Optional)
- Qualifier: `Missing`
