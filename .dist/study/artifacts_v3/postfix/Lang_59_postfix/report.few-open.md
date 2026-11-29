# Defects4J ODC Classification Report: Lang-59

- Version: `59b`
- Work directory: `C:\d4j-work\study-work\postfix\Lang_59b`
- Generated: `2026-11-27T22:23:29+00:00`

## Failure Summary
- `org.apache.commons.lang.text.StrBuilderAppendInsertTest::testLang299`: java.lang.StringIndexOutOfBoundsException: offset 0, count 3, length 1

## Suspicious Frames
- `org.apache.commons.lang.text.StrBuilder.appendFixedWidthPadRight` at `StrBuilder.java:884`
- `org.apache.commons.lang.exception.Nestable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.mutable.Mutable.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The fix corrects the parameters passed to the 'getChars' method. The original code incorrectly used 'strLen' as the end index for copying, which exceeded the allocated buffer size when the string was longer than the requested width. Changing this to 'width' correctly implements the intended truncation behavior. This is a classic correction of an algorithm's logic for handling data bounds.

## ODC Attribute Mapping (Optional)
- Qualifier: `Incorrect`
