# Defects4J ODC Classification Report: Closure-125

- Version: `125b`
- Work directory: `.dist\study\work_v2\prefix\Closure_125b`
- Generated: `2026-11-29T00:36:33+00:00`

## Failure Summary
- `com.google.javascript.jscomp.TypeCheckTest::testIssue1002`: java.lang.IllegalStateException

## Suspicious Frames
- `com.google.common.base.Preconditions.checkState` at `Preconditions.java:133`
- `com.google.javascript.rhino.jstype.FunctionType.getInstanceType` at `FunctionType.java:1071`
- `com.google.javascript.jscomp.TypeCheck.visitNew` at `TypeCheck.java:1663`
- `com.google.javascript.jscomp.TypeCheck.visit` at `TypeCheck.java:591`
- `com.google.javascript.jscomp.NodeTraversal.traverseBranch` at `NodeTraversal.java:540`
- `com.google.javascript.jscomp.NodeTraversal.traverseBranch` at `NodeTraversal.java:534`
- `com.google.javascript.jscomp.NodeTraversal.traverseFunction` at `NodeTraversal.java:574`
- `com.google.javascript.jscomp.NodeTraversal.traverseBranch` at `NodeTraversal.java:528`
- `com.google.javascript.jscomp.NodeTraversal.traverseWithScope` at `NodeTraversal.java:353`
- `com.google.javascript.jscomp.TypeCheck.check` at `TypeCheck.java:422`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a missing validation check. The code assumes that a non-null `FunctionType` always has an instance type, but the `FunctionType` class explicitly defines a precondition `hasInstanceType()` that is not always met. The fix is to add this check.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `15.903s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: if (fnType != null && fnType.hasInstanceType()) { ensureTyped(t, n, fnType.getInstanceType()); } else { ensureTyped(t, n); }

### Turn 1

**Hypothesis.** The `FunctionType.getInstanceType()` method is called on a `FunctionType` that is not a constructor, violating the precondition `hasInstanceType()`. In `TypeCheck.visitNew`, the code assumes that if `fnType` is not null, it must have an instance type, but this assumption is incorrect for certain function types (e.g., interfaces or functions that are not constructors).

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The `hasInstanceType()` check in `FunctionType.getInstanceType()` will return false for the `fnType` object passed from `TypeCheck.visitNew` in the failing test case, indicating that the `visitNew` method is incorrectly calling `getInstanceType()` without verifying if the function is actually a constructor.

**Probe.** `source` `com.google.javascript.rhino.jstype.FunctionType#hasInstanceType`

**Observation.**

```json
{
  "class_name": "com.google.javascript.rhino.jstype.FunctionType",
  "total_lines": 1275,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   1086:   public boolean hasInstanceType() {\n   1087:     return isConstructor() || isInterface();\n   1088:   }"
}
```

_2.144s_

### Turn 2

**Hypothesis.** The `TypeCheck.visitNew` method incorrectly assumes that any `FunctionType` object has an instance type, but `FunctionType.getInstanceType()` requires `hasInstanceType()` to be true. The failing test case involves an interface, which `hasInstanceType()` returns true for, but `getInstanceType()` might still fail if the internal `typeOfThis` is not properly initialized for that specific interface or constructor context.

**Verdict on previous experiment.** `supported` (quote verified)
> return isConstructor() || isInterface();

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The `TypeCheck.visitNew` method will be found to call `fnType.getInstanceType()` without checking `fnType.hasInstanceType()` first, or the `hasInstanceType()` check is insufficient for the specific case of `new` expressions on interfaces.

**Probe.** `source` `com.google.javascript.jscomp.TypeCheck#visitNew`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.TypeCheck",
  "total_lines": 2119,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   1656:   private void visitNew(NodeTraversal t, Node n) {\n*  1657:     Node constructor = n.getFirstChild();\n*  1658:     JSType type = getJSType(constructor).restrictByNotNullOrUndefined();\n*  1659:     if (type.isConstructor() || type.isEmptyType() || type.isUnknownType()) {\n*  1660:       FunctionType fnType = type.toMaybeFunctionType();\n*  1661:       if (fnType != null) {\n*  1662:         visitParameterList(t, n, fnType);\n*  1663:         ensureTyped(t, n, fnType.getInstanceType());\n   1664:       } else {\n   1665:         ensureTyped(t, n);\n   1666:       }\n   1667:     } else {\n   1668:       report(t, n, NOT_A_CONSTRUCTOR);\n   1669:       ensureTyped(t, n);\n   1670:     }\n   1671:   }"
}
```

_6.168s_

### Turn 3

**Hypothesis.** The `visitNew` method in `TypeCheck` assumes that if a `FunctionType` is not null, it must have an instance type. However, `FunctionType.getInstanceType()` contains a `Preconditions.checkState(hasInstanceType())` which fails if the function is not a constructor. The `visitNew` method checks `type.isConstructor()` at line 1659, but it does not verify that the `fnType` itself is a constructor before calling `getInstanceType()` at line 1663. The fix is to add a check to ensure `fnType.hasInstanceType()` is true before calling `getInstanceType()`.

**Verdict on previous experiment.** `supported` (quote verified)
> ensureTyped(t, n, fnType.getInstanceType());

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** Adding a check `if (fnType.hasInstanceType())` before calling `fnType.getInstanceType()` will prevent the `IllegalStateException` and allow the compiler to proceed correctly.

**Concluded**: `Checking`

_7.591s_
