# Defects4J ODC Classification Report: Mockito-37

- Version: `37b`
- Work directory: `C:\d4j-work\study-work\postfix\Mockito_37b`
- Generated: `2026-11-27T15:07:12+00:00`

## Failure Summary
- `org.mockito.internal.stubbing.answers.AnswersValidatorTest::shouldFailWhenCallingRealMethodOnIterface`: junit.framework.AssertionFailedError
- `org.mockitousage.spies.SpyingOnInterfacesTest::shouldFailFastWhenCallingRealMethodOnInterface`: junit.framework.AssertionFailedError

## Suspicious Frames
- `org.mockitousage.spies.SpyingOnInterfacesTest.shouldFailFastWhenCallingRealMethodOnInterface` at `SpyingOnInterfacesTest.java:28`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The fix introduces a new validation check (`validateMockingConcreteClass`) that explicitly checks if the method being called belongs to an interface (`invocation.getMethod().getDeclaringClass().isInterface()`). If it is an interface, it reports an error. This is a classic case of a missing validation check for a specific condition (calling real methods on interfaces) that should have been disallowed.

## ODC Attribute Mapping (Optional)
- Qualifier: `Missing`
