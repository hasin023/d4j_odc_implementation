# Defects4J ODC Classification Report: Mockito-28

- Version: `28b`
- Work directory: `C:\d4j-work\study-work\postfix\Mockito_28b`
- Generated: `2026-11-27T14:10:46+00:00`

## Failure Summary
- `org.mockitousage.bugs.InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest::mock_should_be_injected_once_and_in_the_best_matching_type`: junit.framework.AssertionFailedError: expected same:<java.lang.Object@59d3495a> was not:<mockedBean>

## Suspicious Frames
- `org.mockitousage.bugs.InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest.mock_should_be_injected_once_and_in_the_best_matching_type` at `InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest.java:33`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a clear violation of the intended algorithm for mock injection. The code fails to update the state (the `mocks` set) after an injection occurs, allowing the same mock to be reused. This is a classic procedural error in the implementation of the injection algorithm.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `5.193s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: In `injectMockCandidate`, change `mockCandidateFilter.filterCandidate(mocks, field, fieldInstance).thenInject();` to `Object injected = mockCandidateFilter.filterCandidate(mocks, field, fieldInstance).thenInject(); mocks.remove(injected);`

### Turn 1

**Hypothesis.** The bug occurs because the injection engine does not remove a mock from the set of available candidates after it has been successfully injected into a field. This allows the same mock to be injected into multiple fields, violating the expectation that a mock should be injected only once.

**Testing.** `Algorithm/Method` vs `Assignment/Initialization`
**Prediction.** The `DefaultInjectionEngine` will show that `injectMockCandidate` iterates through fields and calls `thenInject()` without updating the `mocks` set to remove the successfully injected mock.

**Probe.** `source` `org.mockito.internal.configuration.DefaultInjectionEngine`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.configuration.DefaultInjectionEngine",
  "total_lines": 103,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "      1: /*\n      2:  * Copyright (c) 2007 Mockito contributors\n      3:  * This program is made available under the terms of the MIT License.\n      4:  */\n      5: package org.mockito.internal.configuration;\n      6: \n      7: import org.mockito.exceptions.Reporter;\n      8: import org.mockito.exceptions.base.MockitoException;\n      9: import org.mockito.internal.configuration.injection.FinalMockCandidateFilter;\n     10: import org.mockito.internal.configuration.injection.MockCandidateFilter;\n     11: import org.mockito.internal.configuration.injection.NameBasedCandidateFilter;\n     12: import org.mockito.internal.configuration.injection.TypeBasedCandidateFilter;\n     13: import org.mockito.internal.util.reflection.FieldInitializer;\n     14: \n     15: import java.lang.reflect.Field;\n     16: import java.util.Arrays;\n     17: import java.util.Comparator;\n     18: import java.util.HashSet;\n     19: import java.util.Set;\n     20: \n     21: /**\n     22:  * Initializes mock/spies dependencies for fields annotated with &#064;InjectMocks\n     23:  * <p/>\n     24:  * See {@link org.mockito.MockitoAnnotations}\n     25:  */\n*    26: public class DefaultInjectionEngine {\n     27: \n*    28:     private final MockCandidateFilter mockCandidateFilter = new TypeBasedCandidateFilter(new NameBasedCandidateFilter(new FinalMockCandidateFilter()));\n*    29:     private Comparator<Field> supertypesLast = new Comparator<Field>() {\n     30:         public int compare(Field field1, Field field2) {\n     31:             Class<?> field1Type = field1.getType();\n     32:             Class<?> field2Type = field2.getType();\n     33: \n     34:             if(field1Type.isAssignableFrom(field2Type)) {\n     35:                 return 1;\n     36:             }\n     37:     
... [truncated — full observation was 5286 chars]
```

_1.949s_

### Turn 2

**Hypothesis.** The `injectMockCandidate` method fails to remove the injected mock from the `mocks` set after injection, which contradicts the documented algorithm in the class Javadoc (line 62: 'remove mock from mocks copy (mocks are just injected once)'). This causes the same mock to be available for subsequent fields, leading to incorrect injection.

**Verdict on previous experiment.** `supported` (quote verified)
> mockCandidateFilter.filterCandidate(mocks, field, fieldInstance).thenInject();

**Testing.** `Algorithm/Method` vs `Assignment/Initialization`
**Prediction.** The fix will involve capturing the result of `thenInject()` and removing it from the `mocks` set, as indicated by the provided diff.

**Concluded**: `Algorithm/Method`

_3.245s_
