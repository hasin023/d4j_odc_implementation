# Defects4J ODC Classification Report: Lang-42

- Version: `42b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_42b`
- Generated: `2026-11-27T19:01:15+00:00`

## Failure Summary
- `org.apache.commons.lang.StringEscapeUtilsTest::testEscapeHtmlHighUnicode`: junit.framework.ComparisonFailure: High unicode was not escaped correctly expected:<&#[119650];> but was:<&#[55348;&#57186];>

## Suspicious Frames
- `org.apache.commons.lang.StringEscapeUtilsTest.testEscapeHtmlHighUnicode` at `StringEscapeUtilsTest.java:430`
- `org.apache.commons.lang.exception.Nestable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.text.FormatFactory.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang.Entities.` at `org/apache/commons/lang/Entities.java:737`
- `org.apache.commons.lang.IntHashMap.` at `org/apache/commons/lang/IntHashMap.java:268`
- `org.apache.commons.lang.StringEscapeUtils.` at `org/apache/commons/lang/StringEscapeUtils.java:46`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The code iterates using charAt(i) and processes each char independently. For supplementary characters, this results in two separate entities. The fix requires a change to the algorithm to correctly identify and process full Unicode code points.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `45.993s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the loop in Entities.escape to use code points: for (int i = 0; i < len; i++) { int codePoint = Character.codePointAt(str, i); ... i += Character.charCount(codePoint) - 1; }

### Turn 1

**Hypothesis.** The StringEscapeUtils.escapeHtml method iterates over the input string using char-based indexing, which fails to correctly handle supplementary characters (Unicode codepoints > U+FFFF) that are represented as surrogate pairs in Java's UTF-16 encoding. The method treats each surrogate as a separate character, resulting in two separate HTML entities instead of one.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for StringEscapeUtils.escapeHtml (or the underlying entity escaping logic) will show a loop that processes the string character-by-character using charAt(i) or similar, without checking for or handling surrogate pairs.

**Probe.** `source` `org.apache.commons.lang.StringEscapeUtils#escapeHtml`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang.StringEscapeUtils",
  "total_lines": 858,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    454:     public static String escapeHtml(String str) {\n*   455:         if (str == null) {\n    456:             return null;\n    457:         }\n    458:         try {\n*   459:             StringWriter writer = new StringWriter ((int)(str.length() * 1.5));\n*   460:             escapeHtml(writer, str);\n*   461:             return writer.toString();\n    462:         } catch (IOException ioe) {\n    463:             //should be impossible\n    464:             throw new UnhandledException(ioe);\n    465:         }\n    466:     }\n\n    497:     public static void escapeHtml(Writer writer, String string) throws IOException {\n*   498:         if (writer == null ) {\n    499:             throw new IllegalArgumentException (\"The Writer must not be null.\");\n    500:         }\n*   501:         if (string == null) {\n    502:             return;\n    503:         }\n*   504:         Entities.HTML40.escape(writer, string);\n*   505:     }"
}
```

_27.649s_

### Turn 2

**Hypothesis.** The bug is in the Entities.escape method, which iterates over the string using char-based indexing and fails to handle surrogate pairs (Unicode codepoints > U+FFFF). The fix requires updating the iteration logic to use code points (e.g., Character.codePointAt) instead of individual chars.

**Verdict on previous experiment.** `supported` (quote verified)
> Entities.HTML40.escape(writer, string);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The Entities.escape method will show a loop that iterates over the string using charAt(i) and processes each char individually, without checking for surrogate pairs.

**Probe.** `source` `org.apache.commons.lang.Entities#escape`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang.Entities",
  "total_lines": 990,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    796:     public String escape(String str) {\n    797:         StringWriter stringWriter = createStringWriter(str);\n    798:         try {\n    799:             this.escape(stringWriter, str);\n    800:         } catch (IOException e) {\n    801:             // This should never happen because ALL the StringWriter methods called by #escape(Writer, String) do not\n    802:             // throw IOExceptions.\n    803:             throw new UnhandledException(e);\n    804:         }\n    805:         return stringWriter.toString();\n    806:     }\n\n    825:     public void escape(Writer writer, String str) throws IOException {\n*   826:         int len = str.length();\n*   827:         for (int i = 0; i < len; i++) {\n*   828:             char c = str.charAt(i);\n*   829:             String entityName = this.entityName(c);\n*   830:             if (entityName == null) {\n*   831:                 if (c > 0x7F) {\n*   832:                     writer.write(\"&#\");\n*   833:                     writer.write(Integer.toString(c, 10));\n*   834:                     writer.write(';');\n    835:                 } else {\n    836:                     writer.write(c);\n    837:                 }\n    838:             } else {\n    839:                 writer.write('&');\n    840:                 writer.write(entityName);\n    841:                 writer.write(';');\n    842:             }\n    843:         }\n*   844:     }"
}
```

_11.519s_

### Turn 3

**Hypothesis.** The Entities.escape method iterates over the string using char-based indexing (charAt(i)), which treats surrogate pairs as two separate characters. When a character is a surrogate, it is processed individually, leading to incorrect HTML entity generation. The fix is to use Character.codePointAt(str, i) and increment the loop index by Character.charCount(codePoint) to correctly handle supplementary characters.

**Verdict on previous experiment.** `supported` (quote verified)
> for (int i = 0; i < len; i++) { char c = str.charAt(i);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve changing the loop to iterate over code points instead of chars, using Character.codePointAt and Character.charCount, which will correctly identify the full Unicode character and generate a single HTML entity.

**Concluded**: `Algorithm/Method`

_6.825s_
