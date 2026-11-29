# Defects4J ODC Classification Report: Lang-37

- Version: `37b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_37b`
- Generated: `2026-11-27T22:01:04+00:00`

## Failure Summary
- `org.apache.commons.lang3.ArrayUtilsAddTest::testJira567`: java.lang.ArrayStoreException: arraycopy: type mismatch: can not copy java.lang.Long[] into java.lang.Integer[]

## Suspicious Frames
- `org.apache.commons.lang3.ArrayUtils.addAll` at `ArrayUtils.java:2962`
- `org.apache.commons.lang3.exception.ExceptionContext.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.text.FormatFactory.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The bug is caused by the lack of validation regarding the compatibility of the component types of the two input arrays before attempting to copy them into a new array. The fix requires adding a check to ensure the types are compatible, which is a classic 'Checking' defect type as defined by ODC (missing validation of parameters or data).

## ODC Attribute Mapping (Optional)
- Qualifier: `Missing`
