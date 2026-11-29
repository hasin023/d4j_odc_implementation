# Defects4J ODC Classification Report: Closure-73

- Version: `73b`
- Work directory: `.dist\study\work\postfix\Closure_73b`
- Generated: `2026-11-28T13:31:27+00:00`

## Failure Summary
- `com.google.javascript.jscomp.CodePrinterTest::testUnicode`: junit.framework.ComparisonFailure: expected:<var x="[\u007f]"> but was:<var x="[]">

## Suspicious Frames
- `com.google.javascript.jscomp.CodePrinterTest.assertPrint` at `CodePrinterTest.java:387`
- `com.google.javascript.jscomp.CodePrinterTest.testUnicode` at `CodePrinterTest.java:1215`
- `com.google.debugging.sourcemap.SourceMapConsumer.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapGenerator.` at `coverage: line_rate=1.00`
- `com.google.debugging.sourcemap.SourceMapping.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CheckLevel.` at `com/google/javascript/jscomp/CheckLevel.java:30`
- `com.google.javascript.jscomp.CodeChangeHandler.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CodingConvention.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CompilerPass.` at `coverage: line_rate=1.00`
- `com.google.javascript.jscomp.CssRenamingMap.` at `coverage: line_rate=1.00`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The defect is a classic off-by-one error in a conditional check (boundary condition). The code incorrectly treats the control character 0x7f as printable. This is a textbook example of a 'Checking' defect as defined by ODC (incorrect validation of data in a conditional statement).

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `8.686s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: --- a/com.google.javascript.jscomp.CodeGenerator
+++ b/com.google.javascript.jscomp.CodeGenerator
@@ -1045,7 +1045,7 @@
-            if (c > 0x1f && c <= 0x7f) {
+            if (c > 0x1f && c < 0x7f) {

### Turn 1

**Hypothesis.** The bug is caused by an incorrect boundary condition in the character escaping logic within CodeGenerator. The code incorrectly includes U+007f (the delete control character) as a printable character, causing it to be emitted raw instead of being escaped, which violates the requirement that non-printable characters should be escaped.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The source code of com.google.javascript.jscomp.CodeGenerator will contain a conditional check 'c <= 0x7f' that incorrectly includes the control character 0x7f as printable, and changing this to 'c < 0x7f' will fix the issue.

**Probe.** `source` `com.google.javascript.jscomp.CodeGenerator`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.CodeGenerator",
  "total_lines": 1193,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 66,
      "end_line": 68,
      "signature": "public void tagAsStrict() {",
      "executed_lines": 0
    },
    {
      "line": 70,
      "end_line": 72,
      "signature": "void add(String str) {",
      "executed_lines": 2
    },
    {
      "line": 74,
      "end_line": 76,
      "signature": "private void addIdentifier(String identifier) {",
      "executed_lines": 2
    },
    {
      "line": 78,
      "end_line": 80,
      "signature": "void add(Node n) {",
      "executed_lines": 2
    },
    {
      "line": 82,
      "end_line": 731,
      "signature": "void add(Node n, Context context) {",
      "executed_lines": 38
    },
    {
      "line": 733,
      "end_line": 742,
      "signature": "static boolean isSimpleNumber(String s) {",
      "executed_lines": 0
    },
    {
      "line": 744,
      "end_line": 752,
      "signature": "static double getSimpleNumber(String s) {",
      "executed_lines": 0
    },
    {
      "line": 757,
      "end_line": 760,
      "signature": "private boolean isIndirectEval(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 769,
      "end_line": 825,
      "signature": "private void addNonEmptyStatement(",
      "executed_lines": 0
    },
    {
      "line": 831,
      "end_line": 851,
      "signature": "private boolean isOneExactlyFunctionOrDo(Node n) {",
      "executed_lines": 0
    },
    {
      "line": 862,
      "end_line": 864,
      "signature": "void addLeftExpr(Node n, int minPrecedence, Context context) {",
      "executed_lines": 2
    },
    {
      "line": 866,
      "end_line": 868,
      "signature": "void addExpr(Node n, int minPrecedence) {",
      "executed_lines": 0
    },
    {
      "line": 870,
      "end_line": 880,
      "signature": "private void addExpr(Node n, int minPrecedence, Cont
... [truncated — full observation was 5153 chars]
```

