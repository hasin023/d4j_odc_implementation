# Defects4J ODC Classification Report: Closure-32

- Version: `32b`
- Work directory: `.dist\study\work_v2\prefix\Closure_32b`
- Generated: `2026-11-28T12:10:41+00:00`

## Failure Summary
- `com.google.javascript.jscomp.IntegrationTest::testIssue701`: junit.framework.ComparisonFailure: expected:</*
- `com.google.javascript.jscomp.parsing.JsDocInfoParserTest::testParseLicense`: junit.framework.ComparisonFailure: expected:< Foo
- `com.google.javascript.jscomp.parsing.JsDocInfoParserTest::testParsePreserve`: junit.framework.ComparisonFailure: expected:< Foo
- `com.google.javascript.jscomp.parsing.JsDocInfoParserTest::testParseLicenseAscii`: junit.framework.ComparisonFailure: expected:< Foo

## Suspicious Frames
- `com.google.javascript.jscomp.IntegrationTest.testIssue701` at `IntegrationTest.java:1674`
- `com.google.javascript.jscomp.parsing.JsDocInfoParserTest.testParseLicense` at `JsDocInfoParserTest.java:1286`
- `com.google.javascript.jscomp.parsing.JsDocInfoParserTest.testParsePreserve` at `JsDocInfoParserTest.java:1278`
- `com.google.javascript.jscomp.parsing.JsDocInfoParserTest.testParseLicenseAscii` at `JsDocInfoParserTest.java:1294`
- `com.google.debugging.sourcemap.SourceMapConsumer.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapGenerator.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapSupplier.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapping.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMappingReversable.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.AbstractCompiler.` at `com/google/javascript/jscomp/AbstractCompiler.java:177`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is an algorithmic error in how the parser reconstructs multiline comments. It treats the comment content as a sequence of tokens to be joined by spaces, rather than preserving the raw text lines. This is a classic Algorithm/Method defect where the procedure for extracting text is flawed.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `8.644s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the loop in `extractMultilineTextualBlock` to check `option != WhitespaceOption.PRESERVE` before appending spaces or calling `toString(token)` on tokens, and ensure the raw line content is appended directly when preserving whitespace.

### Turn 1

**Hypothesis.** The JsDocInfoParser is incorrectly stripping leading whitespace from lines within @preserve or @license blocks, causing the loss of intended formatting in ASCII art or license text.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for JsDocInfoParser will show a method responsible for parsing JSDoc comments that explicitly trims or removes leading whitespace from each line of the comment content.

**Probe.** `source` `com.google.javascript.jscomp.parsing.JsDocInfoParser`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.parsing.JsDocInfoParser",
  "total_lines": 2350,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 61,
      "end_line": 65,
      "signature": "void addParserWarning(String messageId, String messageArg, int lineno,",
      "executed_lines": 0
    },
    {
      "line": 67,
      "end_line": 70,
      "signature": "void addParserWarning(String messageId, int lineno, int charno) {",
      "executed_lines": 0
    },
    {
      "line": 72,
      "end_line": 78,
      "signature": "void addTypeWarning(String messageId, String messageArg, int lineno,",
      "executed_lines": 0
    },
    {
      "line": 80,
      "end_line": 85,
      "signature": "void addTypeWarning(String messageId, int lineno, int charno) {",
      "executed_lines": 0
    },
    {
      "line": 106,
      "end_line": 109,
      "signature": "void setFileLevelJsDocBuilder(",
      "executed_lines": 2
    },
    {
      "line": 115,
      "end_line": 117,
      "signature": "void setFileOverviewJSDocInfo(JSDocInfo fileOverviewJSDocInfo) {",
      "executed_lines": 2
    },
    {
      "line": 148,
      "end_line": 150,
      "signature": "private String getSourceName() {",
      "executed_lines": 1
    },
    {
      "line": 156,
      "end_line": 171,
      "signature": "public static Node parseTypeString(String typeString) {",
      "executed_lines": 0
    },
    {
      "line": 181,
      "end_line": 949,
      "signature": "boolean parse() {",
      "executed_lines": 62
    },
    {
      "line": 951,
      "end_line": 966,
      "signature": "private void checkExtendedTypes(List<ExtendedTypeInfo> extendedTypes) {",
      "executed_lines": 2
    },
    {
      "line": 974,
      "end_line": 1012,
      "signature": "private JsDocToken parseSuppressTag(JsDocToken token) {",
      "executed_lines": 0
    },
    {
      "line": 1020,
      "end_line": 1059,
      "signature": "private Js
... [truncated — full observation was 10354 chars]
```

_2.387s_

### Turn 2

**Hypothesis.** The method `extractMultilineTextualBlock` is responsible for parsing multiline JSDoc comments (like @preserve or @license). It likely contains logic that incorrectly trims leading whitespace from each line of the comment, which is causing the reported issue where ASCII art or formatted text loses its indentation.

**Verdict on previous experiment.** `supported` (quote verified)
> private ExtractionInfo extractMultilineTextualBlock(JsDocToken token,

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The implementation of `extractMultilineTextualBlock` will show a loop that processes each line of the comment and applies a trim or substring operation that removes leading spaces, which should be modified to preserve them.

**Probe.** `source` `com.google.javascript.jscomp.parsing.JsDocInfoParser:1329-1429`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.parsing.JsDocInfoParser",
  "total_lines": 2350,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   1329:   private ExtractionInfo extractMultilineTextualBlock(JsDocToken token,\n   1330:                                                       WhitespaceOption option) {\n   1331: \n*  1332:     if (token == JsDocToken.EOC || token == JsDocToken.EOL ||\n   1333:         token == JsDocToken.EOF) {\n   1334:       return new ExtractionInfo(\"\", token);\n   1335:     }\n   1336: \n*  1337:     stream.update();\n*  1338:     int startLineno = stream.getLineno();\n*  1339:     int startCharno = stream.getCharno() + 1;\n   1340: \n   1341:     // Read the content from the first line.\n*  1342:     String line = stream.getRemainingJSDocLine();\n*  1343:     if (option != WhitespaceOption.PRESERVE) {\n   1344:       line = line.trim();\n   1345:     }\n   1346: \n*  1347:     StringBuilder builder = new StringBuilder();\n*  1348:     builder.append(line);\n   1349: \n*  1350:     state = State.SEARCHING_ANNOTATION;\n*  1351:     token = next();\n   1352: \n*  1353:     boolean ignoreStar = false;\n   1354: \n   1355:     // Track the start of the line to count whitespace that\n   1356:     // the tokenizer skipped. Because this case is rare, it's easier\n   1357:     // to do this here than in the tokenizer.\n   1358: \n   1359:     do {\n*  1360:       switch (token) {\n   1361:         case STAR:\n*  1362:           if (ignoreStar) {\n   1363:             // Mark the position after the star as the new start of the line.\n   1364:           } else {\n   1365:             // The star is part of the comment.\n   1366:             if (builder.length() > 0) {\n   1367:               builder.append(' ');\n   1368:             }\n   1369: \n   1370:             builder.append('*');\n   1371:           }\n   1372: \n*  1373:           token = next();\n*  1374:           continue;\n   1375:
... [truncated — full observation was 4083 chars]
```

_1.971s_

### Turn 3

**Hypothesis.** The `extractMultilineTextualBlock` method incorrectly forces a space separator between tokens when building the multiline text, even when `WhitespaceOption.PRESERVE` is active. This causes the loss of original formatting (like leading spaces in ASCII art) because the parser inserts extra spaces and fails to treat the lines as raw text blocks.

**Verdict on previous experiment.** `supported` (quote verified)
> if (builder.length() > 0) { builder.append(' '); } builder.append(toString(token));

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve modifying the loop in `extractMultilineTextualBlock` to avoid appending an extra space when `option == WhitespaceOption.PRESERVE` and ensuring that the original line content is preserved without being tokenized or modified by `toString(token)`.

**Concluded**: `Algorithm/Method`

_4.286s_
