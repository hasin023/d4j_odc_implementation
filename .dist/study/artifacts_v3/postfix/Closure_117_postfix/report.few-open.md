# Defects4J ODC Classification Report: Closure-117

- Version: `117b`
- Work directory: `.dist\study\work_v2\postfix\Closure_117b`
- Generated: `2026-11-29T09:41:50+00:00`

## Failure Summary
- `com.google.javascript.jscomp.TypeCheckTest::testIssue1047`: junit.framework.ComparisonFailure: expected:<...p never defined on C[2]> but was:<...p never defined on C[3.c2_]>

## Suspicious Frames
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:12265`
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:12244`
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:12180`
- `com.google.javascript.jscomp.TypeCheckTest.testIssue1047` at `TypeCheckTest.java:6852`
- `com.google.debugging.sourcemap.SourceMapConsumer.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapGenerator.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapSupplier.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapping.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMappingReversable.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CheckLevel.` at `com/google/javascript/jscomp/CheckLevel.java:30`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The fix involved reordering the logic within 'getReadableJSTypeName' to ensure that the type name resolution logic (which checks for constructor types) is executed before falling back to the qualified name logic. This is a correction to the procedure/algorithm used to determine the human-readable name of a type for error reporting, fitting the ODC definition of an Algorithm/Method defect.

## ODC Attribute Mapping (Optional)
- Qualifier: `Incorrect`
