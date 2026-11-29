# Defects4J ODC Classification Report: Closure-95

- Version: `95b`
- Work directory: `.dist\study\work\postfix\Closure_95b`
- Generated: `2026-11-28T15:43:07+00:00`

## Failure Summary
- `com.google.javascript.jscomp.TypeCheckTest::testQualifiedNameInference5`: junit.framework.AssertionFailedError: expected a warning
- `com.google.javascript.jscomp.TypedScopeCreatorTest::testGlobalQualifiedNameInLocalScope`: junit.framework.AssertionFailedError

## Suspicious Frames
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:7365`
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:7345`
- `com.google.javascript.jscomp.TypeCheckTest.testTypes` at `TypeCheckTest.java:7298`
- `com.google.javascript.jscomp.TypeCheckTest.testQualifiedNameInference5` at `TypeCheckTest.java:4761`
- `com.google.javascript.jscomp.TypedScopeCreatorTest.testGlobalQualifiedNameInLocalScope` at `TypedScopeCreatorTest.java:781`
- `com.google.javascript.jscomp.AbstractCompiler.` at `com/google/javascript/jscomp/AbstractCompiler.java:35`
- `com.google.javascript.jscomp.CheckLevel.` at `com/google/javascript/jscomp/CheckLevel.java:30`
- `com.google.javascript.jscomp.CodeChangeHandler.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CodingConvention.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CompilerPass.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug was identified as a failure to correctly scope qualified names in the compiler's type inference pass. The fix adds a conditional check to promote these names to the global scope when appropriate. This is a classic algorithmic correction to the scope resolution procedure.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `7.333s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: In 'maybeDeclareQualifiedName', add a check: if (n.getType() == Token.GETPROP && !scope.isGlobal() && isQnameRootedInGlobalScope(n)) { Scope globalScope = scope.getGlobalScope(); if (!globalScope.isDeclared(variableName, false)) { scopeToDeclareIn = scope.getGlobalScope(); } }

### Turn 1

**Hypothesis.** The bug is caused by an incorrect scope resolution for qualified names (like 'ns.foo') when they are declared within a local scope. The compiler fails to correctly associate these names with the global scope, leading to incorrect type inference or symbol visibility issues. The fix introduces a check to see if a qualified name (GETPROP) is rooted in the global scope and, if so, declares it in the global scope instead of the current local scope, provided it hasn't been declared there already.

**Testing.** `Algorithm/Method` vs `Relationship`
**Prediction.** The source code of 'TypedScopeCreator' will show that the logic for determining 'scopeToDeclareIn' does not currently account for qualified names rooted in the global scope when inside a local scope, causing them to be incorrectly scoped locally.

