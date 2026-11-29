# Defects4J ODC Classification Report: Mockito-28

- Version: `28b`
- Work directory: `C:\d4j-work\study-work\prefix\Mockito_28b`
- Generated: `2026-11-27T14:10:41+00:00`

## Failure Summary
- `org.mockitousage.bugs.InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest::mock_should_be_injected_once_and_in_the_best_matching_type`: junit.framework.AssertionFailedError: expected same:<java.lang.Object@59d3495a> was not:<mockedBean>

## Suspicious Frames
- `org.mockitousage.bugs.InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest.mock_should_be_injected_once_and_in_the_best_matching_type` at `InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest.java:33`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is an algorithmic flaw in how mock candidates are filtered. The current implementation treats all assignable types equally, failing to respect the requirement to prefer exact type matches. This is a classic Algorithm/Method defect as it involves correcting the logic of a local procedure.

## Scientific Loop

- Turns: `6`
- Termination: `model concluded on its own`
- Loop duration: `1206.446s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify TypeBasedCandidateFilter to filter for exact type matches first. If any exact matches are found, return only those to the next filter. If no exact matches are found, return the assignable matches as it currently does.

### Turn 1

**Hypothesis.** The Mockito injection mechanism is failing to correctly prioritize field injection by type, likely because it is not properly checking for exact type matches before falling back to ancestor types or is incorrectly matching fields when multiple candidates exist.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The code responsible for field injection (likely in InjectingAnnotationEngine or a related class) will show a flawed selection algorithm that does not correctly distinguish between exact type matches and supertype matches.

**Probe.** `source` `org.mockito.internal.configuration.InjectingAnnotationEngine`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.configuration.InjectingAnnotationEngine",
  "total_lines": 158,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 33,
      "end_line": 35,
      "signature": "public Object createMockFor(Annotation annotation, Field field) {",
      "executed_lines": 1
    },
    {
      "line": 53,
      "end_line": 56,
      "signature": "public void process(Class<?> clazz, Object testInstance) {",
      "executed_lines": 3
    },
    {
      "line": 58,
      "end_line": 71,
      "signature": "private void processInjectMocks(final Class<?> clazz, final Object testInstance) {",
      "executed_lines": 10
    },
    {
      "line": 73,
      "end_line": 83,
      "signature": "private void processIndependentAnnotations(final Class<?> clazz, final Object testInstance) {",
      "executed_lines": 6
    },
    {
      "line": 85,
      "end_line": 91,
      "signature": "void assertNoAnnotations(final Field field, final Class ... annotations) {",
      "executed_lines": 3
    },
    {
      "line": 102,
      "end_line": 114,
      "signature": "public void injectMocks(final Object testClass) {",
      "executed_lines": 9
    },
    {
      "line": 123,
      "end_line": 133,
      "signature": "private static Set<Field> scanForInjection(final Object testClass, final Class<?> clazz) {",
      "executed_lines": 6
    },
    {
      "line": 135,
      "end_line": 157,
      "signature": "private static Set<Object> scanMocks(final Object testClass, final Class<?> clazz) {",
      "executed_lines": 13
    }
  ],
  "hint": "file is 158 lines; request 'Class#methodName' or 'Class:START-END' (max 150 lines)"
}
```

_293.848s_

### Turn 2

**Hypothesis.** The injection logic in InjectingAnnotationEngine is likely delegating to a helper that performs field injection by type, but it fails to prioritize exact type matches over supertype matches when multiple candidates are available.

