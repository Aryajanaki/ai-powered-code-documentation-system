# JsonValue_Test.java

**Path:** `JsonValue_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static org.junit.Assert.*;`
- `import static org.mockito.Mockito.*;`
- `import java.io.IOException;`
- `import java.io.Reader;`
- `import java.io.StringReader;`
- `import java.io.StringWriter;`
- `import java.io.Writer;`
- `import org.junit.Test;`
- `import com.eclipsesource.json.TestUtil.RunnableEx;`

## Functions

### JsonValue_Test

#### testConstantsAreLiterals
- **Intent:** The testConstantsAreLiterals method in the JsonValue_Test class checks if certain constants are literals and asserts their equality.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals
- **Variables:** None

#### valueOf_int
- **Intent:** The valueOf_int method in the JsonValue_Test class is responsible for converting an integer to a JSON representation and performing assertions on it.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, value, valueOf
- **Variables:** None

#### valueOf_long
- **Intent:** The valueOf_long function in the JsonValue_Test class is used to convert a string representation of a long integer into its corresponding long data type and then asserts that the result is equal to the expected value. It calls the assertEquals method, which compares the actual result with the expected value using a specific assertion method (value).
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, value, valueOf
- **Variables:** None

#### valueOf_float
- **Intent:** The valueOf_float method in the JsonValue_Test class compares the string "5.0" to its float equivalent using Float.parseFloat. It asserts that the string's parsed float value is equal to 5.0, demonstrating how to convert a string to a float in Java and verify its correctness.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, value, valueOf
- **Variables:** None

#### valueOf_double
- **Intent:** The valueOf_double function in the JsonValue_Test class is a method that takes a double value and returns it. It uses several other methods such as assertEquals, value, and valueOf to perform its task.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, value, valueOf
- **Variables:** None

#### valueOf_boolean
- **Intent:** The valueOf_boolean method in the JsonValue_Test class is used to convert a boolean value into its corresponding JSON representation. It takes no parameters and returns void. The method calls several other methods such as assertSame, value, and valueOf to perform the conversion. The file size of this method is medium and it is partially documented, which means it may not have been thoroughly commented or described fully.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, value, valueOf
- **Variables:** None

#### valueOf_string
- **Intent:** The valueOf_string function in the JsonValue_Test class takes a string as an argument and converts it to a JSON value. It then compares the resulting JSON value with expected values using assertions. The function is part of the unit testing framework, typically used for verifying that JSON parsing functions are working correctly.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, value, valueOf
- **Variables:** None

#### readFrom_string
- **Intent:** The readFrom_string method in the JsonValue_Test class takes a string as input and populates an object of type JsonValue with its data. It uses helper methods to extract values from the JSON string and assigns them to fields or properties of the JsonValue object. The method also includes assertions to verify that the parsed data matches expected values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, readFrom, value, assertSame
- **Variables:** None

#### readFrom_reader
- **Intent:** The readFrom_reader function in the JsonValue_Test class is responsible for reading data from a reader and asserting that the resulting JSON value matches expected values. It uses various methods such as assertEquals, readFrom, and value to perform these checks. The code style of this function is partially documented, indicating that some details about its implementation are not fully explained.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, readFrom, value, assertSame
- **Variables:** None

#### readFrom_reader_doesNotCloseReader
- **Intent:** The readFrom_reader_doesNotCloseReader function in the JsonValue_Test class does not close the provided JSON reader after reading from it.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, readFrom, close, verify, never
- **Variables:** reader

#### writeTo
- **Intent:** The writeTo method in the JsonValue_Test class is designed to write a JSON value to an output stream. It accepts a parameter of type JsonWriter, which is responsible for writing data to the stream, and it also requires a reference to an instance of JsonValue. The method is recursive, meaning that if the value is an object or array, it will recursively call itself to write each child element.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, assertEquals, toString
- **Variables:** value, writer