**Probe.** `source` `com.google.javascript.jscomp.TypedScopeCreator`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.TypedScopeCreator",
  "total_lines": 1525,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 134,
      "end_line": 136,
      "signature": "void resolve(Scope scope) {",
      "executed_lines": 0
    },
    {
      "line": 156,
      "end_line": 199,
      "signature": "public Scope createScope(Node root, Scope parent) {",
      "executed_lines": 24
    },
    {
      "line": 189,
      "end_line": 189,
      "signature": "scopeBuilder.new CollectProperties(fnThisType));",
      "executed_lines": 0
    },
    {
      "line": 206,
      "end_line": 239,
      "signature": "Scope createInitialScope(Node root) {",
      "executed_lines": 21
    },
    {
      "line": 241,
      "end_line": 246,
      "signature": "private void declareNativeFunctionType(Scope scope, JSTypeNative tId) {",
      "executed_lines": 5
    },
    {
      "line": 248,
      "end_line": 251,
      "signature": "private void declareNativeValueType(Scope scope, String name,",
      "executed_lines": 2
    },
    {
      "line": 253,
      "end_line": 255,
      "signature": "private void declareNativeType(Scope scope, String name, JSType t) {",
      "executed_lines": 2
    },
    {
      "line": 265,
      "end_line": 283,
      "signature": "public void visit(NodeTraversal t, Node node, Node parent) {",
      "executed_lines": 0
    },
    {
      "line": 285,
      "end_line": 289,
      "signature": "private void identifyEnumInNameNode(Node nameNode, JSDocInfo info) {",
      "executed_lines": 0
    },
    {
      "line": 297,
      "end_line": 309,
      "signature": "private static Node getPrototypePropertyOwner(Node n) {",
      "executed_lines": 4
    },
    {
      "line": 311,
      "end_line": 351,
      "signature": "private void attachLiteralTypes(Node n) {",
      "executed_lines": 10
    },
    {
      "line": 353,
      "end_line": 355,
      "signature": "private JSTy
... [truncated — full observation was 8049 chars]
```

_2.079s_

### Turn 2

**Hypothesis.** The bug is caused by an incorrect scope resolution for qualified names (like 'ns.foo') when they are declared within a local scope. The compiler fails to correctly associate these names with the global scope, leading to incorrect type inference or symbol visibility issues. The fix introduces a check to see if a qualified name (GETPROP) is rooted in the global scope and, if so, declares it in the global scope instead of the current local scope, provided it hasn't been declared there already.

**Verdict on previous experiment.** `supported` (quote verified)
> Scope scopeToDeclareIn = scope;

**Testing.** `Algorithm/Method` vs `Relationship`
**Prediction.** The method 'maybeDeclareQualifiedName' in 'TypedScopeCreator' will show that 'scopeToDeclareIn' is initialized to the current local 'scope' without checking if the qualified name should actually be declared in the global scope.

**Probe.** `source` `com.google.javascript.jscomp.TypedScopeCreator:1101-1150`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.TypedScopeCreator",
  "total_lines": 1525,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   1101:     void maybeDeclareQualifiedName(NodeTraversal t, JSDocInfo info,\n   1102:         Node n, Node parent, Node rhsValue) {\n   1103:       Node ownerNode = n.getFirstChild();\n   1104:       String ownerName = ownerNode.getQualifiedName();\n   1105:       String qName = n.getQualifiedName();\n   1106:       String propName = n.getLastChild().getString();\n   1107:       Preconditions.checkArgument(qName != null && ownerName != null);\n   1108: \n   1109:       // Function prototypes are special.\n   1110:       // It's a common JS idiom to do:\n   1111:       // F.prototype = { ... };\n   1112:       // So if F does not have an explicitly declared super type,\n   1113:       // allow F.prototype to be redefined arbitrarily.\n   1114:       if (\"prototype\".equals(propName)) {\n   1115:         Var qVar = scope.getVar(qName);\n   1116:         if (qVar != null) {\n   1117:           if (!qVar.isTypeInferred()) {\n   1118:             // Just ignore assigns to declared prototypes.\n   1119:             return;\n   1120:           }\n   1121:           scope.undeclare(qVar);\n   1122:         }\n   1123:       }\n   1124: \n   1125:       // Precedence of type information on GETPROPs:\n   1126:       // 1) @type annotation / @enum annotation\n   1127:       // 2) ASSIGN to FUNCTION literal\n   1128:       // 3) @param/@return annotation (with no function literal)\n   1129:       // 4) ASSIGN to anything else\n   1130:       //\n   1131:       // 1 and 3 are declarations, 4 is inferred, and 2 is a declaration iff\n   1132:       // the function has not been declared before.\n   1133:       //\n   1134:       // FUNCTION literals are special because TypedScopeCreator is very smart\n   1135:       // about getting as much type information as possible for them.\n   1136: \n   1137
... [truncated — full observation was 2638 chars]
```

_2.151s_

### Turn 3

**Hypothesis.** The bug is caused by an incorrect scope resolution for qualified names (like 'ns.foo') when they are declared within a local scope. The compiler fails to correctly associate these names with the global scope, leading to incorrect type inference or symbol visibility issues. The fix introduces a check to see if a qualified name (GETPROP) is rooted in the global scope and, if so, declares it in the global scope instead of the current local scope, provided it hasn't been declared there already.

**Verdict on previous experiment.** `supported` (quote verified)
> void maybeDeclareQualifiedName(NodeTraversal t, JSDocInfo info,
   1102:         Node n, Node parent, Node rhsValue) {

**Testing.** `Algorithm/Method` vs `Relationship`
**Prediction.** The fix will involve adding logic to 'maybeDeclareQualifiedName' that checks if the qualified name is rooted in the global scope and, if so, updates 'scopeToDeclareIn' to the global scope.

**Concluded**: `Algorithm/Method`

_3.103s_
