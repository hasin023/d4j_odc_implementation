# Defects4J ODC Classification Report: Closure-87

- Version: `87b`
- Work directory: `.dist\study\work\postfix\Closure_87b`
- Generated: `2026-11-28T14:44:20+00:00`

## Failure Summary
- `com.google.javascript.jscomp.PeepholeSubstituteAlternateSyntaxTest::testIssue291`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:818`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:398`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:323`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:292`
- `com.google.javascript.jscomp.CompilerTestCase.test` at `CompilerTestCase.java:280`
- `com.google.javascript.jscomp.CompilerTestCase.testSame` at `CompilerTestCase.java:512`
- `com.google.javascript.jscomp.AbstractCompiler.` at `com/google/javascript/jscomp/AbstractCompiler.java:35`
- `com.google.javascript.jscomp.CodeChangeHandler.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CodingConvention.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CompilerPass.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a missing check in the peephole optimization pass. The optimization 'if(x)foo(); -> x&&foo();' is applied too broadly. The fix adds a condition to check if the method being called is an event handler (starts with 'on'), which is a 'Checking' type defect.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `16.947s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: In tryMinimizeIf, before performing the 'if(x)foo(); -> x&&foo();' transformation, check if the expression is a method call on a property starting with 'on'. If it is, return 'n' (do not optimize).

### Turn 1

**Hypothesis.** The compiler's peephole optimization incorrectly transforms 'if (e.onchange) { e.onchange(); }' into 'e.onchange && e.onchange()'. In IE, this transformation causes an 'Object doesn't support this action' error when the method is an event handler (like 'onchange') and its return value is used or it is called in a specific context. The fix should prevent this optimization for event handler methods.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The code in PeepholeSubstituteAlternateSyntax will show an optimization that blindly converts 'if' statements to '&&' expressions without checking if the method being called is an event handler.

**Probe.** `source` `com.google.javascript.jscomp.PeepholeSubstituteAlternateSyntax`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.PeepholeSubstituteAlternateSyntax",
  "total_lines": 1085,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 48,
      "end_line": 50,
      "signature": "public boolean apply(Node input) {",
      "executed_lines": 0
    },
    {
      "line": 58,
      "end_line": 103,
      "signature": "public Node optimizeSubtree(Node node) {",
      "executed_lines": 7
    },
    {
      "line": 110,
      "end_line": 215,
      "signature": "private Node tryReduceReturn(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 222,
      "end_line": 250,
      "signature": "private Node tryMinimizeNot(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 258,
      "end_line": 462,
      "signature": "private Node tryMinimizeIf(Node n) {",
      "executed_lines": 20
    },
    {
      "line": 486,
      "end_line": 514,
      "signature": "private void tryRemoveRepeatedStatements(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 519,
      "end_line": 538,
      "signature": "private boolean isFoldableExpressBlock(Node n) {",
      "executed_lines": 4
    },
    {
      "line": 543,
      "end_line": 546,
      "signature": "private Node getBlockExpression(Node n) {",
      "executed_lines": 2
    },
    {
      "line": 552,
      "end_line": 563,
      "signature": "private boolean isReturnExpressBlock(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 568,
      "end_line": 571,
      "signature": "private Node getBlockReturnExpression(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 577,
      "end_line": 588,
      "signature": "private boolean isVarBlock(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 593,
      "end_line": 596,
      "signature": "private Node getBlockVar(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 603,
      "end_line": 622,
      "signature"
... [truncated — full observation was 4386 chars]
```

_3.59s_

### Turn 2

**Hypothesis.** The compiler's peephole optimization incorrectly transforms 'if (e.onchange) { e.onchange(); }' into 'e.onchange && e.onchange()'. In IE, this transformation causes an 'Object doesn't support this action' error when the method is an event handler (like 'onchange') and its return value is used or it is called in a specific context. The fix should prevent this optimization for event handler methods.

**Verdict on previous experiment.** `supported` (quote verified)
> private Node tryMinimizeIf(Node n) {

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The method 'tryMinimizeIf' will contain logic that converts 'if' statements to '&&' expressions without checking if the method being called is an event handler.

**Probe.** `source` `com.google.javascript.jscomp.PeepholeSubstituteAlternateSyntax:258-462`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.PeepholeSubstituteAlternateSyntax",
  "total_lines": 1085,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    258:   private Node tryMinimizeIf(Node n) {\n    259: \n*   260:     Node parent = n.getParent();\n    261: \n*   262:     Node cond = n.getFirstChild();\n    263: \n    264:     /* If the condition is a literal, we'll let other\n    265:      * optimizations try to remove useless code.\n    266:      */\n*   267:     if (NodeUtil.isLiteralValue(cond, true)) {\n*   268:       return n;\n    269:     }\n    270: \n*   271:     Node thenBranch = cond.getNext();\n*   272:     Node elseBranch = thenBranch.getNext();\n    273: \n*   274:     if (elseBranch == null) {\n*   275:       if (isFoldableExpressBlock(thenBranch)) {\n*   276:         Node expr = getBlockExpression(thenBranch);\n*   277:         if (isPropertyAssignmentInExpression(expr)) {\n    278:           // Keep opportunities for CollapseProperties such as\n    279:           // a.longIdentifier || a.longIdentifier = ... -> var a = ...;\n    280:           return n;\n    281:         }\n    282: \n*   283:         if (cond.getType() == Token.NOT) {\n    284:           // if(!x)bar(); -> x||bar();\n    285:           if (isLowerPrecedenceInExpression(cond, OR_PRECEDENCE) &&\n    286:               isLowerPrecedenceInExpression(expr.getFirstChild(),\n    287:                   OR_PRECEDENCE)) {\n    288:             // It's not okay to add two sets of parentheses.\n    289:             return n;\n    290:           }\n    291: \n    292:           Node or = new Node(Token.OR, cond.removeFirstChild(),\n    293:           expr.removeFirstChild()).copyInformationFrom(n);\n    294:           Node newExpr = NodeUtil.newExpr(or);\n    295:           parent.replaceChild(n, newExpr);\n    296:           reportCodeChange();\n    297: \n    298:           return newExpr;\n    299:         }\n    300: \n    301:        
... [truncated — full observation was 7244 chars]
```

_4.05s_

### Turn 3

**Hypothesis.** The compiler's peephole optimization incorrectly transforms 'if (e.onchange) { e.onchange(); }' into 'e.onchange && e.onchange()'. In IE, this transformation causes an 'Object doesn't support this action' error when the method is an event handler (like 'onchange') and its return value is used or it is called in a specific context. The fix should prevent this optimization for event handler methods.

**Verdict on previous experiment.** `supported` (quote verified)
>         // if(x)foo(); -> x&&foo();
*   302:         if (isLowerPrecedenceInExpression(cond, AND_PRECEDENCE) ||
*   303:             isLowerPrecedenceInExpression(expr.getFirstChild(),
    304:                 AND_PRECEDENCE)) {
    305:           // One additional set of parentheses isn't worth it.
    306:           return n;
    307:         }
    308: 
*   309:         n.removeChild(cond);
*   310:         Node and = new Node(Token.AND, cond, expr.removeFirstChild())
*   311:                        .copyInformationFrom(n);
*   312:         Node newExpr = NodeUtil.newExpr(and);
*   313:         parent.replaceChild(n, newExpr);
*   314:         reportCodeChange();

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The fix will involve adding a check in 'tryMinimizeIf' to detect if the expression being folded is a method call on an event handler property (e.g., 'onchange'), and if so, abort the optimization.

**Concluded**: `Checking`

_9.307s_
