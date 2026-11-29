# Defects4J ODC Classification Report: Closure-173

- Version: `173b`
- Work directory: `.dist\study\work\prefix\Closure_173b`
- Generated: `2026-11-29T10:51:28+00:00`

## Failure Summary
- `com.google.javascript.jscomp.CodePrinterTest::testPrint`: junit.framework.ComparisonFailure: expected:<var a,b,c;a||[(b||c);a*(b*c);a|(b|c)]> but was:<var a,b,c;a||[b||c;a*b*c;a|b|c]>
- `com.google.javascript.jscomp.CodePrinterTest::testIssue1062`: junit.framework.ComparisonFailure: expected:<3*[(4%3*5)]> but was:<3*[4%3*5]>
- `com.google.javascript.jscomp.PeepholeSubstituteAlternateSyntaxTest::testAssocitivity`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:957`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:477`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:403`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:372`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:360`
- `com.google.debugging.sourcemap.SourceMapConsumer.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapGenerator.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapSupplier.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapping.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMappingReversable.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The bug involves incorrect operator precedence handling during code generation. The compiler incorrectly reorders expressions involving *, /, and % (which should be left-associative) by hoisting operands, which is a classic algorithm/method error in expression tree handling. It does not involve missing checks, incorrect initialization, or structural design changes.

## ODC Attribute Mapping (Optional)
- Qualifier: `Incorrect`
