# Defects4J ODC Classification Report: Lang-61

- Version: `61b`
- Work directory: `C:\d4j-work\study-work\postfix\Lang_61b`
- Generated: `2026-11-27T22:26:08+00:00`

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
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The fix corrects the calculation of the search boundary 'len' in the indexOf method. The original code used 'thisBuf.length - strLen', which is incorrect because it searches beyond the active content of the StrBuilder (the 'size'). The fix changes this to 'size - strLen + 1', which correctly limits the search to the valid range of the buffer. This is a classic algorithm/method correction involving the logic of a search procedure.

## ODC Attribute Mapping (Optional)
- Qualifier: `Incorrect`