#### writeTo_failsWithNullWriter
- **Intent:** The writeTo_failsWithNullWriter method in the JsonValue_Test class does not pass a valid writer object to the writeTo method, which results in an assertion failure.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** value

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### writeTo_failsWithNullConfig
- **Intent:** The writeTo_failsWithNullConfig function in the JsonValue_Test class fails to write a value when given null as a configuration. It tests the functionality of writing a JSON value with no specified configuration, which should result in an exception being thrown if the configuration is not provided.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** value

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### toString_failsWithNullConfig
- **Intent:** The toString_failsWithNullConfig function in the JsonValue_Test class takes a value parameter and expects to call the assertException method with an appropriate assertion. However, if no value is provided, it fails with a null configuration. This test ensures that the JSONValue constructor can handle situations where no configuration is specified, thereby covering potential bugs or misconfigurations.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** value

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### writeTo_doesNotCloseWriter
- **Intent:** The 'writeTo_doesNotCloseWriter' method in the JsonValue_Test class writes a JSON value to a writer without closing it. This method is tested to ensure that the writer remains open even after writing, as the test verifies the never-closed behavior through assertions.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, writeTo, close, verify, never
- **Variables:** value, writer

#### asObject_failsOnIncompatibleType
- **Intent:** The asObject_failsOnIncompatibleType function in the JsonValue_Test class is designed to verify that attempting to convert a JSON value to an incompatible type results in an assertion failure. It checks if the conversion fails when the JSON value does not match the expected type, ensuring proper error handling and consistency in the JSON processing logic.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### asArray_failsOnIncompatibleType
- **Intent:** The asArray_failsOnIncompatibleType function in the JsonValue_Test class checks if an attempt to convert a JSON value into an array fails due to incompatible data types, demonstrating how the function handles various cases where the provided JSON structure is not consistent with what the function expects.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### asString_failsOnIncompatibleType
- **Intent:** The asString_failsOnIncompatibleType method in the JsonValue_Test class is designed to ensure that attempting to convert a JSON value to a string fails when the JSON value's type does not match the expected type.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### asInt_failsOnIncompatibleType
- **Intent:** The asInt_failsOnIncompatibleType function in the JsonValue_Test class is designed to validate that attempts to convert a JSON value of an incompatible type, such as a string or object, into an integer fail gracefully. This test ensures robust error handling for various data types when converting JSON strings to Java integers using methods like asInt().
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### asLong_failsOnIncompatibleType
- **Intent:** The asLong_failsOnIncompatibleType function in the JsonValue_Test class attempts to convert a value to a long and throws an exception if the conversion is not possible because the input value does not have a compatible type.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### asFloat_failsOnIncompatibleType
- **Intent:** The asFloat_failsOnIncompatibleType function in the JsonValue_Test class is used to test if a function called asFloat fails when provided with an incompatible type. This test ensures that the implementation correctly handles errors or exceptions related to non-float inputs, maintaining the expected behavior of the code.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### asDouble_failsOnIncompatibleType
- **Intent:** The asDouble_failsOnIncompatibleType function is designed to test the behavior of converting a JSON value to a double. It expects that attempting to convert a JSON object, array, or string to a double should fail due to an incompatible type mismatch. This test ensures that the JSON converter properly handles unexpected data types gracefully.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### asBoolean_failsOnIncompatibleType
- **Intent:** The asBoolean_failsOnIncompatibleType function in the JsonValue_Test class is designed to test whether an object can be successfully converted to a boolean when it does not contain a boolean value. The function calls the assertException method to ensure that attempting to convert an incompatible type (e.g., a number or string) results in an exception being thrown, which verifies the correct handling of non-boolean values in JSON data conversion.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method in the JsonValue_Test class is responsible for executing various actions such as writing to a file, converting the object to a string, and handling different data types like integers, longs, floats, doubles, and booleans.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, toString, asObject, asArray, asString, asInt, asLong, asFloat, asDouble, asBoolean
- **Variables:** None

#### isXxx_returnsFalseForIncompatibleType
- **Intent:** The method isXxx_returnsFalseForIncompatibleType checks if a given JSON value does not match the expected type according to the specified conditions. It asserts that if the JSON value is of an incompatible type (e.g., integer instead of string), it should return false. The test is designed to ensure robust handling of various JSON data types in applications using JSONValue classes.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, isArray, isObject, isString, isNumber, isBoolean, isNull, isTrue, isFalse
- **Variables:** jsonValue

#### write
- **Intent:** The write method in the JsonValue_Test class of the JsonValue class writes JSON data to a JsonWriter.
- **Parameters:** JsonWriter writer
- **Returns:** void
- **Calls:** None
- **Variables:** None