**Verdict on previous experiment.** `supported` (quote verified)
> private void processInjectMocks(final Class<?> clazz, final Object testInstance) {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The method responsible for finding the mock to inject into a field will iterate over available mocks and pick the first one that is assignable to the field type, without checking if a more specific (exact) type match exists.

**Probe.** `source` `org.mockito.internal.configuration.InjectingAnnotationEngine:58-71`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.configuration.InjectingAnnotationEngine",
  "total_lines": 158,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "     58:     private void processInjectMocks(final Class<?> clazz, final Object testInstance) {\n*    59:         Class<?> classContext = clazz;\n*    60:         while (classContext != Object.class) {\n     61:             //this injects mocks\n*    62:             Field[] fields = classContext.getDeclaredFields();\n*    63:             for (Field field : fields) {\n*    64:                 if (field.isAnnotationPresent(InjectMocks.class)) {\n*    65:                     assertNoAnnotations(field, Mock.class, MockitoAnnotations.Mock.class, Captor.class);\n*    66:                     injectMocks(testInstance);\n     67:                 }\n     68:             }\n*    69:             classContext = classContext.getSuperclass();\n*    70:         }\n*    71:     }"
}
```

_311.17s_

### Turn 3

**Hypothesis.** The injection logic is delegated to the injectMocks method, which likely iterates over fields and mocks, but fails to prioritize exact type matches over supertype matches when selecting a mock for a field.

**Verdict on previous experiment.** `supported` (quote verified)
> injectMocks(testInstance);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The injectMocks method will show a loop that selects the first mock assignable to the field type, without checking if a more specific type match exists.

**Probe.** `source` `org.mockito.internal.configuration.InjectingAnnotationEngine:102-114`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.configuration.InjectingAnnotationEngine",
  "total_lines": 158,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    102:     public void injectMocks(final Object testClass) {\n*   103:         Class<?> clazz = testClass.getClass();\n*   104:         Set<Field> mockDependents = new HashSet<Field>();\n*   105:         Set<Object> mocks = new HashSet<Object>();\n    106:         \n*   107:         while (clazz != Object.class) {\n*   108:             mockDependents.addAll(scanForInjection(testClass, clazz));\n*   109:             mocks.addAll(scanMocks(testClass, clazz));\n*   110:             clazz = clazz.getSuperclass();\n    111:         }\n    112:         \n*   113:         new DefaultInjectionEngine().injectMocksOnFields(mockDependents, mocks, testClass);\n*   114:     }"
}
```

_2.071s_

### Turn 4

**Hypothesis.** The injection logic is delegated to DefaultInjectionEngine, which performs the actual field injection. The bug is that this engine does not correctly prioritize exact type matches over supertype matches when selecting a mock for a field.

**Verdict on previous experiment.** `supported` (quote verified)
> new DefaultInjectionEngine().injectMocksOnFields(mockDependents, mocks, testClass);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The DefaultInjectionEngine.injectMocksOnFields method will iterate over mocks and fields, selecting the first mock that is assignable to the field type, without checking if a more specific (exact) type match exists.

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

_318.582s_

### Turn 5

**Hypothesis.** The injection engine uses a chain of filters (TypeBasedCandidateFilter, NameBasedCandidateFilter, FinalMockCandidateFilter) to select mocks. The bug is that the TypeBasedCandidateFilter does not correctly prioritize exact type matches over supertype matches when multiple candidates are available, leading to incorrect injection.

**Verdict on previous experiment.** `supported` (quote verified)
> private final MockCandidateFilter mockCandidateFilter = new TypeBasedCandidateFilter(new NameBasedCandidateFilter(new FinalMockCandidateFilter()));

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The TypeBasedCandidateFilter will be found to iterate through all available mocks and return the first one that is assignable to the field type, without checking if a more specific (exact) type match exists in the set of candidates.

**Probe.** `source` `org.mockito.internal.configuration.injection.TypeBasedCandidateFilter`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.configuration.injection.TypeBasedCandidateFilter",
  "total_lines": 26,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "      1: package org.mockito.internal.configuration.injection;\n      2: \n      3: import java.lang.reflect.Field;\n      4: import java.util.ArrayList;\n      5: import java.util.Collection;\n      6: import java.util.List;\n      7: \n      8: public class TypeBasedCandidateFilter implements MockCandidateFilter {\n      9: \n     10:     MockCandidateFilter next;\n     11: \n*    12:     public TypeBasedCandidateFilter(MockCandidateFilter next) {\n*    13:         this.next = next;\n*    14:     }\n     15: \n     16:     public OngoingInjecter filterCandidate(Collection<Object> mocks, Field field, Object fieldInstance) {\n*    17:         List<Object> mockTypeMatches = new ArrayList<Object>();\n*    18:         for (Object mock : mocks) {\n*    19:             if (field.getType().isAssignableFrom(mock.getClass())) {\n*    20:                 mockTypeMatches.add(mock);\n     21:             }\n*    22:         }\n     23: \n*    24:         return next.filterCandidate(mockTypeMatches, field, fieldInstance);\n     25:     }\n     26: }"
}
```

_269.227s_

### Turn 6

**Hypothesis.** The TypeBasedCandidateFilter collects all mocks that are assignable to the field type, but it does not prioritize exact type matches. When multiple mocks are assignable (e.g., a mock of the exact type and a mock of a supertype), it passes all of them to the next filter (NameBasedCandidateFilter), which may then pick the wrong one if the names don't match perfectly or if the logic is ambiguous. The fix is to prioritize exact type matches within the TypeBasedCandidateFilter.

**Verdict on previous experiment.** `supported` (quote verified)
> if (field.getType().isAssignableFrom(mock.getClass())) {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve modifying TypeBasedCandidateFilter to first check for exact type matches and only return those if any exist, otherwise falling back to assignable types.

**Concluded**: `Algorithm/Method`

_11.548s_
