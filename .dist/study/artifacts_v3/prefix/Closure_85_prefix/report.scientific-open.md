# Defects4J ODC Classification Report: Closure-85

- Version: `85b`
- Work directory: `.dist\study\work\prefix\Closure_85b`
- Generated: `2026-11-28T14:28:56+00:00`

## Failure Summary
- `com.google.javascript.jscomp.UnreachableCodeEliminationTest::testCascadedRemovalOfUnlessUnconditonalJumps`: junit.framework.AssertionFailedError:
- `com.google.javascript.jscomp.UnreachableCodeEliminationTest::testIssue311`: java.lang.RuntimeException: INTERNAL COMPILER ERROR.

## Suspicious Frames
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:818`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:398`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:323`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:292`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:280`
- `com.google.javascript.jscomp.NodeUtil.isTryFinallyNode` at `NodeUtil.java:1369`
- `com.google.javascript.jscomp.NodeUtil.removeChild` at `NodeUtil.java:1382`
- `com.google.javascript.jscomp.UnreachableCodeElimination.removeDeadExprStatementSafely` at `UnreachableCodeElimination.java:234`
- `com.google.javascript.jscomp.UnreachableCodeElimination.visit` at `UnreachableCodeElimination.java:105`
- `com.google.javascript.jscomp.NodeTraversal.traverseBranch` at `NodeTraversal.java:464`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a missing validation of the node's parent before attempting to remove it from the AST. This fits the definition of 'Checking' (missing validation of data).

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `11.994s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: if (n.getParent() != null) { NodeUtil.removeChild(n.getParent(), n); }

### Turn 1

**Hypothesis.** The compiler crashes because UnreachableCodeElimination attempts to remove a node (a BREAK statement) that has already been detached from its parent, or it attempts to remove a node whose parent is null, indicating an invalid state in the AST traversal or node removal logic.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The stack trace shows NodeUtil.removeChild is called with a parent that is null, and the code in UnreachableCodeElimination.removeDeadExprStatementSafely does not check if the parent is null before calling removeChild.

**Probe.** `source` `com.google.javascript.jscomp.UnreachableCodeElimination`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.UnreachableCodeElimination",
  "total_lines": 236,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 67,
      "end_line": 78,
      "signature": "public void enterScope(NodeTraversal t) {",
      "executed_lines": 8
    },
    {
      "line": 81,
      "end_line": 83,
      "signature": "public void exitScope(NodeTraversal t) {",
      "executed_lines": 2
    },
    {
      "line": 86,
      "end_line": 88,
      "signature": "public void process(Node externs, Node root) {",
      "executed_lines": 2
    },
    {
      "line": 91,
      "end_line": 110,
      "signature": "public void visit(NodeTraversal t, Node n, Node parent) {",
      "executed_lines": 13
    },
    {
      "line": 131,
      "end_line": 192,
      "signature": "private Node tryRemoveUnconditionalBranching(Node n) {",
      "executed_lines": 21
    },
    {
      "line": 194,
      "end_line": 197,
      "signature": "private Node computeFollowing(Node n) {",
      "executed_lines": 2
    },
    {
      "line": 199,
      "end_line": 235,
      "signature": "private void removeDeadExprStatementSafely(Node n) {",
      "executed_lines": 10
    }
  ],
  "hint": "file is 236 lines; request 'Class#methodName' or 'Class:START-END' (max 150 lines)"
}
```

_3.862s_

### Turn 2

**Hypothesis.** The compiler crashes because UnreachableCodeElimination calls NodeUtil.removeChild(n.getParent(), n) when n.getParent() is null. This happens because the node has already been detached or is in an invalid state during the traversal, and the code lacks a check for a null parent.

**Verdict on previous experiment.** `supported` (quote verified)
> NodeUtil.removeChild(n.getParent(), n);

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The source code of removeDeadExprStatementSafely will show that it calls n.getParent() and passes it directly to NodeUtil.removeChild without verifying that the parent is not null.

**Probe.** `source` `com.google.javascript.jscomp.UnreachableCodeElimination#removeDeadExprStatementSafely`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.UnreachableCodeElimination",
  "total_lines": 236,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    199:   private void removeDeadExprStatementSafely(Node n) {\n*   200:     Node parent = n.getParent();\n*   201:     if (n.getType() == Token.EMPTY ||\n*   202:         (n.getType() == Token.BLOCK && !n.hasChildren())) {\n    203:       // Not always trivial to remove, let FoldContants work its magic later.\n*   204:       return;\n    205:     }\n    206: \n*   207:     switch (n.getType()) {\n    208:       // Removing an unreachable DO node is messy because it means we still have\n    209:       // to execute one iteration. If the DO's body has breaks in the middle, it\n    210:       // can get even more trickier and code size might actually increase.\n    211:       case Token.DO:\n    212:         return;\n    213: \n    214:       case Token.BLOCK:\n    215:         // BLOCKs are used in several ways including wrapping CATCH blocks in TRYs\n    216:         if (parent.getType() == Token.TRY) {\n    217:           if (NodeUtil.isTryCatchNodeContainer(n)) {\n    218:             return;\n    219:           }\n    220:         }\n    221:         break;\n    222: \n    223:       case Token.CATCH:\n    224:         Node tryNode = parent.getParent();\n    225:         NodeUtil.maybeAddFinally(tryNode);\n    226:         break;\n    227:     }\n    228: \n*   229:     NodeUtil.redeclareVarsInsideBranch(n);\n*   230:     compiler.reportCodeChange();\n*   231:     if (logger.isLoggable(Level.FINE)) {\n    232:       logger.fine(\"Removing \" + n.toString());\n    233:     }\n*   234:     NodeUtil.removeChild(n.getParent(), n);\n*   235:   }"
}
```

_3.95s_

### Turn 3

**Hypothesis.** The method removeDeadExprStatementSafely calls n.getParent() and passes it to NodeUtil.removeChild without checking if the parent is null. In some cases, the node n has already been detached or is in a state where it has no parent, leading to the reported NullPointerException.

**Verdict on previous experiment.** `supported` (quote verified)
> NodeUtil.removeChild(n.getParent(), n);

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** Adding a null check for n.getParent() before calling NodeUtil.removeChild will prevent the crash.

**Concluded**: `Checking`

_4.181s_
