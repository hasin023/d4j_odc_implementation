# Defects4J ODC Classification Report: Lang-28

- Version: `28b`
- Work directory: `C:\d4j-work\study-work\prefix\Lang_28b`
- Generated: `2026-11-27T18:00:57+00:00`

## Failure Summary
- `org.apache.commons.lang3.text.translate.NumericEntityUnescaperTest::testSupplementaryUnescaping`: junit.framework.ComparisonFailure: Failed to unescape numeric entities supplementary characters expected:<[𐰢]> but was:<[ఢ]>

## Suspicious Frames
- `org.apache.commons.lang3.text.translate.NumericEntityUnescaperTest.testSupplementaryUnescaping` at `NumericEntityUnescaperTest.java:33`
- `org.apache.commons.lang3.builder.Builder.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.concurrent.ConcurrentInitializer.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.exception.ExceptionContext.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.mutable.Mutable.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.text.FormatFactory.` at `coverage: line_rate=1.00`
- `org.apache.commons.lang3.text.translate.NumericEntityUnescaper.` at `org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java:48`
- `org.apache.commons.lang3.text.translate.CharSequenceTranslator.` at `org/apache/commons/lang3/text/translate/CharSequenceTranslator.java:93`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic case of failing to handle Unicode supplementary characters. The code correctly parses the numeric entity but uses an API (Writer.write(int)) that only supports the Basic Multilingual Plane (BMP). The fix requires using Character.toChars(int) to convert the code point into a char array (surrogate pair) and writing that array to the writer.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `4.9s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Change 'out.write(entityValue);' to 'out.write(Character.toChars(entityValue));' in NumericEntityUnescaper.java.

### Turn 1

**Hypothesis.** The NumericEntityUnescaper is failing to correctly handle supplementary characters (code points > 0xFFFF) because it does not correctly convert the integer entity value back into a surrogate pair (two chars) when writing the result, or it is misinterpreting the input string's structure.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The NumericEntityUnescaper.translate method will be found to be using a single char write or an incorrect conversion method for supplementary characters, which can be verified by examining the implementation of the translate method in NumericEntityUnescaper.java.

**Probe.** `source` `NumericEntityUnescaper#translate`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.text.translate.NumericEntityUnescaper",
  "total_lines": 68,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "     35:     public int translate(CharSequence input, int index, Writer out) throws IOException {\n     36:         // TODO: Protect from ArrayIndexOutOfBounds\n*    37:         if(input.charAt(index) == '&' && input.charAt(index + 1) == '#') {\n*    38:             int start = index + 2;\n*    39:             boolean isHex = false;\n     40: \n*    41:             char firstChar = input.charAt(start);\n*    42:             if(firstChar == 'x' || firstChar == 'X') {\n     43:                 start++;\n     44:                 isHex = true;\n     45:             }\n     46: \n*    47:             int end = start;\n*    48:             while(input.charAt(end) != ';') {\n*    49:                 end++;\n     50:             }\n     51: \n     52:             int entityValue;\n     53:             try {\n*    54:                 if(isHex) {\n     55:                     entityValue = Integer.parseInt(input.subSequence(start, end).toString(), 16);\n     56:                 } else {\n*    57:                     entityValue = Integer.parseInt(input.subSequence(start, end).toString(), 10);\n     58:                 }\n     59:             } catch(NumberFormatException nfe) {\n     60:                 return 0;\n*    61:             }\n     62: \n*    63:                 out.write(entityValue);\n*    64:             return 2 + (end - start) + (isHex ? 1 : 0) + 1;\n     65:         }\n     66:         return 0;\n     67:     }"
}
```

_1.801s_

### Turn 2

**Hypothesis.** The NumericEntityUnescaper.translate method uses out.write(int) which writes a single char (UTF-16 code unit) for the entityValue. When the entityValue is a supplementary character (code point > 0xFFFF), it requires a surrogate pair (two chars) to be represented in Java. The current implementation fails to convert the code point into a surrogate pair before writing it to the output stream.

**Verdict on previous experiment.** `supported` (quote verified)
> out.write(entityValue);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve replacing out.write(entityValue) with a call that handles supplementary characters, such as Character.toChars(entityValue) or a similar mechanism that writes the surrogate pair to the writer.

**Concluded**: `Algorithm/Method`

_3.099s_
