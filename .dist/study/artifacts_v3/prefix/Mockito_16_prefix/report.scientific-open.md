# Defects4J ODC Classification Report: Mockito-16

- Version: `16b`
- Work directory: `C:\d4j-work\study-work\prefix\Mockito_16b`
- Generated: `2026-11-27T15:07:37+00:00`

## Failure Summary
- `org.mockitousage.bugs.StubbingMocksThatAreConfiguredToReturnMocksTest::shouldAllowStubbingMocksConfiguredWithRETURNS_MOCKS`: org.mockito.exceptions.misusing.MissingMethodInvocationException:

## Suspicious Frames
- `org.mockitousage.bugs.StubbingMocksThatAreConfiguredToReturnMocksTest.shouldAllowStubbingMocksConfiguredWithRETURNS_MOCKS` at `StubbingMocksThatAreConfiguredToReturnMocksTest.java:19`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The failure occurs because the method call on the mock is not being recorded in the MockingProgress. This is an algorithmic issue in how Mockito handles method calls that return other mocks, specifically when using RETURNS_MOCKS. The fix requires changing the logic that records these calls.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `6.514s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Modify the MockHandler or the way method calls are intercepted to ensure that the method invocation is correctly registered in the MockingProgress even when the method returns a mock object.

### Turn 1

**Hypothesis.** The mock created with RETURNS_MOCKS is returning a mock object for the method call, which causes the 'when()' method to receive a mock instead of the expected method invocation, triggering the MissingMethodInvocationException.

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The stack trace or source code will show that the mock object returned by RETURNS_MOCKS is being incorrectly processed by the MockingProgress or MockHandler, failing to register the method invocation correctly.

**Probe.** `full_stack_trace` `org.mockitousage.bugs.StubbingMocksThatAreConfiguredToReturnMocksTest::shouldAllowStubbingMocksConfiguredWithRETURNS_MOCKS`

**Observation.**

```json
{
  "traces": [
    {
      "test_name": "org.mockitousage.bugs.StubbingMocksThatAreConfiguredToReturnMocksTest::shouldAllowStubbingMocksConfiguredWithRETURNS_MOCKS",
      "headline": "org.mockito.exceptions.misusing.MissingMethodInvocationException:",
      "stack_trace": [
        "org.mockito.exceptions.misusing.MissingMethodInvocationException: ",
        "when() requires an argument which has to be a method call on a mock.",
        "For example:",
        "    when(mock.getArticles()).thenReturn(articles);",
        "",
        "Also, this error might show up because you stub final/private/equals() or hashCode() method.",
        "Those methods *cannot* be stubbed/verified.",
        "",
        "\tat org.mockito.exceptions.Reporter.missingMethodInvocation(Reporter.java:77)",
        "\tat org.mockito.internal.MockitoCore.stub(MockitoCore.java:43)",
        "\tat org.mockito.internal.MockitoCore.when(MockitoCore.java:56)",
        "\tat org.mockito.Mockito.when(Mockito.java:994)",
        "\tat org.mockitousage.bugs.StubbingMocksThatAreConfiguredToReturnMocksTest.shouldAllowStubbingMocksConfiguredWithRETURNS_MOCKS(StubbingMocksThatAreConfiguredToReturnMocksTest.java:19)",
        "\tat java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke0(Native Method)",
        "\tat java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke(NativeMethodAccessorImpl.java:62)",
        "\tat java.base/jdk.internal.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:43)",
        "\tat java.base/java.lang.reflect.Method.invoke(Method.java:566)",
        "\tat org.junit.runners.model.FrameworkMethod$1.runReflectiveCall(FrameworkMethod.java:50)",
        "\tat org.junit.internal.runners.model.ReflectiveCallable.run(ReflectiveCallable.java:12)",
        "\tat org.junit.runners.model.FrameworkMethod.invokeExplosively(FrameworkMethod.java:47)",
        "\tat org.junit.internal.runners.statements.InvokeMethod.evaluate(InvokeMethod.java:17)",

... [truncated — full observation was 4951 chars]
```

_1.862s_

### Turn 2

**Hypothesis.** The mock created with RETURNS_MOCKS is returning a mock object for the method call, which causes the 'when()' method to receive a mock instead of the expected method invocation, triggering the MissingMethodInvocationException.

**Verdict on previous experiment.** `supported` (quote verified)
> at org.mockito.internal.MockitoCore.stub(MockitoCore.java:43)

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code of org.mockito.internal.MockitoCore.stub will show that it expects a specific state in MockingProgress that is not being set correctly when the method call returns a mock object.

**Probe.** `source` `org.mockito.internal.MockitoCore#stub`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.MockitoCore",
  "total_lines": 140,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "     39:     public IOngoingStubbing stub() {\n*    40:         IOngoingStubbing stubbing = mockingProgress.pullOngoingStubbing();\n*    41:         if (stubbing == null) {\n*    42:             mockingProgress.reset();\n*    43:             reporter.missingMethodInvocation();\n     44:         }\n     45:         return stubbing;\n     46:     }\n\n     49:     public <T> DeprecatedOngoingStubbing<T> stub(T methodCall) {\n     50:         mockingProgress.stubbingStarted();\n     51:         return (DeprecatedOngoingStubbing) stub();\n     52:     }"
}
```

_1.808s_

### Turn 3

**Hypothesis.** The mock created with RETURNS_MOCKS is returning a mock object for the method call, which causes the 'when()' method to receive a mock instead of the expected method invocation, triggering the MissingMethodInvocationException. The issue is that the mocking progress is not correctly tracking the method call because the mock object itself is being returned by the method call, and the internal state is not being updated to reflect that a stubbing operation is in progress.

**Verdict on previous experiment.** `supported` (quote verified)
> if (stubbing == null) { mockingProgress.reset(); reporter.missingMethodInvocation(); }

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will involve modifying the way the mock handler or the mocking progress tracks the method invocation, likely by ensuring that the method call is correctly registered even when it returns a mock object.

**Concluded**: `Algorithm/Method`

_2.844s_
