# Defects4J ODC Classification Report: Mockito-16

- Version: `16b`
- Work directory: `C:\d4j-work\study-work\postfix\Mockito_16b`
- Generated: `2026-11-27T13:24:55+00:00`

## Failure Summary
- `org.mockitousage.bugs.StubbingMocksThatAreConfiguredToReturnMocksTest::shouldAllowStubbingMocksConfiguredWithRETURNS_MOCKS`: org.mockito.exceptions.misusing.MissingMethodInvocationException:

## Suspicious Frames
- `org.mockitousage.bugs.StubbingMocksThatAreConfiguredToReturnMocksTest.shouldAllowStubbingMocksConfiguredWithRETURNS_MOCKS` at `StubbingMocksThatAreConfiguredToReturnMocksTest.java:19`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a classic case of missing validation/reset logic. The `mock` method is supposed to reset the ongoing stubbing state to ensure a clean slate for new mocks. By failing to pass the reset flag, the system enters an invalid state when `RETURNS_MOCKS` is used, as it triggers internal calls that aren't properly cleared. This is a 'Checking' defect because it involves missing validation/reset logic in a conditional flow.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `482.227s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Update the two-argument `mock` method in `MockitoCore` to call `mock(classToMock, mockSettings, true)` instead of `mock(classToMock, mockSettings)`.

### Turn 1

**Hypothesis.** The MissingMethodInvocationException occurs because the MockingProgress state is not being correctly reset when creating a new mock using RETURNS_MOCKS, causing the framework to incorrectly believe a stubbing operation is already in progress.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The MockingProgress state will show an ongoing stubbing operation that was not cleared before the new mock creation, and the fix will involve adding a conditional check or explicit reset call to clear this state.

**Probe.** `source` `org.mockito.internal.MockitoCore`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.MockitoCore",
  "total_lines": 140,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "      1: /*\n      2:  * Copyright (c) 2007 Mockito contributors\n      3:  * This program is made available under the terms of the MIT License.\n      4:  */\n      5: package org.mockito.internal;\n      6: \n      7: import org.mockito.InOrder;\n      8: import org.mockito.MockSettings;\n      9: import org.mockito.exceptions.Reporter;\n     10: import org.mockito.exceptions.misusing.NotAMockException;\n     11: import org.mockito.internal.creation.MockSettingsImpl;\n     12: import org.mockito.internal.invocation.Invocation;\n     13: import org.mockito.internal.progress.IOngoingStubbing;\n     14: import org.mockito.internal.progress.MockingProgress;\n     15: import org.mockito.internal.progress.ThreadSafeMockingProgress;\n     16: import org.mockito.internal.stubbing.OngoingStubbingImpl;\n     17: import org.mockito.internal.stubbing.StubberImpl;\n     18: import org.mockito.internal.util.MockUtil;\n     19: import org.mockito.internal.verification.api.VerificationMode;\n     20: import org.mockito.stubbing.*;\n     21: \n     22: import java.util.Arrays;\n     23: import java.util.List;\n     24: \n     25: @SuppressWarnings(\"unchecked\")\n*    26: public class MockitoCore {\n     27: \n*    28:     private final Reporter reporter = new Reporter();\n*    29:     private final MockUtil mockUtil = new MockUtil();\n*    30:     private final MockingProgress mockingProgress = new ThreadSafeMockingProgress();\n     31:     \n*    32:     public <T> T mock(Class<T> classToMock, MockSettings mockSettings, boolean shouldResetOngoingStubbing) { return mock(classToMock, mockSettings); }\n     33:     public <T> T mock(Class<T> classToMock, MockSettings mockSettings) {\n*    34:         mockingProgress.validateState();\n*    35:             mockingProgress.resetOngoingStubbing();\n*    36:         ret
... [truncated — full observation was 6462 chars]
```

_478.725s_

### Turn 2

**Hypothesis.** The `mock` method with two arguments (which is used by the public API) calls the three-argument version but ignores the `shouldResetOngoingStubbing` parameter, effectively defaulting it to a state that fails to reset the ongoing stubbing when it should. This causes `mockingProgress` to retain stale state, leading to the `MissingMethodInvocationException` when `when()` is called.

**Verdict on previous experiment.** `supported` (quote verified)
> public <T> T mock(Class<T> classToMock, MockSettings mockSettings, boolean shouldResetOngoingStubbing) { return mock(classToMock, mockSettings); }

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The fix will involve updating the two-argument `mock` method to pass `true` (or the correct boolean) to the three-argument `mock` method, ensuring `mockingProgress.resetOngoingStubbing()` is called.

**Concluded**: `Checking`

_3.502s_
