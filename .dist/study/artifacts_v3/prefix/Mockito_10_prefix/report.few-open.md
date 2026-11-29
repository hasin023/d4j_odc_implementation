# Defects4J ODC Classification Report: Mockito-10

- Version: `10b`
- Work directory: `C:\d4j-work\study-work\prefix\Mockito_10b`
- Generated: `2026-11-27T14:31:29+00:00`

## Failure Summary
- `org.mockitousage.bugs.DeepStubsWronglyReportsSerializationProblemsTest::should_not_raise_a_mockito_exception_about_serialization_when_accessing_deep_stub`: org.mockito.exceptions.base.MockitoException:
- `org.mockitousage.verification.VerificationAfterDelayTest::shouldFailVerificationWithWrongTimes`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `$java.util.List$$EnhancerByMockitoWithCGLIB$$dafb28e8.clear` at `at $java.util.List$$EnhancerByMockitoWithCGLIB$$dafb28e8.clear(<generated>)`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.8`
- Needs Human Review: `False`

The bug is caused by an overly aggressive validation check. When RETURNS_DEEP_STUBS is used, Mockito automatically attempts to enforce serialization requirements on the nested mock objects. The fix involves adding or correcting a conditional check to ensure that serialization requirements are only enforced when explicitly requested by the user, rather than being applied by default to all deep-stubbed objects.

## ODC Attribute Mapping (Optional)
- Qualifier: `Incorrect`
