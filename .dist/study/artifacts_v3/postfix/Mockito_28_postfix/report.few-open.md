# Defects4J ODC Classification Report: Mockito-28

- Version: `28b`
- Work directory: `C:\d4j-work\study-work\postfix\Mockito_28b`
- Generated: `2026-11-27T15:01:58+00:00`

## Failure Summary
- `org.mockitousage.bugs.InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest::mock_should_be_injected_once_and_in_the_best_matching_type`: junit.framework.AssertionFailedError: expected same:<java.lang.Object@59d3495a> was not:<mockedBean>

## Suspicious Frames
- `org.mockitousage.bugs.InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest.mock_should_be_injected_once_and_in_the_best_matching_type` at `InjectionByTypeShouldFirstLookForExactTypeThenAncestorTest.java:33`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Code`
- Confidence: `0.9`
- Needs Human Review: `False`

The fix involves modifying the logic within the injection loop to remove the successfully injected mock from the set of available candidates. This ensures that a mock is not reused for subsequent fields, which is a correction to the algorithm responsible for managing mock injection candidates. It is not a simple check or assignment, but a change in the procedure of how candidates are processed and consumed.

## ODC Attribute Mapping (Optional)
- Qualifier: `Incorrect`
