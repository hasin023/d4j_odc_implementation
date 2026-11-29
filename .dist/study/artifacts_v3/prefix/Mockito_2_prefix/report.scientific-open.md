# Defects4J ODC Classification Report: Mockito-2

- Version: `2b`
- Work directory: `C:\d4j-work\study-work\prefix\Mockito_2b`
- Generated: `2026-11-27T12:19:45+00:00`

## Failure Summary
- `org.mockito.internal.util.TimerTest::should_throw_friendly_reminder_exception_when_duration_is_negative`: junit.framework.AssertionFailedError: It is forbidden to create timer with negative value of timer's duration.
- `org.mockito.verification.NegativeDurationTest::should_throw_exception_when_duration_is_negative_for_timeout_method`: junit.framework.AssertionFailedError: It is forbidden to invoke Mockito.timeout() with negative value.
- `org.mockito.verification.NegativeDurationTest::should_throw_exception_when_duration_is_negative_for_after_method`: junit.framework.AssertionFailedError: It is forbidden to invoke Mockito.after() with negative value.
- `org.mockitousage.verification.VerificationAfterDelayTest::shouldFailVerificationWithWrongTimes`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `$java.util.List$$EnhancerByMockitoWithCGLIB$$d04457c4.clear` at `at $java.util.List$$EnhancerByMockitoWithCGLIB$$d04457c4.clear(<generated>)`

## ODC Result
- **Evidence Mode**: ✅ Pre-fix only
- ODC Type: `Checking`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug report indicates that negative durations are accepted and lead to incorrect behavior. The source code for the entry points (Mockito.after and Mockito.timeout) shows no validation logic, confirming the 'Checking' ODC type.

## Scientific Loop

- Turns: `3`
- Termination: `model concluded on its own`
- Loop duration: `9.709s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Add a check in Mockito.after(long millis) and Mockito.timeout(long millis) to throw an exception if millis < 0.

### Turn 1

**Hypothesis.** The Mockito.after() and Mockito.timeout() methods fail to validate that the provided duration is non-negative, allowing negative values to be passed into the internal Timer or verification logic, which then leads to incorrect verification behavior.

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The source code for Mockito.after() and Mockito.timeout() will lack a check for negative duration values before creating the internal timer or verification object.

**Probe.** `source` `org.mockito.Mockito`

**Observation.**

```json
{
  "class_name": "org.mockito.Mockito",
  "total_lines": 2296,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "outline": [
    {
      "line": 1161,
      "end_line": 1163,
      "signature": "public static <T> T mock(Class<T> classToMock) {",
      "executed_lines": 0
    },
    {
      "line": 1180,
      "end_line": 1184,
      "signature": "public static <T> T mock(Class<T> classToMock, String name) {",
      "executed_lines": 0
    },
    {
      "line": 1198,
      "end_line": 1200,
      "signature": "public static MockingDetails mockingDetails(Object toInspect) {",
      "executed_lines": 0
    },
    {
      "line": 1233,
      "end_line": 1235,
      "signature": "public static <T> T mock(Class<T> classToMock, ReturnValues returnValues) {",
      "executed_lines": 0
    },
    {
      "line": 1256,
      "end_line": 1258,
      "signature": "public static <T> T mock(Class<T> classToMock, Answer defaultAnswer) {",
      "executed_lines": 0
    },
    {
      "line": 1283,
      "end_line": 1285,
      "signature": "public static <T> T mock(Class<T> classToMock, MockSettings mockSettings) {",
      "executed_lines": 1
    },
    {
      "line": 1366,
      "end_line": 1370,
      "signature": "public static <T> T spy(T object) {",
      "executed_lines": 0
    },
    {
      "line": 1400,
      "end_line": 1404,
      "signature": "public static <T> T spy(Class<T> classToSpy) {",
      "executed_lines": 0
    },
    {
      "line": 1455,
      "end_line": 1457,
      "signature": "public static <T> DeprecatedOngoingStubbing<T> stub(T methodCall) {",
      "executed_lines": 0
    },
    {
      "line": 1521,
      "end_line": 1523,
      "signature": "public static <T> OngoingStubbing<T> when(T methodCall) {",
      "executed_lines": 0
    },
    {
      "line": 1552,
      "end_line": 1554,
      "signature": "public static <T> T verify(T mock) {",
      "executed_lines": 0
    },
    {
      "line": 1578,
      "end_line"
... [truncated — full observation was 6027 chars]
```

_2.953s_

### Turn 2

**Hypothesis.** The Mockito.after() and Mockito.timeout() methods fail to validate that the provided duration is non-negative, allowing negative values to be passed into the internal Timer or verification logic, which then leads to incorrect verification behavior.

**Verdict on previous experiment.** `supported` (quote verified)
> public static VerificationWithTimeout timeout(long millis) {

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The implementation of Mockito.after(long millis) and Mockito.timeout(long millis) will lack a check for negative duration values before creating the internal timer or verification object.

**Probe.** `source` `org.mockito.Mockito:2160-2205`

**Observation.**

```json
{
  "class_name": "org.mockito.Mockito",
  "total_lines": 2296,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "   2160:      * @return verification mode\n   2161:      */\n   2162:     public static VerificationWithTimeout timeout(long millis) {\n*  2163:         return new Timeout(millis, VerificationModeFactory.times(1));\n   2164:     }\n   2165: \n   2166:     /**\n   2167:      * Allows verifying over a given period. It causes a verify to wait for a specified period of time for a desired\n   2168:      * interaction rather than failing immediately if has not already happened. May be useful for testing in concurrent\n   2169:      * conditions.\n   2170:      * <p>\n   2171:      * This differs from {@link Mockito#timeout timeout()} in that after() will wait the full period, whereas timeout()\n   2172:      * will stop early as soon as verification passes, producing different behaviour when used with times(2), for example,\n   2173:      * which can pass and then later fail. In that case, timeout would pass as soon as times(2) passes, whereas after would\n   2174:      * run the full time, which point it will fail, as times(2) has failed.\n   2175:      * <p>\n   2176:      * It feels this feature should be used rarely - figure out a better way of testing your multi-threaded system\n   2177:      * <p>\n   2178:      * Not yet implemented to work with InOrder verification.\n   2179:      * <pre class=\"code\"><code class=\"java\">\n   2180:      *   //passes after 100ms, if someMethod() has only been called once at that time.\n   2181:      *   verify(mock, after(100)).someMethod();\n   2182:      *   //above is an alias to:\n   2183:      *   verify(mock, after(100).times(1)).someMethod();\n   2184:      *\n   2185:      *   //passes if someMethod() is called <b>*exactly*</b> 2 times after the given timespan\n   2186:      *   verify(mock, after(100).times(2)).someMethod();\n   2187:      *\n   2188:      *   //pas
... [truncated — full observation was 2861 chars]
```

_1.901s_

### Turn 3

**Hypothesis.** The Mockito.after() and Mockito.timeout() methods fail to validate that the provided duration is non-negative, allowing negative values to be passed into the internal Timeout/After constructors, which then leads to incorrect verification behavior.

**Verdict on previous experiment.** `supported` (quote verified)
> public static VerificationWithTimeout timeout(long millis) { return new Timeout(millis, VerificationModeFactory.times(1)); }

**Testing.** `Checking` vs `Algorithm/Method`
**Prediction.** The constructors for Timeout and After will not contain validation logic for the duration parameter, and adding a check in Mockito.after() and Mockito.timeout() will fix the issue.

**Concluded**: `Checking`

_4.855s_
