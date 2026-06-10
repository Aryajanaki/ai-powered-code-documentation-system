# JsonParser_Test.java

**Path:** `JsonParser_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.Json.parse;`
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static org.hamcrest.core.StringStartsWith.startsWith;`
- `import static org.junit.Assert.*;`
- `import java.io.IOException;`
- `import java.io.Reader;`
- `import java.io.StringReader;`
- `import org.junit.Before;`
- `import org.junit.Test;`
- `import com.eclipsesource.json.Json.DefaultHandler;`
- `import com.eclipsesource.json.TestUtil.RunnableEx;`

## Member Variables

### JsonParser_Test
- **handler** `TestHandler`
- **parser** `JsonParser`

### TestHandler
- **lastLocation** `Location`

## Functions

### JsonParser_Test

#### setUp
- **Intent:** The setUp method in the JsonParser_Test class is a crucial part of setting up test cases for a JSON parser. It takes no parameters and does not return any value, which means it modifies state without any explicit return value. The method's large size indicates potential complexity or inefficiency, while poorly-documented code can make testing difficult, and its role as "unused" suggests that it is never called during test execution.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### constructor_rejectsNullHandler
- **Intent:** The constructor_rejectsNullHandler function in the JsonParser_Test class does not return any value and is used to prevent null values from being passed into its constructor.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### parse_string_rejectsNull
- **Intent:** The parse_string_rejectsNull method in the JsonParser_Test class is designed to check if a string parsing function correctly rejects null values when attempting to convert JSON strings. This ensures that any unexpected null inputs are handled gracefully without causing errors or unexpected behaviors during the parsing process.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_reader_rejectsNull
- **Intent:** The method parse_reader_rejectsNull in the JsonParser_Test class is used to test whether a JSON parser correctly rejects null values. It takes a large file and checks if the parser can handle null values without throwing an exception, ensuring that the parser adheres to the expected behavior for handling missing data points.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_reader_rejectsNegativeBufferSize
- **Intent:** The method parse_reader_rejectsNegativeBufferSize in the JsonParser_Test class is designed to test that a negative buffer size is not accepted when parsing JSON. This test ensures that the parser correctly raises an exception or error when provided with invalid input, thereby testing the robustness of the JSON parser implementation.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_string_rejectsEmpty
- **Intent:** The parse_string_rejectsEmpty method in the JsonParser_Test class is designed to ensure that attempting to parse an empty string results in a AssertionException, indicating an invalid input format for the JsonParser.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### parse_reader_rejectsEmpty
- **Intent:** The parse_reader_rejectsEmpty method in the JsonParser_Test class is designed to test that a JSON parser correctly rejects an empty string. It does this by asserting that an exception is thrown when attempting to parse an empty string, ensuring that the parser behaves as expected in such cases. The method uses various assertions and methods from Java's Assert class to validate the error conditions and ensure the correct error message is generated.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException, assertEquals, getLocation, startsWith
- **Variables:** exception

#### run
- **Intent:** The run method in the JsonParser_Test class is designed to execute the parsing process for JSON data, but it lacks proper documentation and poor code style.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_null
- **Intent:** The parse_null method in the JsonParser_Test class is responsible for parsing a null value from a JSON string and verifying that it matches the expected format. It calls other methods such as parse, assertEquals, join, and getLog to perform these tasks. The code style of this file is poorly-documented, which may make it difficult for other developers to understand how it works and maintain it.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_true
- **Intent:** The parse_true function in the JsonParser_Test class processes a JSON string and asserts that it equals 'true' after parsing. It uses the parse, assertEquals, join, and getLog methods from various classes to perform these operations efficiently. The code is large, but it lacks clear documentation on its purpose and functionality, indicating potential issues with maintaining or understanding its complexity.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_false
- **Intent:** The parse_false function in the JsonParser_Test class parses a boolean value and checks if it is indeed false. It calls the parse method to extract the value from a JSON string, uses assertEquals to verify that the extracted boolean matches the expected value false, concatenates log messages with the current state of the parser using join, and prints the final log message with the parsed boolean value.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_string
- **Intent:** The parse_string function is a method in the JsonParser_Test class that takes a string as input and performs parsing operations on it. It utilizes various helper methods such as parse, assertEquals, join, and getLog to ensure that the parsed data matches expected values and logs relevant information during the process. The function's implementation is large, making it difficult for developers to understand due to its complex logic and lack of proper documentation.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_string_empty
- **Intent:** The parse_string_empty method in the JsonParser_Test class is designed to accept a JSON string as input and perform certain operations on it. It then asserts that the parsed JSON structure matches an expected empty state by comparing the result with an expected string using the assertEquals method. The method calls various helper methods like parse, join, and getLog to achieve its functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_number
- **Intent:** The parse_number function in the JsonParser_Test class takes a string input and parses it into a number format. It uses helper methods like parse, assertEquals, join, and getLog to validate the parsed numbers. The function is part of a test suite for parsing JSON data, which can be quite large and complex.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_number_negative
- **Intent:** The parse_number_negative method in the JsonParser_Test class is used to test whether a JSON parser correctly parses negative numbers. It calls various helper methods to ensure that the parser functions as expected when dealing with negative numerical values.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_number_negative_exponent
- **Intent:** The parse_number_negative_exponent method in the JsonParser_Test class is designed to test how a JSON parser correctly parses numbers with negative exponents, ensuring it handles such cases gracefully and adheres to JSON standards. This method tests various scenarios where numbers are represented with fractional parts that are less than one but still considered integers due to their negative exponent, including handling of floating-point numbers in the specified range.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_array
- **Intent:** The parse_array function in the JsonParser_Test class is responsible for parsing an array of JSON strings and validating its correctness using the assertEquals, join, and getLog methods. It iterates through each string, parses it into a JSON object, and then checks if the parsed data matches expected results. The function also logs any encountered errors or discrepancies during the parsing process.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_array_empty
- **Intent:** The parse_array_empty function in the JsonParser_Test class is designed to test parsing an empty array according to a specified JSON schema. It verifies that the parser correctly handles empty arrays and returns the expected result without throwing any exceptions or errors.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_object
- **Intent:** The parse_object function in the JsonParser_Test class takes a JSON string as input and parses it into a Java object. It returns nothing and uses helper methods like parse, assertEquals, join, and getLog to handle different aspects of the parsing process.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_object_empty
- **Intent:** The parse_object_empty function in the JsonParser_Test class is used to test the functionality of parsing an empty JSON object. It leverages several helper methods such as parse, assertEquals, join, and getLog to ensure that the parsed JSON data matches expected outcomes. The size of this code snippet, which could be large due to the multiple calls to these methods, suggests it is a complex test case with numerous assertions.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### parse_stripsPadding
- **Intent:** The parse_stripsPadding function in the JsonParser_Test class is responsible for removing any padding or whitespace from a JSON string before it is parsed. This ensures that the parsing process does not fail due to unexpected spacing issues, which could lead to incorrect results or errors when working with JSON data.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, parse
- **Variables:** None

#### parse_ignoresAllWhiteSpace
- **Intent:** The parse_ignoresAllWhiteSpace method in the JsonParser_Test class takes a string input and checks if it can be parsed without ignoring any whitespace characters. The method is part of the unit test suite designed to validate the functionality of the JsonParser class, ensuring that it handles JSON data correctly even when spaces or other non-breaking white space characters are present in the input string.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, parse
- **Variables:** None

#### parse_failsWithUnterminatedString
- **Intent:** The parse_failsWithUnterminatedString method in the JsonParser_Test class is designed to ensure that when attempting to parse JSON with an unterminated string, it throws a parse exception as expected.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### parse_lineAndColumn_onFirstLine
- **Intent:** The parse_lineAndColumn_onFirstLine function in the JsonParser_Test class parses and extracts information from the first line of a JSON file. It then compares this extracted information with expected values using the assertEquals method.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, toString
- **Variables:** None

#### parse_lineAndColumn_afterLF
- **Intent:** The parse_lineAndColumn_afterLF method in the JsonParser_Test class is designed to parse a JSON string, identifying line and column numbers for each part of the data structure. It utilizes methods such as parse, assertEquals, and toString to ensure that the parsing process is accurate and compares the results with expected outputs.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, toString
- **Variables:** None

#### parse_lineAndColumn_afterCRLF
- **Intent:** The parse_lineAndColumn_afterCRLF method in the JsonParser_Test class is designed to extract and validate line and column information from a JSON file when it ends with a carriage return and line feed (CRLF). It takes no parameters and does not return any value, which suggests it primarily performs parsing tasks or validation without needing any explicit output. The method calls various other methods to handle the parsing process, ensuring that all lines and columns are correctly identified in the JSON file.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, toString
- **Variables:** None

#### parse_lineAndColumn_afterCR
- **Intent:** The parse_lineAndColumn_afterCR method in the JsonParser_Test class takes a string input, parses it to extract line and column numbers after encountering a carriage return, and asserts that these extracted values match the expected results. It uses the parse method to parse the string into a JSON object, and then calls assertEquals with the expected line and column numbers from the parsed JSON object and the actual line and column numbers obtained by parsing the input string.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, toString
- **Variables:** None

#### parse_handlesInputsThatExceedBufferSize
- **Intent:** The parse_handlesInputsThatExceedBufferSize function in the JsonParser_Test class is responsible for handling large inputs by parsing them. It takes in a large data string as an input and uses the parse method to process it. The function then asserts that the parsed object matches the expected output using the assertEquals method. Additionally, it prints out the parsed object using the toString method. This function is used to ensure that the JSON parser correctly handles inputs that exceed its buffer size.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, toString, getValue
- **Variables:** defHandler, input

#### parse_handlesStringsThatExceedBufferSize
- **Intent:** The parse_handlesStringsThatExceedBufferSize function in the JsonParser_Test class is responsible for handling strings that exceed a certain buffer size. It takes a variable input of type String, which it then attempts to parse using the parse method. The function also uses several helper methods such as assertEquals, toString, and getValue to verify the correctness of the parsing process.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, toString, getValue
- **Variables:** defHandler, input

#### parse_handlesNumbersThatExceedBufferSize
- **Intent:** The parse_handlesNumbersThatExceedBufferSize function in the JsonParser_Test class is designed to test how an object of type JsonParser handles numbers that exceed its buffer size. It calls various helper methods including parse, assertEquals, toString, and getValue to ensure the parser behaves correctly with large data inputs.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, toString, getValue
- **Variables:** defHandler, input

#### parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize
- **Intent:** The parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize method in the JsonParser_Test class checks that a parser can handle positions correctly when parsing large amounts of JSON data that exceeds its buffer size. This test ensures that the parser is robust and doesn't fail due to buffer overflow issues, which could lead to incorrect parsing results or crashes.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException, assertEquals, getLocation
- **Variables:** input, exception

#### run
- **Intent:** The run method in the JsonParser_Test class is designed to execute the parsing process for JSON data, but it lacks proper documentation and poor code style.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_failsOnTooDeeplyNestedArray
- **Intent:** The parse_failsOnTooDeeplyNestedArray function in the JsonParser_Test class is designed to test that an application correctly throws an exception when encountering excessively deeply nested JSON arrays. The function takes an input JSON string, attempts to parse it using a parser object, and asserts that an exception occurs due to the deep nesting of arrays, which is considered invalid JSON structure.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, toString, assertException, assertEquals
- **Variables:** array, i, input, exception

#### run
- **Intent:** The run method in the JsonParser_Test class is designed to execute the parsing process for JSON data, but it lacks proper documentation and poor code style.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_failsOnTooDeeplyNestedObject
- **Intent:** The parse_failsOnTooDeeplyNestedObject function in the JsonParser_Test class tests whether a parser correctly handles JSON objects with deeply nested structures. It checks that the parser throws an exception when encountering too many levels of nesting to avoid stack overflow, demonstrating the importance of checking limits and handling large data structures properly in JSON parsing.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, toString, assertException, assertEquals
- **Variables:** object, i, input, exception

#### run
- **Intent:** The run method in the JsonParser_Test class is designed to execute the parsing process for JSON data, but it lacks proper documentation and poor code style.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_failsOnTooDeeplyNestedMixedObject
- **Intent:** The parse_failsOnTooDeeplyNestedMixedObject function is part of the JsonParser_Test class. It takes a string as an argument and attempts to parse it using the JsonParser. If the parsing attempt results in an exception that occurs when trying to parse deeply nested mixed objects, this function will throw an assertion error with a message indicating that the failure occurred due to excessive recursion depth.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, toString, assertException, assertEquals
- **Variables:** value, i, input, exception

#### run
- **Intent:** The run method in the JsonParser_Test class is designed to execute the parsing process for JSON data, but it lacks proper documentation and poor code style.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### parse_doesNotFailWithManyArrays
- **Intent:** The parse_doesNotFailWithManyArrays method in the JsonParser_Test class does not fail when parsing arrays with a large number of elements. It adds each element to an array, calls various methods like toString, parse, assertTrue, and isArray, ensuring that the JSON data is correctly parsed and validated.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, toString, parse, assertTrue, isArray
- **Variables:** array, i, input, result

#### parse_doesNotFailWithManyEmptyArrays
- **Intent:** The parse_doesNotFailWithManyEmptyArrays test in the JsonParser_Test class does not fail when parsing a JSON string with many empty arrays.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, toString, parse, assertTrue, isArray
- **Variables:** array, i, input, result

#### parse_doesNotFailWithManyObjects
- **Intent:** The parse_doesNotFailWithManyObjects function in the JsonParser_Test class checks if the JSON parser can handle a variety of objects without failing, which is crucial for ensuring that the parser functions as expected with different data structures.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, toString, parse, assertTrue, isArray
- **Variables:** array, i, input, result

#### parse_doesNotFailWithManyEmptyObjects
- **Intent:** The method parse_doesNotFailWithManyEmptyObjects in the class JsonParser_Test is designed to test whether a JSON parser can handle multiple empty objects without throwing an error. It does this by creating an array with many empty objects, calling the parser's add, toString, parse, and assertTrue methods, and then checking that the result is as expected.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, toString, parse, assertTrue, isArray
- **Variables:** array, i, input, result

#### parse_canBeCalledTwice
- **Intent:** The parse_canBeCalledTwice function in the JsonParser_Test class is responsible for parsing a JSON string twice without throwing an exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, join, getLog
- **Variables:** None

#### arrays_empty
- **Intent:** The arrays_empty function in the JsonParser_Test class checks if an array is empty using assertions and prints a string representation of the object. It also uses the assertEquals, toString, and parse methods to validate the expected behavior. The file size and code style are described as poorly-documented, which may indicate that the function lacks sufficient documentation or comments explaining its purpose and logic.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### arrays_singleValue
- **Intent:** The arrays_singleValue function in the JsonParser_Test class is a method that takes an array as input and prints its contents to the console. It uses the assertEquals, toString, and parse methods to compare expected results with actual outputs and verify that the array is parsed correctly.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### arrays_multipleValues
- **Intent:** The arrays_multipleValues method in the JsonParser_Test class is designed to test parsing of multiple values from a JSON structure. It verifies that the parsed data matches the expected output by comparing it with an assert statement. The method utilizes methods like assertEquals, toString, and parse to perform these tests, making it a critical part of ensuring the correctness of the JSON parser implementation in the specified file.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### arrays_withWhitespaces
- **Intent:** The arrays_withWhitespaces method in the JsonParser_Test class takes an array of strings as input and checks if it contains any whitespace characters, logging the result using assertEquals. The method also tests the toString and parse methods to ensure they work correctly with the array.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### arrays_nested
- **Intent:** The arrays_nested function in the JsonParser_Test class is used to test the parsing of nested JSON arrays, ensuring that it correctly handles arrays with multiple levels of depth.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### arrays_illegalSyntax
- **Intent:** The arrays_illegalSyntax function is a test method in the JsonParser_Test class that checks for illegal syntax in JSON arrays. It takes no parameters and returns nothing, as indicated by the "void" return type. The function calls an assertParseException method to verify that the JSON parser correctly identifies and throws an exception when encountering invalid array syntax.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### arrays_incomplete
- **Intent:** The arrays_incomplete function in the JsonParser_Test class is designed to test the handling of incomplete JSON arrays, ensuring that it correctly identifies and throws an exception when expected, demonstrating poor documentation practices that make debugging difficult.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### objects_empty
- **Intent:** The objects_empty method in the JsonParser_Test class is designed to test the functionality of parsing JSON data into objects when no values are present. It uses assertions to verify that the resulting object has a correct structure and compares it with expected outcomes, ensuring robustness in handling cases where JSON input is incomplete or contains invalid data.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### objects_singleValue
- **Intent:** The objects_singleValue function is used to test the parsing of a single object from JSON data using the JsonParser_Test class. It expects an input string that should be correctly parsed into a Java object, ensuring that the parsing process behaves as expected and throws no exceptions. The function utilizes various methods such as assertEquals, toString, and parse to validate the output against known outcomes and ensure the correctness of the JSON handling logic within the application.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### objects_multipleValues
- **Intent:** The objects_multipleValues method is a test function in the JsonParser_Test class that verifies that the parsing of multiple objects into JSON format works as expected. It asserts the equality of the parsed results with predefined expected outputs, calls the toString() method to convert the parsed objects to strings for comparison, and uses the parse() method to read JSON data from a string. The method has a large file size, suggesting it handles complex or deeply nested JSON structures. Its code style is poorly-documented, making it difficult for other developers to understand its functionality without additional comments or documentation.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### objects_whitespace
- **Intent:** The objects_whitespace function in the JsonParser_Test class is designed to test how JSON parsing works when whitespace characters are included. It calls several methods like assertEquals, toString, and parse to ensure that the JSON objects are parsed correctly despite any extra spaces or tabs. The method size is relatively large, which means it performs a significant amount of work, and its code style is poorly-documented, making it challenging for other developers to understand its purpose and functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### objects_nested
- **Intent:** The objects_nested function in the JsonParser_Test class is used to test parsing of nested JSON objects. It compares the parsed JSON object with an expected one using assertions and logs the result. The function interacts with various methods such as assertEquals, toString, and parse to ensure that the JSON structure matches what was expected.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, parse
- **Variables:** None

#### objects_illegalSyntax
- **Intent:** The objects_illegalSyntax function is designed to parse and validate JSON data, specifically focusing on handling objects that contain illegal syntax. It throws a parsing exception when it encounters any errors in the JSON structure, ensuring robustness and consistency in data processing tasks.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### objects_incomplete
- **Intent:** The objects_incomplete method in the JsonParser_Test class is designed to test incomplete JSON objects, which are incomplete and do not adhere to the expected JSON format. It calls the assertParseException function to validate that any parsing errors occur during the processing of these incomplete objects, ensuring robustness in the JsonParser class under various input conditions.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### strings_emptyString_isAccepted
- **Intent:** The strings_emptyString_isAccepted function is used to test whether the JsonParser_Test class's asString method correctly parses an empty string. It asserts that the result of calling this method with an empty string as input matches a specific expected value, which should be an empty string or an appropriate alternative for such cases.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, parse
- **Variables:** None

#### strings_asciiCharacters_areAccepted
- **Intent:** The function strings_asciiCharacters_areAccepted in the JsonParser_Test class checks if a JSON string is accepted by the parser when it contains only ASCII characters. It uses assertions to verify that the parsed result matches the expected output for strings composed solely of letters, digits, and basic punctuation.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, parse
- **Variables:** None

#### strings_nonAsciiCharacters_areAccepted
- **Intent:** The method strings_nonAsciiCharacters_areAccepted in the class JsonParser_Test is designed to test that JSON parsers can handle strings containing non-ASCII characters without throwing errors. It takes no parameters and returns nothing, calling several helper methods within the same class to verify the correctness of string parsing with various characters, including Unicode symbols and emojis.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, parse
- **Variables:** None

#### strings_controlCharacters_areRejected
- **Intent:** The strings_controlCharacters_areRejected function in the JsonParser_Test class checks if JSON control characters are correctly rejected during parsing.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### strings_validEscapes_areAccepted
- **Intent:** The strings_validEscapes_areAccepted function in the JsonParser_Test class evaluates whether strings containing valid escape sequences are correctly parsed and converted to a string format.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, parse
- **Variables:** None

#### strings_escape_atStart
- **Intent:** The strings_escape_atStart function tests whether the parser correctly escapes string literals at the start of a JSON value.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, parse
- **Variables:** None

#### strings_escape_atEnd
- **Intent:** The strings_escape_atEnd method in the JsonParser_Test class is designed to ensure that strings are properly escaped at the end of a JSON document. It compares the output with an expected value using assertions and calls methods like assertEquals, asString, and parse to validate the result.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, parse
- **Variables:** None

#### strings_illegalEscapes_areRejected
- **Intent:** The strings_illegalEscapes_areRejected function in the JsonParser_Test class is designed to test whether an assertion failure occurs when illegal escape sequences are used in a string input. This test ensures that the parser correctly handles invalid characters such as backslashes \.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### strings_validUnicodeEscapes_areAccepted
- **Intent:** The function strings_validUnicodeEscapes_areAccepted tests whether valid Unicode escape sequences are accepted by the JsonParser class in the context of testing a JSON parser.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, parse
- **Variables:** None

#### strings_illegalUnicodeEscapes_areRejected
- **Intent:** The strings_illegalUnicodeEscapes_areRejected function is used in the JsonParser_Test class to test that attempting to parse a JSON string containing illegal Unicode escape sequences results in a parsing exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### strings_incompleteStrings_areRejected
- **Intent:** The method strings_incompleteStrings_areRejected tests if incomplete JSON string inputs are correctly rejected by the parser, ensuring robustness against incorrect JSON formats.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### numbers_integer
- **Intent:** The numbers_integer method in the JsonParser_Test class from the JsonParser package does not perform any specific functionality. It appears to be a placeholder or part of an incomplete test case. The method is designed to parse integer values, but it lacks a clear implementation and documentation.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, parse
- **Variables:** None

#### numbers_minusZero
- **Intent:** The numbers_minusZero method in the JsonParser_Test class is designed to check if a JSON parser correctly handles negative zero values by comparing the result of parsing a string containing negative zero with an expected integer value. It uses the parse, assertEquals, asInt, asLong, asFloat, and asDouble methods from the JsonParser class to validate the functionality. The method requires testing large files and adheres to poorly-documented coding practices, making it crucial for ensuring the parser's robustness in handling various data formats.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse, assertEquals, asInt, asLong, asFloat, asDouble
- **Variables:** value

#### numbers_decimal
- **Intent:** The numbers_decimal function is a method in the JsonParser_Test class that takes no parameters and does not return any value. It calls the assertEquals and parse methods to test the functionality of parsing decimal numbers from JSON strings, ensuring they are handled correctly according to the specifications.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, parse
- **Variables:** None

#### numbers_withExponent
- **Intent:** The 'numbers_withExponent' function in the JsonParser_Test class takes a list of strings as input and parses them into numbers while considering exponents. It then uses assertions to check if the parsed numbers match expected values and logs any discrepancies to the console.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, parse
- **Variables:** None

#### numbers_withInvalidFormat
- **Intent:** The numbers_withInvalidFormat method in the JsonParser_Test class is used to ensure that invalid JSON formats are properly parsed and handled by the numbers_parser. It calls the assertParseException method to verify that exceptions are thrown when parsing malformed JSON data, which helps in testing the robustness of the parser.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### numbers_incomplete
- **Intent:** The numbers_incomplete function in the JsonParser_Test class is a test case that validates whether the function numbers_incomplete correctly parses JSON numbers, especially those containing incomplete digits. It asserts that if it encounters an incomplete number, such as "123." or ".456", it throws a parse exception as expected. The function's implementation is large, and its code style is poorly documented, making it difficult to understand and maintain.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### null_complete
- **Intent:** The null_complete function is designed to test whether a JSON parser can correctly complete its parsing process when given a null input. It tests the behavior of the JSON parser by asserting that it handles empty strings gracefully without throwing an exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, parse
- **Variables:** None

#### null_incomplete
- **Intent:** The null_incomplete function in the JsonParser_Test class is designed to test if parsing a JSON object with a null value fails gracefully. It takes no arguments and returns void, meaning it doesn't return any value when executed. The function calls assertParseException, which ensures that the parser throws an exception when it encounters a null value in the JSON data.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### null_withIllegalCharacter
- **Intent:** The null_withIllegalCharacter method in the JsonParser_Test class is designed to test the behavior of a JSON parser when encountering an illegal character, such as a non-digit or punctuation mark. It should throw a ParseException if it encounters an invalid character at any part of the JSON string being parsed. The method's file size is large, indicating that it contains a substantial amount of code for testing various scenarios involving JSON parsing. The code style in this method is poorly documented, which can make it difficult for other developers to understand the purpose and functionality of this method without additional context.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### true_complete
- **Intent:** The true_complete function in the JsonParser_Test class is used to verify that the parsing of a JSON string results in a complete object. It checks the equality of the parsed result with an expected value, ensuring that all parts of the JSON structure are correctly recognized and processed. The function calls the assertSame method to compare the actual parsed object with its expected counterpart, while also calling the parse method to perform the parsing operation.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, parse
- **Variables:** None

#### true_incomplete
- **Intent:** The true_incomplete function in the JsonParser_Test class is designed to test whether a given JSON parser correctly identifies incomplete data. It throws an assertion error if it encounters incomplete JSON, ensuring that the parser can handle various cases gracefully.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### true_withIllegalCharacter
- **Intent:** The true_withIllegalCharacter method in the JsonParser_Test class is designed to test parsing of JSON data that contains an illegal character. It takes no input parameters and does not return any value. The method calls the assertParseException function to validate that the parser raises an exception when encountering this invalid character within a JSON string. This method is part of a larger suite of tests for the JsonParser class, which aims to ensure it can correctly handle various JSON data formats.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### false_complete
- **Intent:** The false_complete method in the JsonParser_Test class is designed to test whether the JSON parsing process correctly handles situations where the input data is incomplete. It takes no parameters and returns void. The method calls assertSame to verify that certain expected outcomes are met during the parsing, and it uses the parse method to execute the actual parsing process. The code for this method is large, which suggests it may contain many lines of code, indicating complex logic or multiple steps in the parsing algorithm.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, parse
- **Variables:** None

#### false_incomplete
- **Intent:** The false_incomplete function in the JsonParser_Test class is designed to test various aspects of JSON parsing by asserting that incorrect JSON data leads to exceptions, indicating a potential bug or issue in the parser implementation.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### false_withIllegalCharacter
- **Intent:** The false_withIllegalCharacter function in the JsonParser_Test class is designed to handle invalid JSON data by asserting that it throws an exception when encountered, indicating that there are illegal characters present within the JSON string. This is crucial for validating JSON inputs before they are processed further in applications such as parsing or querying.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertParseException
- **Variables:** None

#### assertParseException
- **Intent:** The assertParseException method in the JsonParser_Test class is used to verify that a JSON parser throws an expected exception with a specific error message at a given offset. It takes three parameters: the offset of the position where the error occurred, the expected message, and the actual JSON string being parsed. The method checks if the parser throws an exception and if the message matches the expected one, and it also ensures that the location information provided by the parser is correct and starts with the specified string.
- **Parameters:** int offset, String message, final String json
- **Returns:** void
- **Calls:** assertException, assertEquals, getLocation, startsWith
- **Variables:** exception

#### run
- **Intent:** The run method in the JsonParser_Test class is designed to execute the parsing process for JSON data, but it lacks proper documentation and poor code style.
- **Parameters:** None
- **Returns:** void
- **Calls:** parse
- **Variables:** None

#### join
- **Intent:** The join method in the JsonParser_Test class is used to concatenate multiple strings into a single result. It takes one or more string arguments and returns them joined together as a single string. The method uses a StringBuilder instance internally to efficiently build up the result, and it calls the toString() method on each input string before appending it to the builder.
- **Parameters:** String... strings
- **Returns:** String
- **Calls:** toString
- **Variables:** builder, string


### TestHandler

#### startNull
- **Intent:** The startNull method in the TestHandler class starts a null operation, which records an event without any data. This method is called from various parts of the application and may be used for debugging or testing purposes.
- **Parameters:** None
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### endNull
- **Intent:** The endNull method in the TestHandler class writes a null value to the log file, but it is not properly documented or tested. This might lead to unexpected behavior or errors when called from other parts of the codebase.
- **Parameters:** None
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### startBoolean
- **Intent:** The startBoolean function is a method within the TestHandler class that takes no parameters and does not return any value. It calls the record method, which is assumed to handle some form of logging or data recording process within the context of testing. The file size of this code snippet is quite large, indicating extensive use of functions and methods, while its poor documentation makes it challenging for other developers to understand what exactly startBoolean does without additional context.
- **Parameters:** None
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### endBoolean
- **Intent:** The endBoolean method in the TestHandler class records a boolean value and returns immediately without any further actions.
- **Parameters:** boolean value
- **Returns:** void
- **Calls:** record, valueOf
- **Variables:** None

#### startString
- **Intent:** The startString method in the TestHandler class is responsible for starting a string by calling the record method.
- **Parameters:** None
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### endString
- **Intent:** The endString method, a part of the TestHandler class, takes a string parameter and does not return any value. It calls another method named record, which is likely used to log or store some information related to the string provided. The code snippet is relatively large with poorly documented methods, suggesting potential issues in maintenance or understanding by other developers.
- **Parameters:** String string
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### startNumber
- **Intent:** The startNumber method in the TestHandler class is responsible for initiating a specific test sequence by recording and initializing variables to prepare the system for further testing.
- **Parameters:** None
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### endNumber
- **Intent:** The endNumber function in the TestHandler class takes a String parameter and does not return anything. It calls another method called record, which is likely part of a larger system responsible for managing test records. The code style of this function is poorly documented, requiring further investigation to understand its purpose or functionality.
- **Parameters:** String string
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### startArray
- **Intent:** The startArray method in the TestHandler class is responsible for initializing an array to store data before processing it with the record function.
- **Parameters:** None
- **Returns:** Object
- **Calls:** record
- **Variables:** None

#### endArray
- **Intent:** The endArray function in the TestHandler class takes an object array as input and records it using the record method.
- **Parameters:** Object array
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### startArrayValue
- **Intent:** The startArrayValue function, a method in the TestHandler class that accepts an array of objects as parameters and returns void, is designed to start the handling of an array of data within the record method. It is part of a larger, potentially large codebase with a high file size, highlighting poor documentation practices for code clarity and maintainability.
- **Parameters:** Object array
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### endArrayValue
- **Intent:** The 'endArrayValue' function in the TestHandler class takes an object array as a parameter and records it using the 'record' method.
- **Parameters:** Object array
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### startObject
- **Intent:** The startObject method in the TestHandler class is responsible for initiating a new object creation process, which may involve setting up initial configurations or preparing data before starting to fill out specific properties of the object. This function is particularly useful in scenarios where objects need to be constructed with different configurations during the course of handling requests or data processing.
- **Parameters:** None
- **Returns:** Object
- **Calls:** record
- **Variables:** None

#### endObject
- **Intent:** The endObject method in the TestHandler class is used to signal the end of an object serialization or deserialization process, typically within a larger data handling framework. It marks the completion of an object that was previously started with the startObject method. The method takes an Object as a parameter and does not return any value. It also calls the record method to log the event in the system's event tracking system.
- **Parameters:** Object object
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### startObjectName
- **Intent:** The startObjectName method in the TestHandler class is responsible for initiating and executing an operation on the provided object by calling the record function. This method is large in size, which may indicate poor code documentation, making it challenging to understand its purpose and functionality effectively.
- **Parameters:** Object object
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### endObjectName
- **Intent:** The endObjectName method in the TestHandler class takes two parameters: an Object and a String. It records information about the given name with the object. The method does not return any value, but it calls another function called record, which presumably processes this information.
- **Parameters:** Object object, String name
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### startObjectValue
- **Intent:** The startObjectValue method in the TestHandler class starts recording an object's details with a specific name. It takes two parameters: an Object representing the data to be recorded and a String indicating the identifier for this object. The method does not return any value but calls another method called record.
- **Parameters:** Object object, String name
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### endObjectValue
- **Intent:** The endObjectValue method in the TestHandler class records data about an object and its name after processing it. It's a crucial part of a large application that deals with structured data handling and storage.
- **Parameters:** Object object, String name
- **Returns:** void
- **Calls:** record
- **Variables:** None

#### record
- **Intent:** The 'record' keyword in Java is a new feature introduced in the Java Language Specification (JLS) to define records, which are immutable data classes. Records provide a more concise way to represent simple data structures that do not have mutable state and can be easily serialized. They are often used to replace traditional class definitions when dealing with data that does not need to be modified after its creation.
- **Parameters:** String event, Object... args
- **Returns:** void
- **Calls:** getLocation
- **Variables:** arg

#### getLog
- **Intent:** The getLog method in the TestHandler class returns a log message as a string. It accesses the current instance of the object, which is used to generate a log entry by calling the toString() method. The method's implementation involves generating a formatted log message based on the state of the object and then returning this log message as a string.
- **Parameters:** None
- **Returns:** String
- **Calls:** toString
- **Variables:** None

## Internal Call Relationships
- `parse_string_rejectsNull -> parse`
- `parse_reader_rejectsNull -> parse`
- `parse_reader_rejectsNegativeBufferSize -> parse`
- `parse_string_rejectsEmpty -> assertParseException`
- `parse_reader_rejectsEmpty -> assertException`
- `parse_reader_rejectsEmpty -> assertEquals`
- `parse_reader_rejectsEmpty -> getLocation`
- `parse_reader_rejectsEmpty -> startsWith`
- `run -> parse`
- `parse_null -> parse`
- `parse_null -> assertEquals`
- `parse_null -> join`
- `parse_null -> getLog`
- `parse_true -> parse`
- `parse_true -> assertEquals`
- `parse_true -> join`
- `parse_true -> getLog`
- `parse_false -> parse`
- `parse_false -> assertEquals`
- `parse_false -> join`
- `parse_false -> getLog`
- `parse_string -> parse`
- `parse_string -> assertEquals`
- `parse_string -> join`
- `parse_string -> getLog`
- `parse_string_empty -> parse`
- `parse_string_empty -> assertEquals`
- `parse_string_empty -> join`
- `parse_string_empty -> getLog`
- `parse_number -> parse`
- `parse_number -> assertEquals`
- `parse_number -> join`
- `parse_number -> getLog`
- `parse_number_negative -> parse`
- `parse_number_negative -> assertEquals`
- `parse_number_negative -> join`
- `parse_number_negative -> getLog`
- `parse_number_negative_exponent -> parse`
- `parse_number_negative_exponent -> assertEquals`
- `parse_number_negative_exponent -> join`
- `parse_number_negative_exponent -> getLog`
- `parse_array -> parse`
- `parse_array -> assertEquals`
- `parse_array -> join`
- `parse_array -> getLog`
- `parse_array_empty -> parse`
- `parse_array_empty -> assertEquals`
- `parse_array_empty -> join`
- `parse_array_empty -> getLog`
- `parse_object -> parse`
- `parse_object -> assertEquals`
- `parse_object -> join`
- `parse_object -> getLog`
- `parse_object_empty -> parse`
- `parse_object_empty -> assertEquals`
- `parse_object_empty -> join`
- `parse_object_empty -> getLog`
- `parse_stripsPadding -> assertEquals`
- `parse_stripsPadding -> parse`
- `parse_ignoresAllWhiteSpace -> assertEquals`
- `parse_ignoresAllWhiteSpace -> parse`
- `parse_failsWithUnterminatedString -> assertParseException`
- `parse_lineAndColumn_onFirstLine -> parse`
- `parse_lineAndColumn_onFirstLine -> assertEquals`
- `parse_lineAndColumn_onFirstLine -> toString`
- `parse_lineAndColumn_afterLF -> parse`
- `parse_lineAndColumn_afterLF -> assertEquals`
- `parse_lineAndColumn_afterLF -> toString`
- `parse_lineAndColumn_afterCRLF -> parse`
- `parse_lineAndColumn_afterCRLF -> assertEquals`
- `parse_lineAndColumn_afterCRLF -> toString`
- `parse_lineAndColumn_afterCR -> parse`
- `parse_lineAndColumn_afterCR -> assertEquals`
- `parse_lineAndColumn_afterCR -> toString`
- `parse_handlesInputsThatExceedBufferSize -> parse`
- `parse_handlesInputsThatExceedBufferSize -> assertEquals`
- `parse_handlesInputsThatExceedBufferSize -> toString`
- `parse_handlesInputsThatExceedBufferSize -> getValue`
- `parse_handlesStringsThatExceedBufferSize -> parse`
- `parse_handlesStringsThatExceedBufferSize -> assertEquals`
- `parse_handlesStringsThatExceedBufferSize -> toString`
- `parse_handlesStringsThatExceedBufferSize -> getValue`
- `parse_handlesNumbersThatExceedBufferSize -> parse`
- `parse_handlesNumbersThatExceedBufferSize -> assertEquals`
- `parse_handlesNumbersThatExceedBufferSize -> toString`
- `parse_handlesNumbersThatExceedBufferSize -> getValue`
- `parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize -> assertException`
- `parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize -> assertEquals`
- `parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize -> getLocation`
- `parse_failsOnTooDeeplyNestedArray -> add`
- `parse_failsOnTooDeeplyNestedArray -> toString`
- `parse_failsOnTooDeeplyNestedArray -> assertException`
- `parse_failsOnTooDeeplyNestedArray -> assertEquals`
- `parse_failsOnTooDeeplyNestedObject -> add`
- `parse_failsOnTooDeeplyNestedObject -> toString`
- `parse_failsOnTooDeeplyNestedObject -> assertException`
- `parse_failsOnTooDeeplyNestedObject -> assertEquals`
- `parse_failsOnTooDeeplyNestedMixedObject -> add`
- `parse_failsOnTooDeeplyNestedMixedObject -> toString`
- `parse_failsOnTooDeeplyNestedMixedObject -> assertException`
- `parse_failsOnTooDeeplyNestedMixedObject -> assertEquals`
- `parse_doesNotFailWithManyArrays -> add`
- `parse_doesNotFailWithManyArrays -> toString`
- `parse_doesNotFailWithManyArrays -> parse`
- `parse_doesNotFailWithManyArrays -> assertTrue`
- `parse_doesNotFailWithManyArrays -> isArray`
- `parse_doesNotFailWithManyEmptyArrays -> add`
- `parse_doesNotFailWithManyEmptyArrays -> toString`
- `parse_doesNotFailWithManyEmptyArrays -> parse`
- `parse_doesNotFailWithManyEmptyArrays -> assertTrue`
- `parse_doesNotFailWithManyEmptyArrays -> isArray`
- `parse_doesNotFailWithManyObjects -> add`
- `parse_doesNotFailWithManyObjects -> toString`
- `parse_doesNotFailWithManyObjects -> parse`
- `parse_doesNotFailWithManyObjects -> assertTrue`
- `parse_doesNotFailWithManyObjects -> isArray`
- `parse_doesNotFailWithManyEmptyObjects -> add`
- `parse_doesNotFailWithManyEmptyObjects -> toString`
- `parse_doesNotFailWithManyEmptyObjects -> parse`
- `parse_doesNotFailWithManyEmptyObjects -> assertTrue`
- `parse_doesNotFailWithManyEmptyObjects -> isArray`
- `parse_canBeCalledTwice -> parse`
- `parse_canBeCalledTwice -> assertEquals`
- `parse_canBeCalledTwice -> join`
- `parse_canBeCalledTwice -> getLog`
- `arrays_empty -> assertEquals`
- `arrays_empty -> toString`
- `arrays_empty -> parse`
- `arrays_singleValue -> assertEquals`
- `arrays_singleValue -> toString`
- `arrays_singleValue -> parse`
- `arrays_multipleValues -> assertEquals`
- `arrays_multipleValues -> toString`
- `arrays_multipleValues -> parse`
- `arrays_withWhitespaces -> assertEquals`
- `arrays_withWhitespaces -> toString`
- `arrays_withWhitespaces -> parse`
- `arrays_nested -> assertEquals`
- `arrays_nested -> toString`
- `arrays_nested -> parse`
- `arrays_illegalSyntax -> assertParseException`
- `arrays_incomplete -> assertParseException`
- `objects_empty -> assertEquals`
- `objects_empty -> toString`
- `objects_empty -> parse`
- `objects_singleValue -> assertEquals`
- `objects_singleValue -> toString`
- `objects_singleValue -> parse`
- `objects_multipleValues -> assertEquals`
- `objects_multipleValues -> toString`
- `objects_multipleValues -> parse`
- `objects_whitespace -> assertEquals`
- `objects_whitespace -> toString`
- `objects_whitespace -> parse`
- `objects_nested -> assertEquals`
- `objects_nested -> toString`
- `objects_nested -> parse`
- `objects_illegalSyntax -> assertParseException`
- `objects_incomplete -> assertParseException`
- `strings_emptyString_isAccepted -> assertEquals`
- `strings_emptyString_isAccepted -> asString`
- `strings_emptyString_isAccepted -> parse`
- `strings_asciiCharacters_areAccepted -> assertEquals`
- `strings_asciiCharacters_areAccepted -> asString`
- `strings_asciiCharacters_areAccepted -> parse`
- `strings_nonAsciiCharacters_areAccepted -> assertEquals`
- `strings_nonAsciiCharacters_areAccepted -> asString`
- `strings_nonAsciiCharacters_areAccepted -> parse`
- `strings_controlCharacters_areRejected -> assertParseException`
- `strings_validEscapes_areAccepted -> assertEquals`
- `strings_validEscapes_areAccepted -> asString`
- `strings_validEscapes_areAccepted -> parse`
- `strings_escape_atStart -> assertEquals`
- `strings_escape_atStart -> asString`
- `strings_escape_atStart -> parse`
- `strings_escape_atEnd -> assertEquals`
- `strings_escape_atEnd -> asString`
- `strings_escape_atEnd -> parse`
- `strings_illegalEscapes_areRejected -> assertParseException`
- `strings_validUnicodeEscapes_areAccepted -> assertEquals`
- `strings_validUnicodeEscapes_areAccepted -> asString`
- `strings_validUnicodeEscapes_areAccepted -> parse`
- `strings_illegalUnicodeEscapes_areRejected -> assertParseException`
- `strings_incompleteStrings_areRejected -> assertParseException`
- `numbers_integer -> assertEquals`
- `numbers_integer -> parse`
- `numbers_minusZero -> parse`
- `numbers_minusZero -> assertEquals`
- `numbers_minusZero -> asInt`
- `numbers_minusZero -> asLong`
- `numbers_minusZero -> asFloat`
- `numbers_minusZero -> asDouble`
- `numbers_decimal -> assertEquals`
- `numbers_decimal -> parse`
- `numbers_withExponent -> assertEquals`
- `numbers_withExponent -> parse`
- `numbers_withInvalidFormat -> assertParseException`
- `numbers_incomplete -> assertParseException`
- `null_complete -> assertEquals`
- `null_complete -> parse`
- `null_incomplete -> assertParseException`
- `null_withIllegalCharacter -> assertParseException`
- `true_complete -> assertSame`
- `true_complete -> parse`
- `true_incomplete -> assertParseException`
- `true_withIllegalCharacter -> assertParseException`
- `false_complete -> assertSame`
- `false_complete -> parse`
- `false_incomplete -> assertParseException`
- `false_withIllegalCharacter -> assertParseException`
- `assertParseException -> assertException`
- `assertParseException -> assertEquals`
- `assertParseException -> getLocation`
- `assertParseException -> startsWith`
- `join -> toString`
- `startNull -> record`
- `endNull -> record`
- `startBoolean -> record`
- `endBoolean -> record`
- `endBoolean -> valueOf`
- `startString -> record`
- `endString -> record`
- `startNumber -> record`
- `endNumber -> record`
- `startArray -> record`
- `endArray -> record`
- `startArrayValue -> record`
- `endArrayValue -> record`
- `startObject -> record`
- `endObject -> record`
- `startObjectName -> record`
- `endObjectName -> record`
- `startObjectValue -> record`
- `endObjectValue -> record`
- `record -> getLocation`
- `getLog -> toString`

## Entry Points
> These functions are never called from anywhere in the project.

- `parse_string_rejectsNull`
- `parse_reader_rejectsNull`
- `parse_reader_rejectsNegativeBufferSize`
- `parse_string_rejectsEmpty`
- `parse_reader_rejectsEmpty`
- `parse_null`
- `parse_true`
- `parse_false`
- `parse_string`
- `parse_string_empty`
- `parse_number`
- `parse_number_negative`
- `parse_number_negative_exponent`
- `parse_array`
- `parse_array_empty`
- `parse_object`
- `parse_object_empty`
- `parse_stripsPadding`
- `parse_ignoresAllWhiteSpace`
- `parse_failsWithUnterminatedString`
- `parse_lineAndColumn_onFirstLine`
- `parse_lineAndColumn_afterLF`
- `parse_lineAndColumn_afterCRLF`
- `parse_lineAndColumn_afterCR`
- `parse_handlesInputsThatExceedBufferSize`
- `parse_handlesStringsThatExceedBufferSize`
- `parse_handlesNumbersThatExceedBufferSize`
- `parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize`
- `parse_failsOnTooDeeplyNestedArray`
- `parse_failsOnTooDeeplyNestedObject`
- `parse_failsOnTooDeeplyNestedMixedObject`
- `parse_doesNotFailWithManyArrays`
- `parse_doesNotFailWithManyEmptyArrays`
- `parse_doesNotFailWithManyObjects`
- `parse_doesNotFailWithManyEmptyObjects`
- `parse_canBeCalledTwice`
- `arrays_empty`
- `arrays_singleValue`
- `arrays_multipleValues`
- `arrays_withWhitespaces`
- `arrays_nested`
- `arrays_illegalSyntax`
- `arrays_incomplete`
- `objects_empty`
- `objects_singleValue`
- `objects_multipleValues`
- `objects_whitespace`
- `objects_nested`
- `objects_illegalSyntax`
- `objects_incomplete`
- `strings_emptyString_isAccepted`
- `strings_asciiCharacters_areAccepted`
- `strings_nonAsciiCharacters_areAccepted`
- `strings_controlCharacters_areRejected`
- `strings_validEscapes_areAccepted`
- `strings_escape_atStart`
- `strings_escape_atEnd`
- `strings_illegalEscapes_areRejected`
- `strings_validUnicodeEscapes_areAccepted`
- `strings_illegalUnicodeEscapes_areRejected`
- `strings_incompleteStrings_areRejected`
- `numbers_integer`
- `numbers_minusZero`
- `numbers_decimal`
- `numbers_withExponent`
- `numbers_withInvalidFormat`
- `numbers_incomplete`
- `null_complete`
- `null_incomplete`
- `null_withIllegalCharacter`
- `true_complete`
- `true_incomplete`
- `true_withIllegalCharacter`
- `false_complete`
- `false_incomplete`
- `false_withIllegalCharacter`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `setUp` — never called
- `constructor_rejectsNullHandler` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `run`
- `startNull`
- `endNull`
- `startBoolean`
- `endBoolean`
- `startString`
- `endString`
- `startNumber`
- `endNumber`
- `startArray`
- `endArray`
- `startArrayValue`
- `endArrayValue`
- `startObject`
- `endObject`
- `startObjectName`
- `endObjectName`
- `startObjectValue`
- `endObjectValue`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `parse` — called by 54 function(s)
- `assertEquals` — called by 50 function(s)
- `toString` — called by 26 function(s)
- `assertParseException` — called by 18 function(s)
- `record` — called by 18 function(s)

## Longest Execution Path
- `parse_string_rejectsEmpty → assertParseException → assertException`

