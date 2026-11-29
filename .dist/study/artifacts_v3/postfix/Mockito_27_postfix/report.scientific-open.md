# Defects4J ODC Classification Report: Mockito-27

- Version: `27b`
- Work directory: `C:\d4j-work\study-work\postfix\Mockito_27b`
- Generated: `2026-11-27T13:50:31+00:00`

## Failure Summary
- `org.mockitousage.bugs.ListenersLostOnResetMockTest::listener`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `org.mockitousage.bugs.ListenersLostOnResetMockTest.listener` at `ListenersLostOnResetMockTest.java:23`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is an incorrect implementation of the reset procedure. The code was explicitly discarding the existing configuration by creating a new filter with default settings. This is a classic algorithm/method error where the procedure for resetting a mock was flawed.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `598.823s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Change the creation of newFilter to use the settings from the old handler instead of creating a new default settings object.

### Turn 1

**Hypothesis.** The resetMock method in MockUtil incorrectly recreates the MockHandler, losing the original configuration (such as invocation listeners) because it does not properly preserve the settings from the old handler.

**Testing.** `Algorithm/Method` vs `Assignment/Initialization`
**Prediction.** The source code of MockUtil.resetMock will show that it creates a new MockHandler without copying the invocation listeners from the old handler, and the fix will involve retrieving the settings from the old handler to initialize the new filter.

**Probe.** `source` `org.mockito.internal.util.MockUtil#resetMock`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.util.MockUtil",
  "total_lines": 110,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "     62:     public <T> void resetMock(T mock) {\n*    63:         MockHandlerInterface<T> oldMockHandler = getMockHandler(mock);\n*    64:         MockHandler<T> newMockHandler = new MockHandler<T>(oldMockHandler);\n*    65:         MethodInterceptorFilter newFilter = new MethodInterceptorFilter(newMockHandler, (MockSettingsImpl) org.mockito.Mockito.withSettings().defaultAnswer(org.mockito.Mockito.RETURNS_DEFAULTS));\n*    66:         ((Factory) mock).setCallback(0, newFilter);\n*    67:     }"
}
```

_465.225s_

### Turn 2

**Hypothesis.** The resetMock method incorrectly resets the mock by creating a new filter with default settings, which discards the original mock settings (including invocation listeners) that were present in the old handler.

**Verdict on previous experiment.** `supported` (quote verified)
> MockHandler<T> newMockHandler = new MockHandler<T>(oldMockHandler);
        MethodInterceptorFilter newFilter = new MethodInterceptorFilter(newMockHandler, (MockSettingsImpl) org.mockito.Mockito.withSettings().defaultAnswer(org.mockito.Mockito.RETURNS_DEFAULTS));

**Testing.** `Algorithm/Method` vs `Assignment/Initialization`
**Prediction.** The fix will involve using the settings from the old handler to create the new filter, rather than creating a new filter with default settings.

**Concluded**: `Algorithm/Method`

_133.598s_
