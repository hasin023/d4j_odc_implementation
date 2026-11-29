# Defects4J ODC Classification Report: Closure-112

- Version: `112b`
- Work directory: `.dist\study\work_v2\prefix\Closure_112b`
- Generated: `2026-11-28T17:50:55+00:00`

## Failure Summary
- `com.google.javascript.jscomp.TypeCheckTest::testIssue1058`: junit.framework.AssertionFailedError: unexpected warnings(s):
- `com.google.javascript.jscomp.TypeCheckTest::testTemplatized11`: junit.framework.AssertionFailedError: unexpected warnings(s):

## Suspicious Frames
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:12407`
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:12381`
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:12317`
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:12313`
- `com.google.javascript.jscomp.TypeCheckTest.testIssue1058` at `TypeCheckTest.java:12160`
- `com.google.javascript.jscomp.TypeCheckTest.testTemplatized11` at `TypeCheckTest.java:12141`
- `com.google.debugging.sourcemap.SourceMapConsumer.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapGenerator.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapSupplier.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapping.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The bug is caused by an incorrect implementation of the template type merging algorithm in FunctionTypeBuilder. The code blindly combines template types from the method and the owner class, which is a procedural error in how the compiler handles template scoping.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `345.952s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the logic in inferTemplateTypeName to avoid unconditionally merging ownerTypeKeys into the template type list, perhaps by checking if the template type is already present or if the context warrants the merge.

### Turn 1

**Hypothesis.** The compiler incorrectly infers a template type for a class when a method within that class also defines a template, leading to a type mismatch during type checking. This suggests an issue in how template types are resolved or scoped in FunctionTypeBuilder or TypeInference.

**Testing.** `Algorithm/Method` vs `Relationship`
**Prediction.** The source code for FunctionTypeBuilder will show that it incorrectly merges or propagates template types from methods to their parent classes when the template type is not explicitly defined.

**Probe.** `source` `com.google.javascript.jscomp.FunctionTypeBuilder`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.FunctionTypeBuilder",
  "total_lines": 995,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 159,
      "end_line": 177,
      "signature": "public boolean apply(JSType type) {",
      "executed_lines": 0
    },
    {
      "line": 182,
      "end_line": 200,
      "signature": "public boolean apply(JSType type) {",
      "executed_lines": 0
    },
    {
      "line": 226,
      "end_line": 228,
      "signature": "String formatFnName() {",
      "executed_lines": 0
    },
    {
      "line": 233,
      "end_line": 238,
      "signature": "FunctionTypeBuilder setContents(@Nullable FunctionContents contents) {",
      "executed_lines": 3
    },
    {
      "line": 249,
      "end_line": 310,
      "signature": "FunctionTypeBuilder inferFromOverriddenFunction(",
      "executed_lines": 22
    },
    {
      "line": 317,
      "end_line": 329,
      "signature": "FunctionTypeBuilder inferReturnType(",
      "executed_lines": 6
    },
    {
      "line": 335,
      "end_line": 426,
      "signature": "FunctionTypeBuilder inferInheritance(@Nullable JSDocInfo info) {",
      "executed_lines": 20
    },
    {
      "line": 432,
      "end_line": 444,
      "signature": "FunctionTypeBuilder inferThisType(JSDocInfo info, JSType type) {",
      "executed_lines": 6
    },
    {
      "line": 450,
      "end_line": 464,
      "signature": "FunctionTypeBuilder inferThisType(JSDocInfo info) {",
      "executed_lines": 7
    },
    {
      "line": 469,
      "end_line": 477,
      "signature": "FunctionTypeBuilder inferParameterTypes(JSDocInfo info) {",
      "executed_lines": 0
    },
    {
      "line": 483,
      "end_line": 553,
      "signature": "FunctionTypeBuilder inferParameterTypes(@Nullable Node argsParent,",
      "executed_lines": 27
    },
    {
      "line": 558,
      "end_line": 567,
      "signature": "private boolean isOptionalParameter(",
      "exe
... [truncated — full observation was 7517 chars]
```

_53.56s_

### Turn 2

**Hypothesis.** The compiler incorrectly infers a template type for a class when a method within that class also defines a template, leading to a type mismatch during type checking. This suggests an issue in how template types are resolved or scoped in FunctionTypeBuilder or TypeInference.

**Testing.** `Algorithm/Method` vs `Relationship`
**Prediction.** The source code for FunctionTypeBuilder.inferTemplateTypeName will show that it incorrectly merges or propagates template types from methods to their parent classes when the template type is not explicitly defined.

**Probe.** `source` `com.google.javascript.jscomp.FunctionTypeBuilder:587-615`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.FunctionTypeBuilder",
  "total_lines": 995,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    587:   FunctionTypeBuilder inferTemplateTypeName(\n    588:       @Nullable JSDocInfo info, JSType ownerType) {\n    589:     // NOTE: these template type names may override a list\n    590:     // of inherited ones from an overridden function.\n*   591:     if (info != null &&  !info.getTemplateTypeNames().isEmpty()) {\n*   592:       ImmutableList.Builder<TemplateType> builder = ImmutableList.builder();\n*   593:       for (String key : info.getTemplateTypeNames()) {\n*   594:         builder.add(typeRegistry.createTemplateType(key));\n*   595:       }\n*   596:       templateTypeNames = builder.build();\n    597:     }\n    598: \n*   599:     ImmutableList<TemplateType> keys = templateTypeNames;\n*   600:     if (ownerType != null) {\n*   601:       ImmutableList<TemplateType> ownerTypeKeys =\n*   602:           ownerType.getTemplateTypeMap().getTemplateKeys();\n*   603:       if (!ownerTypeKeys.isEmpty()) {\n*   604:         ImmutableList.Builder<TemplateType> builder = ImmutableList.builder();\n*   605:         builder.addAll(templateTypeNames);\n*   606:         builder.addAll(ownerTypeKeys);\n*   607:         keys = builder.build();\n    608:       }\n    609:     }\n    610: \n*   611:     if (!keys.isEmpty()) {\n*   612:       typeRegistry.setTemplateTypeNames(keys);\n    613:     }\n*   614:     return this;\n    615:   }"
}
```

_29.933s_

### Turn 3

**Hypothesis.** The FunctionTypeBuilder incorrectly merges template types from the method (templateTypeNames) with template types from the owner class (ownerTypeKeys) by unconditionally adding both to the registry, even when the class template is not applicable or should not be merged in that context.

**Verdict on previous experiment.** `supported` (quote verified)
> builder.addAll(templateTypeNames); builder.addAll(ownerTypeKeys); keys = builder.build();

**Testing.** `Algorithm/Method` vs `Relationship`
**Prediction.** The fix will involve adding a check to ensure that template types are only merged when appropriate, or that the class template is not incorrectly inferred when a method-level template is present.

**Concluded**: `Algorithm/Method`

_262.459s_
