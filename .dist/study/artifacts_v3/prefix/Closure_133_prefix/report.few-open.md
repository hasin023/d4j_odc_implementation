# Defects4J ODC Classification Report: Closure-133

- Version: `133b`
- Work directory: `.dist\study\work_v2\prefix\Closure_133b`
- Generated: `2026-11-29T10:11:21+00:00`

## Failure Summary
- `com.google.javascript.jscomp.parsing.JsDocInfoParserTest::testTextExtents`: java.lang.IllegalStateException: Recorded bad position information

## Suspicious Frames
- `com.google.javascript.rhino.SourcePosition.setPositionInformation` at `SourcePosition.java:87`
- `com.google.javascript.rhino.JSDocInfoBuilder.markText` at `JSDocInfoBuilder.java:172`
- `com.google.javascript.jscomp.parsing.JsDocInfoParser.extractMultilineTextualBlock` at `JsDocInfoParser.java:1503`
- `com.google.javascript.jscomp.parsing.JsDocInfoParser.extractMultilineTextualBlock` at `JsDocInfoParser.java:1379`
- `com.google.javascript.jscomp.parsing.JsDocInfoParser.parse` at `JsDocInfoParser.java:959`
- `com.google.debugging.sourcemap.SourceMapConsumer.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapGenerator.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapSupplier.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapping.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMappingReversable.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The error is triggered by an explicit check in SourcePosition.java that throws an exception when start position information is greater than end position information. The parser (JsDocInfoParser) is passing these coordinates to the builder without validating that the calculated end position is logically consistent with the start position. This is a classic case of missing validation of data before it is used to set state, which falls under the 'Checking' category.

## ODC Attribute Mapping (Optional)
- Qualifier: `Missing`
