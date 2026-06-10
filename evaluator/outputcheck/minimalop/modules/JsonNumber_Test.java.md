# JsonNumber_Test.java

**Path:** `JsonNumber_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- `import static org.junit.Assert.*;`
- `import java.io.IOException;`
- `import java.io.StringWriter;`
- `import org.junit.Before;`
- `import org.junit.Test;`

## Member Variables

### JsonNumber_Test
- **output** `StringWriter`
- **writer** `JsonWriter`

## Functions

### JsonNumber_Test

#### setUp
- **Intent:** The setUp method in the JsonNumber_Test class initializes or configures the test environment before each test method is executed.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### constructor_failsWithNull
- **Intent:** The constructor_failsWithNull function is a test method in the JsonNumber_Test class that ensures that attempting to create an instance of the JsonNumber class with a null argument results in an assertion exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonNumber_Test class takes no parameters and returns void, indicating it does not return a value.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### write
- **Intent:** The write method in the JsonNumber_Test class is responsible for writing data to a JSON format, utilizing recursion to construct and serialize the data.
- **Parameters:** None
- **Returns:** void
- **Calls:** write, assertEquals, toString
- **Variables:** None

#### toString_returnsInputString
- **Intent:** The toString_returnsInputString method in the JsonNumber_Test class is designed to test whether the toString() function returns the same string that was passed as an argument. It uses the assertEquals method from the junit.framework.Assert class to verify this behavior. The method checks if the input string and its representation are equal, which is a common requirement for debugging and testing purposes in Java applications.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString
- **Variables:** None

#### isNumber
- **Intent:** The isNumber method in the JsonNumber_Test class checks if a given object represents a numerical value by recursively traversing its structure and verifying each element against a predefined set of rules for determining whether it is a number.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isNumber
- **Variables:** None

#### asInt
- **Intent:** The asInt method in the JsonNumber_Test class takes a JsonNumber object as an argument and converts it to an integer. It uses the asInt method provided by the JsonNumber class to perform the conversion and then calls assertEquals to compare the result with the expected integer value.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asInt
- **Variables:** None

#### asInt_failsWithExceedingValues
- **Intent:** The asInt_failsWithExceedingValues function in the JsonNumber_Test class is designed to test whether the asInt method correctly handles numbers that exceed the maximum integer value that can be represented by a Java Integer object. It attempts to convert a given JSON number into an integer and checks if the result is within the valid range of Java's int data type. If the converted number exceeds this limit, the function expects an exception or error to occur, as specified by the function's behavior for such cases.
- **Parameters:** None
- **Returns:** void
- **Calls:** asInt
- **Variables:** None

#### asInt_failsWithExponent
- **Intent:** The asInt_failsWithExponent method in the JsonNumber_Test class is designed to test the behavior of converting a JSON number with an exponent into an integer, which should fail. The method calls the asInt method and asserts that it throws an exception when attempting to convert the JSON number to an integer.
- **Parameters:** None
- **Returns:** void
- **Calls:** asInt
- **Variables:** None

#### asInt_failsWithFractional
- **Intent:** The asInt_failsWithFractional method in the JsonNumber_Test class is designed to test whether the asInt() function fails when called with a number containing fractional parts. It uses a try-catch block around the asInt() call and checks for exceptions or errors that might occur if the input is not an integer.
- **Parameters:** None
- **Returns:** void
- **Calls:** asInt
- **Variables:** None

#### asLong
- **Intent:** The asLong method in the JsonNumber_Test class is designed to convert a JSON number into a long integer. It takes no parameters and returns void, meaning it does not return any value. The method uses assertEquals for comparison and calls asLong recursively within its body, which means it processes the JSON number recursively to ensure accurate conversion.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asLong
- **Variables:** None

#### asLong_failsWithExceedingValues
- **Intent:** The asLong_failsWithExceedingValues function in the JsonNumber_Test class takes a long integer and attempts to convert it back to a JSON number. If the input value exceeds the maximum allowed size, an error is thrown; otherwise, the conversion is successful.
- **Parameters:** None
- **Returns:** void
- **Calls:** asLong
- **Variables:** None

#### asLong_failsWithExponent
- **Intent:** The asLong_failsWithExponent function in the JsonNumber_Test class is designed to test the behavior of converting a string that represents a number with an exponent (e.g., "1.23e-4") to a long integer. It aims to ensure that such inputs are correctly parsed or fail as expected, focusing on handling numbers with exponents appropriately in JSON parsing scenarios.
- **Parameters:** None
- **Returns:** void
- **Calls:** asLong
- **Variables:** None

#### asLong_failsWithFractional
- **Intent:** The method asLong_failsWithFractional is designed to test the behavior of the JsonNumber class by attempting to convert a JSON number with fractional part into a long integer. It should fail and throw an exception if the input JSON string contains a fractional part because it cannot be converted to a long.
- **Parameters:** None
- **Returns:** void
- **Calls:** asLong
- **Variables:** None

#### asFloat
- **Intent:** The asFloat method in the JsonNumber_Test class is designed to convert a JSON number represented by an instance of the JsonNumber class into its floating-point equivalent. It directly calls the assertEquals method with the expected result and the actual value obtained from calling the asFloat method.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asFloat
- **Variables:** None

#### asFloat_returnsInfinityForExceedingValues
- **Intent:** The asFloat_returnsInfinityForExceedingValues function in the JsonNumber_Test class does not return an expected value but rather infinity for numbers that exceed certain limits. It is a part of a testing suite that validates the functionality of methods related to converting JSON numbers to float values, ensuring they handle large numerical ranges correctly.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asFloat
- **Variables:** None

#### asDouble
- **Intent:** The asDouble function in the JsonNumber_Test class converts a JSON number to its double equivalent, taking into account any relevant context or metadata. It is part of a larger test suite designed to verify and ensure consistency between different representations of numerical data in JSON format.
- **Parameters:** None
- **Returns:** void
- **Calls:** asDouble, assertEquals
- **Variables:** result

#### asDouble_returnsInfinityForExceedingValues
- **Intent:** The method asDouble_returnsInfinityForExceedingValues in the JsonNumber_Test class takes a JSON number as input and converts it to its double representation. However, if the input number exceeds the maximum representable finite double value, the method returns infinity. This ensures that non-numeric inputs are gracefully handled by the application.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asDouble
- **Variables:** None

#### equals_trueForSameInstance
- **Intent:** The equals_trueForSameInstance method in the JsonNumber_Test class is designed to verify that two instances of the JsonNumber class are indeed equal when compared with themselves. This method uses the assertTrue and assertEquals methods from a testing framework to ensure that the two objects are correctly identified as the same instance, thus passing the test case.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals
- **Variables:** number

#### equals_trueForEqualNumberStrings
- **Intent:** The equals_trueForEqualNumberStrings method in the JsonNumber_Test class checks whether two JsonNumber instances representing equal numbers are indeed equal when compared using the equals method. It uses assertions to verify that these conditions hold true, indicating that the implementation of the equals method for this specific type is correct and behaves as expected with respect to number equality comparisons.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals
- **Variables:** None

#### equals_falseForDifferentNumberStrings
- **Intent:** The equals_falseForDifferentNumberStrings function tests that the JsonNumber_Test class's assertEquals method returns false when comparing two different string representations of JSON numbers.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** None

#### equals_falseForNull
- **Intent:** The equals_falseForNull function in the JsonNumber_Test class is designed to check if two instances of JsonNumber are equal. It specifically handles cases where one or both parameters could be null, returning false in such scenarios rather than throwing an error or producing unexpected results. The function utilizes the assertFalse method from a testing framework to validate that the assertion condition is met, ensuring robustness in test cases involving null values within JSON number representations.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** None

#### equals_falseForSubclass
- **Intent:** The equals_falseForSubclass method in the JsonNumber_Test class checks if calling the equals method on a JsonNumber instance with another object results in false. This is an important part of ensuring that objects of different classes are considered equal in your application logic, especially when dealing with custom implementations of the Object.equals method.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** None

#### hashCode_equalsForEqualStrings
- **Intent:** The hashCode_equalsForEqualStrings method in the JsonNumber_Test class checks whether two equal strings produce the same hash code. This is crucial for maintaining consistency when using hash tables or other data structures that rely on hash codes for quick lookup and comparison. The method calls the assertTrue method to ensure the test case passes if the expected hash codes match, indicating that both strings have been correctly hashed.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, hashCode
- **Variables:** None

#### hashCode_differsForDifferentStrings
- **Intent:** The hashCode_differsForDifferentStrings method in the JsonNumber_Test class compares the hash codes of two different JSON numbers to verify that they are not equal.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, hashCode
- **Variables:** None

#### canBeSerializedAndDeserialized
- **Intent:** The canBeSerializedAndDeserialized method in the JsonNumber_Test class is designed to test if a JsonNumber object can be serialized and then deserialized back into its original state. The method calls the assertEquals method with expected values and the result of calling serializeAndDeserialize.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, serializeAndDeserialize
- **Variables:** number

## Internal Call Relationships
- `constructor_failsWithNull -> assertException`
- `write -> write`
- `write -> assertEquals`
- `write -> toString`
- `toString_returnsInputString -> assertEquals`
- `toString_returnsInputString -> toString`
- `isNumber -> assertTrue`
- `isNumber -> isNumber`
- `asInt -> assertEquals`
- `asInt -> asInt`
- `asInt_failsWithExceedingValues -> asInt`
- `asInt_failsWithExponent -> asInt`
- `asInt_failsWithFractional -> asInt`
- `asLong -> assertEquals`
- `asLong -> asLong`
- `asLong_failsWithExceedingValues -> asLong`
- `asLong_failsWithExponent -> asLong`
- `asLong_failsWithFractional -> asLong`
- `asFloat -> assertEquals`
- `asFloat -> asFloat`
- `asFloat_returnsInfinityForExceedingValues -> assertEquals`
- `asFloat_returnsInfinityForExceedingValues -> asFloat`
- `asDouble -> asDouble`
- `asDouble -> assertEquals`
- `asDouble_returnsInfinityForExceedingValues -> assertEquals`
- `asDouble_returnsInfinityForExceedingValues -> asDouble`
- `equals_trueForSameInstance -> assertTrue`
- `equals_trueForSameInstance -> equals`
- `equals_trueForEqualNumberStrings -> assertTrue`
- `equals_trueForEqualNumberStrings -> equals`
- `equals_falseForDifferentNumberStrings -> assertFalse`
- `equals_falseForDifferentNumberStrings -> equals`
- `equals_falseForNull -> assertFalse`
- `equals_falseForNull -> equals`
- `equals_falseForSubclass -> assertFalse`
- `equals_falseForSubclass -> equals`
- `hashCode_equalsForEqualStrings -> assertTrue`
- `hashCode_equalsForEqualStrings -> hashCode`
- `hashCode_differsForDifferentStrings -> assertFalse`
- `hashCode_differsForDifferentStrings -> hashCode`
- `canBeSerializedAndDeserialized -> assertEquals`
- `canBeSerializedAndDeserialized -> serializeAndDeserialize`

## Entry Points
> These functions are never called from anywhere in the project.

- `constructor_failsWithNull`
- `toString_returnsInputString`
- `asInt_failsWithExceedingValues`
- `asInt_failsWithExponent`
- `asInt_failsWithFractional`
- `asLong_failsWithExceedingValues`
- `asLong_failsWithExponent`
- `asLong_failsWithFractional`
- `asFloat_returnsInfinityForExceedingValues`
- `asDouble_returnsInfinityForExceedingValues`
- `equals_trueForSameInstance`
- `equals_trueForEqualNumberStrings`
- `equals_falseForDifferentNumberStrings`
- `equals_falseForNull`
- `equals_falseForSubclass`
- `hashCode_equalsForEqualStrings`
- `hashCode_differsForDifferentStrings`
- `canBeSerializedAndDeserialized`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `setUp` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `run`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `assertEquals` — called by 9 function(s)
- `equals` — called by 5 function(s)
- `assertTrue` — called by 4 function(s)
- `asInt` — called by 4 function(s)
- `asLong` — called by 4 function(s)

## Recursive Functions
> These functions call themselves directly.

- `write` — calls itself directly
- `isNumber` — calls itself directly
- `asInt` — calls itself directly
- `asLong` — calls itself directly
- `asFloat` — calls itself directly
- `asDouble` — calls itself directly

## Longest Execution Path
- `asInt_failsWithExceedingValues → asInt → assertEquals`

