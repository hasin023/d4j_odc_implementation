# Defects4J ODC Classification Report: Mockito-8

- Version: `8b`
- Work directory: `C:\d4j-work\study-work\prefix\Mockito_8b`
- Generated: `2026-11-27T12:31:23+00:00`

## Failure Summary
- `org.mockito.internal.util.reflection.GenericMetadataSupportTest::typeVariable_of_self_type`: java.lang.StackOverflowError
- `org.mockitousage.verification.VerificationAfterDelayTest::shouldFailVerificationWithWrongTimes`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `$java.util.List$$EnhancerByMockitoWithCGLIB$$21c3cf3d.clear` at `at $java.util.List$$EnhancerByMockitoWithCGLIB$$21c3cf3d.clear(<generated>)`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic infinite recursion in an algorithm. The fix requires changing the algorithm to handle cycles, which fits the Algorithm/Method ODC type perfectly.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `6.35s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify getActualTypeArgumentFor to accept a Set<TypeVariable> of visited types, checking for presence before recursing, or otherwise implement a cycle-detection mechanism.

### Turn 1

**Hypothesis.** The StackOverflowError in GenericMetadataSupport.getActualTypeArgumentFor is caused by infinite recursion when resolving generic type variables that refer to themselves (self-referencing generics). The method likely lacks a mechanism to detect or break cycles in the type resolution process.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for GenericMetadataSupport.getActualTypeArgumentFor will show a recursive call that does not track visited types or depth, leading to infinite recursion when encountering self-referencing type bounds.

**Probe.** `source` `org.mockito.internal.util.reflection.GenericMetadataSupport`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.util.reflection.GenericMetadataSupport",
  "total_lines": 626,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 66,
      "end_line": 84,
      "signature": "protected void registerTypeVariablesOn(Type classType) {",
      "executed_lines": 11
    },
    {
      "line": 86,
      "end_line": 90,
      "signature": "protected void registerTypeParametersOn(TypeVariable[] typeParameters) {",
      "executed_lines": 3
    },
    {
      "line": 92,
      "end_line": 97,
      "signature": "private void registerTypeVariableIfNotPresent(TypeVariable typeVariable) {",
      "executed_lines": 3
    },
    {
      "line": 104,
      "end_line": 109,
      "signature": "private BoundedType boundsOf(TypeVariable typeParameter) {",
      "executed_lines": 2
    },
    {
      "line": 116,
      "end_line": 129,
      "signature": "private BoundedType boundsOf(WildcardType wildCard) {",
      "executed_lines": 0
    },
    {
      "line": 136,
      "end_line": 136,
      "signature": "public abstract Class<?> rawType();",
      "executed_lines": 0
    },
    {
      "line": 143,
      "end_line": 145,
      "signature": "public List<Type> extraInterfaces() {",
      "executed_lines": 0
    },
    {
      "line": 150,
      "end_line": 152,
      "signature": "public Class<?>[] rawExtraInterfaces() {",
      "executed_lines": 0
    },
    {
      "line": 157,
      "end_line": 159,
      "signature": "public boolean hasRawExtraInterfaces() {",
      "executed_lines": 0
    },
    {
      "line": 166,
      "end_line": 179,
      "signature": "public Map<TypeVariable, Type> actualTypeArguments() {",
      "executed_lines": 0
    },
    {
      "line": 181,
      "end_line": 189,
      "signature": "protected Type getActualTypeArgumentFor(TypeVariable typeParameter) {",
      "executed_lines": 4
    },
    {
      "line": 199,
      "end_line": 214,
      "signature": "public 
... [truncated — full observation was 7781 chars]
```

_1.935s_

### Turn 2

**Hypothesis.** The StackOverflowError is caused by infinite recursion in GenericMetadataSupport.getActualTypeArgumentFor when resolving self-referencing generic types (e.g., T extends GenericsSelfReference<T>). The method lacks a mechanism to detect cycles in the type resolution process, causing it to repeatedly attempt to resolve the same type variable.

**Verdict on previous experiment.** `supported` (quote verified)
> protected Type getActualTypeArgumentFor(TypeVariable typeParameter) {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The implementation of getActualTypeArgumentFor will show a recursive call that does not track visited types, leading to infinite recursion when encountering self-referencing type bounds.

**Probe.** `source` `org.mockito.internal.util.reflection.GenericMetadataSupport:181-197`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.util.reflection.GenericMetadataSupport",
  "total_lines": 626,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "    181:     protected Type getActualTypeArgumentFor(TypeVariable typeParameter) {\n*   182:         Type type = this.contextualActualTypeParameters.get(typeParameter);\n*   183:         if (type instanceof TypeVariable) {\n*   184:             TypeVariable typeVariable = (TypeVariable) type;\n*   185:             return getActualTypeArgumentFor(typeVariable);\n    186:         }\n    187: \n    188:         return type;\n    189:     }\n    190: \n    191: \n    192: \n    193:     /**\n    194:      * Resolve current method generic return type to a {@link GenericMetadataSupport}.\n    195:      *\n    196:      * @param method Method to resolve the return type.\n    197:      * @return {@link GenericMetadataSupport} representing this generic return type."
}
```

_1.731s_

### Turn 3

**Hypothesis.** The method getActualTypeArgumentFor performs recursive resolution of type variables without tracking visited variables, leading to infinite recursion when a type variable maps to itself (directly or indirectly).

**Verdict on previous experiment.** `supported` (quote verified)
> return getActualTypeArgumentFor(typeVariable);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** Adding a set of visited type variables to the method signature or using a thread-local/stateful tracker will break the recursion and fix the StackOverflowError.

**Concluded**: `Algorithm/Method`

_2.684s_
