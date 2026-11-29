# Defects4J ODC Classification Report: Lang-28

- Version: `28b`
- Work directory: `C:\d4j-work\study-work\postfix\Lang_28b`
- Generated: `2026-11-27T18:01:02+00:00`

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
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is an algorithmic error where the code assumes all characters fit into a single 16-bit char. The fix requires implementing the correct logic to handle supplementary characters by splitting them into surrogate pairs, which is a classic Algorithm/Method defect.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `4.664s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: if(entityValue > 0xFFFF) { char[] chrs = Character.toChars(entityValue); out.write(chrs[0]); out.write(chrs[1]); } else { out.write(entityValue); }

### Turn 1

**Hypothesis.** The NumericEntityUnescaper fails to correctly handle supplementary characters (code points > 0xFFFF) because it writes the entity value directly to the output stream as a single char, which is insufficient for characters requiring a surrogate pair in UTF-16.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The NumericEntityUnescaper.translate method will be found to write the entityValue directly to the output stream without checking if it exceeds 0xFFFF, and the fix will involve adding a check to handle supplementary characters by converting them to a surrogate pair.

**Probe.** `source` `org.apache.commons.lang3.text.translate.NumericEntityUnescaper`

**Observation.**

```json
{
  "class_name": "org.apache.commons.lang3.text.translate.NumericEntityUnescaper",
  "total_lines": 68,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "      1: /*\n      2:  * Licensed to the Apache Software Foundation (ASF) under one or more\n      3:  * contributor license agreements.  See the NOTICE file distributed with\n      4:  * this work for additional information regarding copyright ownership.\n      5:  * The ASF licenses this file to You under the Apache License, Version 2.0\n      6:  * (the \"License\"); you may not use this file except in compliance with\n      7:  * the License.  You may obtain a copy of the License at\n      8:  * \n      9:  *      http://www.apache.org/licenses/LICENSE-2.0\n     10:  * \n     11:  * Unless required by applicable law or agreed to in writing, software\n     12:  * distributed under the License is distributed on an \"AS IS\" BASIS,\n     13:  * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.\n     14:  * See the License for the specific language governing permissions and\n     15:  * limitations under the License.\n     16:  */\n     17: package org.apache.commons.lang3.text.translate;\n     18: \n     19: import java.io.IOException;\n     20: import java.io.Writer;\n     21: \n     22: /**\n     23:  * Translate XML numeric entities of the form &#[xX]?\\d+; to \n     24:  * the specific codepoint.\n     25:  * \n     26:  * @author Apache Software Foundation\n     27:  * @since 3.0\n     28:  */\n*    29: public class NumericEntityUnescaper extends CharSequenceTranslator {\n     30: \n     31:     /**\n     32:      * {@inheritDoc}\n     33:      */\n     34:     @Override\n     35:     public int translate(CharSequence input, int index, Writer out) throws IOException {\n     36:         // TODO: Protect from ArrayIndexOutOfBounds\n*    37:         if(input.charAt(index) == '&' && input.charAt(index + 1) == '#') {\n*    38:             int star
... [truncated — full observation was 3181 chars]
```

_1.771s_

### Turn 2

**Hypothesis.** The NumericEntityUnescaper fails to correctly handle supplementary characters (code points > 0xFFFF) because it writes the entity value directly to the output stream as a single char (via out.write(int)), which is insufficient for characters requiring a surrogate pair in UTF-16.

**Verdict on previous experiment.** `supported` (quote verified)
> out.write(entityValue);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve checking if entityValue > 0xFFFF and, if so, converting it to a surrogate pair using Character.toChars(entityValue) before writing to the output stream.

**Concluded**: `Algorithm/Method`

_2.893s_