## Internal Call Relationships
- `testConstantsAreLiterals -> assertEquals`
- `valueOf_int -> assertEquals`
- `valueOf_int -> value`
- `valueOf_int -> valueOf`
- `valueOf_long -> assertEquals`
- `valueOf_long -> value`
- `valueOf_long -> valueOf`
- `valueOf_float -> assertEquals`
- `valueOf_float -> value`
- `valueOf_float -> valueOf`
- `valueOf_double -> assertEquals`
- `valueOf_double -> value`
- `valueOf_double -> valueOf`
- `valueOf_boolean -> assertSame`
- `valueOf_boolean -> value`
- `valueOf_boolean -> valueOf`
- `valueOf_string -> assertEquals`
- `valueOf_string -> value`
- `valueOf_string -> valueOf`
- `readFrom_string -> assertEquals`
- `readFrom_string -> readFrom`
- `readFrom_string -> value`
- `readFrom_string -> assertSame`
- `readFrom_reader -> assertEquals`
- `readFrom_reader -> readFrom`
- `readFrom_reader -> value`
- `readFrom_reader -> assertSame`
- `readFrom_reader_doesNotCloseReader -> spy`
- `readFrom_reader_doesNotCloseReader -> readFrom`
- `readFrom_reader_doesNotCloseReader -> close`
- `readFrom_reader_doesNotCloseReader -> verify`
- `readFrom_reader_doesNotCloseReader -> never`
- `writeTo -> writeTo`
- `writeTo -> assertEquals`
- `writeTo -> toString`
- `writeTo_failsWithNullWriter -> assertException`
- `run -> writeTo`
- `run -> toString`
- `run -> asObject`
- `run -> asArray`
- `run -> asString`
- `run -> asInt`
- `run -> asLong`
- `run -> asFloat`
- `run -> asDouble`
- `run -> asBoolean`
- `writeTo_failsWithNullConfig -> assertException`
- `toString_failsWithNullConfig -> assertException`
- `writeTo_doesNotCloseWriter -> spy`
- `writeTo_doesNotCloseWriter -> writeTo`
- `writeTo_doesNotCloseWriter -> close`
- `writeTo_doesNotCloseWriter -> verify`
- `writeTo_doesNotCloseWriter -> never`
- `asObject_failsOnIncompatibleType -> assertException`
- `asArray_failsOnIncompatibleType -> assertException`
- `asString_failsOnIncompatibleType -> assertException`
- `asInt_failsOnIncompatibleType -> assertException`
- `asLong_failsOnIncompatibleType -> assertException`
- `asFloat_failsOnIncompatibleType -> assertException`
- `asDouble_failsOnIncompatibleType -> assertException`
- `asBoolean_failsOnIncompatibleType -> assertException`
- `isXxx_returnsFalseForIncompatibleType -> assertFalse`
- `isXxx_returnsFalseForIncompatibleType -> isArray`
- `isXxx_returnsFalseForIncompatibleType -> isObject`
- `isXxx_returnsFalseForIncompatibleType -> isString`
- `isXxx_returnsFalseForIncompatibleType -> isNumber`
- `isXxx_returnsFalseForIncompatibleType -> isBoolean`
- `isXxx_returnsFalseForIncompatibleType -> isNull`
- `isXxx_returnsFalseForIncompatibleType -> isTrue`
- `isXxx_returnsFalseForIncompatibleType -> isFalse`

## Entry Points
> These functions are never called from anywhere in the project.

- `testConstantsAreLiterals`
- `valueOf_int`
- `valueOf_long`
- `valueOf_float`
- `valueOf_double`
- `valueOf_boolean`
- `valueOf_string`
- `readFrom_string`
- `readFrom_reader`
- `readFrom_reader_doesNotCloseReader`
- `writeTo_failsWithNullWriter`
- `writeTo_failsWithNullConfig`
- `toString_failsWithNullConfig`
- `writeTo_doesNotCloseWriter`
- `asObject_failsOnIncompatibleType`
- `asArray_failsOnIncompatibleType`
- `asString_failsOnIncompatibleType`
- `asInt_failsOnIncompatibleType`
- `asLong_failsOnIncompatibleType`
- `asFloat_failsOnIncompatibleType`
- `asDouble_failsOnIncompatibleType`
- `asBoolean_failsOnIncompatibleType`
- `isXxx_returnsFalseForIncompatibleType`

## Exported Functions
> Not called within this file but used by other files in the project.

- `write`
- `run`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `assertException` — called by 11 function(s)
- `assertEquals` — called by 9 function(s)
- `value` — called by 8 function(s)
- `valueOf` — called by 6 function(s)
- `assertSame` — called by 3 function(s)

## Recursive Functions
> These functions call themselves directly.

- `writeTo` — calls itself directly

## Longest Execution Path
- `run → writeTo → assertEquals`