_2.692s_

### Turn 2

**Hypothesis.** The bug is caused by an incorrect boundary condition in the character escaping logic within CodeGenerator. The code incorrectly includes U+007f (the delete control character) as a printable character, causing it to be emitted raw instead of being escaped, which violates the requirement that non-printable characters should be escaped.

**Verdict on previous experiment.** `supported` (quote verified)
> static String strEscape(String s, char quote,

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The method 'strEscape' in CodeGenerator will contain a conditional check 'c <= 0x7f' that incorrectly includes the control character 0x7f as printable, and changing this to 'c < 0x7f' will fix the issue.

**Probe.** `source` `com.google.javascript.jscomp.CodeGenerator:988-1058`

**Observation.**

```json
{
  "class_name": "com.google.javascript.jscomp.CodeGenerator",
  "total_lines": 1193,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    988:   static String strEscape(String s, char quote,\n    989:                           String doublequoteEscape,\n    990:                           String singlequoteEscape,\n    991:                           String backslashEscape,\n    992:                           CharsetEncoder outputCharsetEncoder) {\n*   993:     StringBuilder sb = new StringBuilder(s.length() + 2);\n*   994:     sb.append(quote);\n*   995:     for (int i = 0; i < s.length(); i++) {\n*   996:       char c = s.charAt(i);\n*   997:       switch (c) {\n    998:         case '\\0': sb.append(\"\\\\0\"); break;\n    999:         case '\\n': sb.append(\"\\\\n\"); break;\n   1000:         case '\\r': sb.append(\"\\\\r\"); break;\n   1001:         case '\\t': sb.append(\"\\\\t\"); break;\n   1002:         case '\\\\': sb.append(backslashEscape); break;\n   1003:         case '\\\"': sb.append(doublequoteEscape); break;\n   1004:         case '\\'': sb.append(singlequoteEscape); break;\n   1005:         case '>':                       // Break --> into --\\> or ]]> into ]]\\>\n   1006:           if (i >= 2 &&\n   1007:               ((s.charAt(i - 1) == '-' && s.charAt(i - 2) == '-') ||\n   1008:                (s.charAt(i - 1) == ']' && s.charAt(i - 2) == ']'))) {\n   1009:             sb.append(\"\\\\>\");\n   1010:           } else {\n   1011:             sb.append(c);\n   1012:           }\n   1013:           break;\n   1014:         case '<':\n   1015:           // Break </script into <\\/script\n   1016:           final String END_SCRIPT = \"/script\";\n   1017: \n   1018:           // Break <!-- into <\\!--\n   1019:           final String START_COMMENT = \"!--\";\n   1020: \n   1021:           if (s.regionMatches(true, i + 1, END_SCRIPT, 0,\n   1022:                               END_SCRIPT.length())) {\n   
... [truncated — full observation was 3731 chars]
```

_2.475s_

### Turn 3

**Hypothesis.** The bug is caused by an incorrect boundary condition in the character escaping logic within CodeGenerator. The code incorrectly includes U+007f (the delete control character) as a printable character, causing it to be emitted raw instead of being escaped, which violates the requirement that non-printable characters should be escaped.

**Verdict on previous experiment.** `supported` (quote verified)
> if (c > 0x1f && c <= 0x7f) {

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** Changing the condition 'c <= 0x7f' to 'c < 0x7f' in line 1045 will correctly escape the U+007f character, fixing the reported issue.

**Concluded**: `Checking`

_3.519s_
