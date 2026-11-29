# Defects4J ODC Classification Report: Lang-42

- Version: `42b`
- Work directory: `C:\d4j-work\study-work\postfix\Lang_42b`
- Generated: `2026-11-27T19:01:23+00:00`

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
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The defect is a failure to correctly process Unicode supplementary characters. The fix requires changing the algorithm used to iterate over the string (from char-based to code-point-based) and updating the loop control flow. This is a classic Algorithm/Method defect as it involves reimplementing the processing logic for characters.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `7.827s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Change 'char c = str.charAt(i);' to 'int c = Character.codePointAt(str, i);' and update the loop logic to increment 'i' when a supplementary character is processed.

### Turn 1

**Hypothesis.** The StringEscapeUtils.escapeHtml method iterates over the string using charAt(i), which treats supplementary characters (represented as surrogate pairs in Java) as two separate characters. This causes the escape logic to process each surrogate individually, resulting in two separate HTML entities instead of one combined entity for the full Unicode codepoint.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code of Entities.escape will show a loop using charAt(i) and processing each char independently, failing to account for Character.isSupplementaryCodePoint or similar mechanisms to handle surrogate pairs.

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

_3.569s_

### Turn 2

**Hypothesis.** The escape method iterates through the string using charAt(i), which incorrectly treats supplementary Unicode characters (represented as surrogate pairs in Java) as two separate characters. This leads to the generation of two separate HTML entities instead of one combined entity for the full Unicode codepoint.

**Verdict on previous experiment.** `supported` (quote verified)
> char c = str.charAt(i);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve replacing charAt(i) with Character.codePointAt(str, i) and adjusting the loop index to handle the 2-char surrogate pair correctly.

**Concluded**: `Algorithm/Method`

_4.257s_
