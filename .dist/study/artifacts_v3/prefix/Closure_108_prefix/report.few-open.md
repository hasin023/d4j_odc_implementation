# Defects4J ODC Classification Report: Closure-108

- Version: `108b`
- Work directory: `.dist\study\work_v2\prefix\Closure_108b`
- Generated: `2026-11-29T09:32:23+00:00`

## Failure Summary
- `com.google.javascript.jscomp.ScopedAliasesTest::testIssue1144`: java.lang.IllegalStateException

## Suspicious Frames
- `com.google.common.base.Preconditions.checkState` at `Preconditions.java:134`
- `com.google.javascript.jscomp.ScopedAliases$AliasedTypeNode.applyAlias` at `ScopedAliases.java:236`
- `com.google.javascript.jscomp.ScopedAliases.hotSwapScript` at `ScopedAliases.java:147`
- `com.google.javascript.jscomp.ScopedAliases.process` at `ScopedAliases.java:128`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:845`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:477`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:403`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:372`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:360`
- `com.google.debugging.sourcemap.SourceMapConsumer.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The crash occurs at line 236 in ScopedAliases.java, where a Preconditions.checkState(typeName.startsWith(aliasName)) is executed. This check assumes that any type name referencing an alias must start with the alias name. However, the test case demonstrates a scenario where a type name (sub.C) is used that does not strictly start with the alias name (sub) in the way the current implementation expects, causing the precondition to fail. This is a classic case of an incorrect validation check that fails to account for valid edge cases in the input data.

## ODC Attribute Mapping (Optional)
- Qualifier: `Incorrect`
