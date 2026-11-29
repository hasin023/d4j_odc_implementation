# Defects4J ODC Classification Report: Mockito-7

- Version: `7b`
- Work directory: `C:\d4j-work\study-work\postfix\Mockito_7b`
- Generated: `2026-11-27T14:31:16+00:00`

## Failure Summary
- `org.mockitousage.bugs.deepstubs.DeepStubFailingWhenGenricNestedAsRawTypeTest::discoverDeepMockingOfGenerics`: org.mockito.exceptions.base.MockitoException: Raw extraction not supported for : 'null'
- `org.mockitousage.verification.VerificationAfterDelayTest::shouldFailVerificationWithWrongTimes`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `$java.util.List$$EnhancerByMockitoWithCGLIB$$a79af0a8.clear` at `at $java.util.List$$EnhancerByMockitoWithCGLIB$$a79af0a8.clear(<generated>)`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The fix involves adding a call to 'registerTypeParametersOn' within the 'GenericMetadataSupport' class. This is a procedural change to how the metadata for generic types is processed and registered during the deep stubbing process. It corrects the logic for handling nested generic type variables, which is a classic algorithm/method implementation issue where the procedure for extracting/registering type information was missing a step.

## ODC Attribute Mapping (Optional)
- Qualifier: `Missing`
