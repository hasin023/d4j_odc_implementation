# Defects4J ODC Classification Report: Mockito-21

- Version: `21b`
- Work directory: `C:\d4j-work\study-work\postfix\Mockito_21b`
- Generated: `2026-11-27T13:38:56+00:00`

## Failure Summary
- `org.mockito.internal.creation.instance.ConstructorInstantiatorTest::creates_instances_of_inner_classes`: org.mockito.internal.creation.instance.InstantationException: Unable to create mock instance of 'SomeInnerClass'.
- `org.mockitousage.verification.VerificationAfterDelayTest::shouldFailVerificationWithWrongTimes`: junit.framework.AssertionFailedError:

## Suspicious Frames
- `$java.util.List$$EnhancerByMockitoWithCGLIB$$a3ebb0f4.clear` at `at $java.util.List$$EnhancerByMockitoWithCGLIB$$a3ebb0f4.clear(<generated>)`

## ODC Result
- **Evidence Mode**: ⚠️ Post-fix (with buggy->fixed diff)
- ODC Type: `Algorithm/Method`
- Family: `Control and Data Flow`
- Target: `Design/Code`
- Confidence: `1.0`
- Needs Human Review: `False`

The bug is a failure to correctly identify the constructor for an inner class when the outer instance is a subclass. The original implementation used a single, exact-type lookup. The fix implements a search algorithm that checks for assignability, which is a classic Algorithm/Method defect.

## Scientific Loop

- Turns: `2`
- Termination: `model concluded on its own`
- Loop duration: `69.012s`
- Probe misses: `0`
- Evidence gate: `passed`; conclusions rejected: `0`
- Predicted fix: Replace withOuterClass(Class<T> cls) with a method that iterates over cls.getDeclaredConstructors(), checks parameter types using isInstance, and invokes the matching constructor.

### Turn 1

**Hypothesis.** The ConstructorInstantiator class is failing to instantiate inner classes because it only looks for a constructor matching the exact type of the outer instance, rather than checking if the constructor parameters are assignable from the provided outer instance (e.g., handling inheritance).

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The source code of ConstructorInstantiator will show a hardcoded lookup for a constructor matching the exact class of the outer instance, which fails when the outer instance is a subclass of the expected outer class.

**Probe.** `source` `org.mockito.internal.creation.instance.ConstructorInstantiator`

**Observation.**

```json
{
  "class_name": "org.mockito.internal.creation.instance.ConstructorInstantiator",
  "total_lines": 45,
  "legend": "'*' = line executed by the failing test(s) per recorded coverage",
  "content": "      1: package org.mockito.internal.creation.instance;\n      2: \n      3: import java.lang.reflect.Constructor;\n      4: \n      5: public class ConstructorInstantiator implements Instantiator {\n      6: \n      7:     private final Object outerClassInstance;\n      8: \n*     9:     public ConstructorInstantiator(Object outerClassInstance) {\n*    10:         this.outerClassInstance = outerClassInstance;\n*    11:     }\n     12: \n     13:     public <T> T newInstance(Class<T> cls) {\n*    14:         if (outerClassInstance == null) {\n     15:             return noArgConstructor(cls);\n     16:         }\n*    17:         return withOuterClass(cls);\n     18:     }\n     19: \n     20:     private <T> T withOuterClass(Class<T> cls) {\n     21:         try {\n     22:             //this is kind of overengineered because we don't need to support more params\n     23:             //however, I know we will be needing it :)\n*    24:             Constructor<T> c = cls.getDeclaredConstructor(outerClassInstance.getClass());\n*    25:             return c.newInstance(outerClassInstance);\n*    26:         } catch (Exception e) {\n*    27:             throw paramsException(cls, e);\n     28:         }\n     29:     }\n     30: \n     31:     private static <T> InstantationException paramsException(Class<T> cls, Exception e) {\n*    32:         return new InstantationException(\"Unable to create mock instance of '\"\n*    33:                 + cls.getSimpleName() + \"'.\\nPlease ensure that the outer instance has correct type and that the target class has parameter-less constructor.\", e);\n     34:     }\n     35: \n     36: \n     37:     private static <T> T noArgConstructor(Class<T> cls) {\n     38:         try {\n     39:             return cls.newInstance();\n     4
... [truncated — full observation was 2296 chars]
```

_56.934s_

### Turn 2

**Hypothesis.** The ConstructorInstantiator uses getDeclaredConstructor(outerClassInstance.getClass()) which requires an exact match of the outer class type, failing when the provided outer instance is a subclass of the expected constructor parameter type. The fix is to iterate through all constructors and check if the parameters are assignable.

**Verdict on previous experiment.** `supported` (quote verified)
> Constructor<T> c = cls.getDeclaredConstructor(outerClassInstance.getClass());

**Testing.** `Algorithm/Method` vs `Checking`
**Prediction.** The fix will replace the single getDeclaredConstructor call with a loop over all constructors, checking parameter compatibility using isInstance, which is an algorithmic change to the constructor selection process.

**Concluded**: `Algorithm/Method`

_12.079s_
