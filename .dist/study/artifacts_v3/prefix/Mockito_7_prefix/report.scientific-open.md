# Defects4J ODC Classification Report: Mockito-7

- Version: `7b`
- Work directory: `C:\d4j-work\study-work\prefix\Mockito_7b`
- Generated: `2026-11-27T12:31:07+00:00`

## Failure Summary
- `org.mockitousage.bugs.deepstubs.DeepStubFailingWhenGenricNestedAsRawTypeTest::discoverDeepMockingOfGenerics`: org.mockito.exceptions.base.MockitoException: Raw extraction not supported for : 'null'
- `org.mockitousage.verification.VerificationAfterDelayTest::shouldFailVerificationWithWrongTimes`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `$java.util.List$$EnhancerByMockitoWithCGLIB$$b6d2a25d.clear` at `at $java.util.List$$EnhancerByMockitoWithCGLIB$$b6d2a25d.clear(<generated>)`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The bug is an algorithmic error in how Mockito handles deep stubbing of nested generic types. The code fails to correctly resolve the generic type information for the nested call, leading to a null value being passed to the mock creation logic. This is a classic Algorithm/Method defect as it involves the logic for resolving types in a chain of calls.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `22.831s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the deepStub method or the way it retrieves GenericMetadataSupport to correctly resolve the generic type of the return value, even when nested, by properly traversing the generic type hierarchy.

### Turn 1

**Hypothesis.** The error 'Raw extraction not supported for : null' occurs because the GenericMetadataSupport object fails to correctly resolve the generic type information for nested calls in deep stubbing, leading to a null return type being passed to a method that expects a valid type.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code for ReturnsDeepStubs or GenericMetadataSupport will show that the logic for extracting generic types from the return type of a method call does not handle nested generic types correctly, resulting in a null value being passed to the raw extraction logic.

**Probe.** `source` `org.mockito.internal.stubbing.defaultanswers.ReturnsDeepStubs`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.stubbing.defaultanswers.ReturnsDeepStubs",
  "total_lines": 167,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 47,
      "end_line": 57,
      "signature": "public Object answer(InvocationOnMock invocation) throws Throwable {",
      "executed_lines": 5
    },
    {
      "line": 59,
      "end_line": 75,
      "signature": "private Object deepStub(InvocationOnMock invocation, GenericMetadataSupport returnTypeGenericMetadata) throws Throwable {",
      "executed_lines": 5
    },
    {
      "line": 88,
      "end_line": 94,
      "signature": "private Object newDeepStubMock(GenericMetadataSupport returnTypeGenericMetadata, Object parentMock) {",
      "executed_lines": 4
    },
    {
      "line": 96,
      "end_line": 103,
      "signature": "private MockSettings withSettingsUsing(GenericMetadataSupport returnTypeGenericMetadata, MockCreationSettings parentMockSettings) {",
      "executed_lines": 4
    },
    {
      "line": 105,
      "end_line": 107,
      "signature": "private MockSettings propagateSerializationSettings(MockSettings mockSettings, MockCreationSettings parentMockSettings) {",
      "executed_lines": 1
    },
    {
      "line": 109,
      "end_line": 111,
      "signature": "private ReturnsDeepStubs returnsDeepStubsAnswerUsing(final GenericMetadataSupport returnTypeGenericMetadata) {",
      "executed_lines": 1
    },
    {
      "line": 113,
      "end_line": 116,
      "signature": "private Object recordDeepStubAnswer(final Object mock, InvocationContainerImpl container) throws Throwable {",
      "executed_lines": 2
    },
    {
      "line": 118,
      "end_line": 121,
      "signature": "protected GenericMetadataSupport actualParameterizedType(Object mock) {",
      "executed_lines": 2
    },
    {
      "line": 128,
      "end_line": 130,
      "signature": "public ReturnsDeepStubsSerializationFallback(GenericMetadataSupport returnTy
... [truncated — full observation was 2953 chars]
```

_17.349s_

### Turn 2

**Hypothesis.** The deepStub method in ReturnsDeepStubs fails to correctly handle nested generic types because it relies on GenericMetadataSupport, which is not correctly resolving the type information for the nested call chain, leading to a null return type being passed to the raw extraction logic.

**Verdict on previous experiment.** `supported` (quote verified)
> private Object deepStub(InvocationOnMock invocation, GenericMetadataSupport returnTypeGenericMetadata) throws Throwable {

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The implementation of deepStub or the way it calls GenericMetadataSupport will show that it does not correctly propagate or resolve the generic type information for nested calls, and the fix will involve updating the algorithm to correctly extract the generic type.

**Probe.** `source` `org.mockito.internal.stubbing.defaultanswers.ReturnsDeepStubs:59-86`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.stubbing.defaultanswers.ReturnsDeepStubs",
  "total_lines": 167,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "     59:     private Object deepStub(InvocationOnMock invocation, GenericMetadataSupport returnTypeGenericMetadata) throws Throwable {\n*    60:         InternalMockHandler<Object> handler = new MockUtil().getMockHandler(invocation.getMock());\n*    61:         InvocationContainerImpl container = (InvocationContainerImpl) handler.getInvocationContainer();\n     62: \n     63:         // matches invocation for verification\n*    64:         for (StubbedInvocationMatcher stubbedInvocationMatcher : container.getStubbedInvocations()) {\n     65:             if (container.getInvocationForStubbing().matches(stubbedInvocationMatcher.getInvocation())) {\n     66:                 return stubbedInvocationMatcher.answer(invocation);\n     67:             }\n     68:         }\n     69: \n     70:         // record deep stub answer\n*    71:         return recordDeepStubAnswer(\n*    72:                 newDeepStubMock(returnTypeGenericMetadata, invocation.getMock()),\n     73:                 container\n     74:         );\n     75:     }\n     76: \n     77:     /**\n     78:      * Creates a mock using the Generics Metadata.\n     79:      *\n     80:      * <li>Finally as we want to mock the actual type, but we want to pass along the contextual generics meta-data\n     81:      * that was resolved for the current return type, for this to happen we associate to the mock an new instance of\n     82:      * {@link ReturnsDeepStubs} answer in which we will store the returned type generic metadata.\n     83:      *\n     84:      * @param returnTypeGenericMetadata The metadata to use to create the new mock.\n     85:      * @param parentMock The parent of the current deep stub mock.\n     86:      * @return The mock"
}
```

_1.948s_

### Turn 3

**Hypothesis.** The deepStub method fails because it does not correctly resolve the generic type metadata for nested calls. When a method returns a generic type, the current implementation of ReturnsDeepStubs does not properly extract the nested generic information, causing the subsequent mock creation to fail with a null type, which leads to the 'Raw extraction not supported' error.

**Verdict on previous experiment.** `supported` (quote verified)
> return recordDeepStubAnswer(newDeepStubMock(returnTypeGenericMetadata, invocation.getMock()), container);

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve modifying the algorithm in ReturnsDeepStubs (or the way it interacts with GenericMetadataSupport) to correctly resolve the generic type metadata for nested calls, ensuring that a valid type is passed to newDeepStubMock instead of null.

**Concluded**: `Algorithm/Method`

_3.533s_
