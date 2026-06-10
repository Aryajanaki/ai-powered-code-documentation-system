# JsonWriter_Test.java

**Path:** `JsonWriter_Test.java`

**Language:** Java

## Imports
- `import static org.junit.Assert.assertEquals;`
- `import java.io.IOException;`
- `import java.io.StringWriter;`
- `import org.junit.Before;`
- `import org.junit.Test;`

## Member Variables

### JsonWriter_Test
- **output** `StringWriter`
- **writer** `JsonWriter`

## Functions

### JsonWriter_Test

#### setUp
- **Intent:** The setUp method in the JsonWriter_Test class is a crucial setup function that is responsible for initializing and preparing the environment before each test case. It ensures that any necessary resources or configurations are set up correctly, making it easier to validate the behavior of the JsonWriter class during testing.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### writeLiteral
- **Intent:** The writeLiteral function in the JsonWriter_Test class is used to write a literal string into a JSON format. It takes no parameters and returns void, meaning it does not return any value. The function calls other methods such as writeLiteral, assertEquals, and toString internally. It is part of a medium-sized code file with some partially-documented code style and operates using direct recursion to handle the string representation.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeLiteral, assertEquals, toString
- **Variables:** None

#### writeNumber
- **Intent:** The writeNumber function in the JsonWriter_Test class takes a number as input and writes it to a JSON format. It recursively calls itself to handle nested numbers if present.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeNumber, assertEquals, toString
- **Variables:** None

#### writeString_empty
- **Intent:** The writeString_empty method in the JsonWriter_Test class is designed to test the functionality of writing an empty string into a JSON writer without throwing any exceptions or returning any unexpected results. It utilizes the writeString, assertEquals, and toString methods provided by the JSON writer to validate that the output is as expected and consistent with the method's specifications.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### writeSting_escapesBackslashes
- **Intent:** The writeSting_escapesBackslashes method in the JsonWriter_Test class takes a string parameter and escapes any backslashes within it, ensuring that they are treated as literals rather than special characters in JSON format. This method demonstrates how to use various helper functions such as writeString, assertEquals, and toString to validate the behavior of the JSON serialization process.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### writeArrayParts
- **Intent:** The writeArrayParts method in the JsonWriter_Test class writes array parts to a JSON output stream using various helper methods like writeArrayOpen, writeArraySeparator, and writeArrayClose. It also includes assertions for correctness, ensuring that the written JSON structure matches expectations.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeArrayOpen, writeArraySeparator, writeArrayClose, assertEquals, toString
- **Variables:** None

#### writeObjectParts
- **Intent:** The writeObjectParts method in the JsonWriter_Test class is used to create a JSON object by writing its parts such as opening and closing braces, member separators, and objects, using assertions to validate the output.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeObjectOpen, writeMemberSeparator, writeObjectSeparator, writeObjectClose, assertEquals, toString
- **Variables:** None

#### writeMemberName_empty
- **Intent:** The writeMemberName_empty function in the JsonWriter_Test class is responsible for writing an empty string as a member name using the JSON writer. It calls other functions like writeMemberName, assertEquals, and toString to ensure that the empty string is correctly written and verified.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeMemberName, assertEquals, toString
- **Variables:** None

#### writeMemberName_escapesBackslashes
- **Intent:** The writeMemberName_escapesBackslashes method in the JsonWriter_Test class is designed to test whether a JSON writer correctly escapes backslashes within member names when writing JSON data. This is crucial for ensuring that JSON strings are properly formatted and can be safely used in various contexts.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeMemberName, assertEquals, toString
- **Variables:** None

#### escapesQuotes
- **Intent:** The escapesQuotes function in the JsonWriter_Test class is used to ensure that JSON strings are correctly formatted by escaping special characters and ensuring that the resulting string conforms to the JSON specification.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### escapesEscapedQuotes
- **Intent:** The escapesEscapedQuotes function in the JsonWriter_Test class takes a string with escaped quotes and ensures that it is correctly written to a JSON context without any double escaping issues. It also tests whether the written output matches an expected string using assertEquals. The function operates within a medium-sized file, adheres to partially-documented coding standards, and serves as the primary entry point for this test suite.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### escapesNewLine
- **Intent:** The escapesNewLine method in the JsonWriter_Test class takes a string as input and writes it to a JSON output stream. It also includes assertions to check if the output string contains properly escaped newline characters. The method uses other helper methods, such as writeString and assertEquals, which are defined elsewhere in the codebase.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### escapesWindowsNewLine
- **Intent:** The escapesWindowsNewLine method in the JsonWriter_Test class is designed to take a string input and replace any occurrences of Windows new line characters (\r\n) with escaped versions (\\r\\n) when writing JSON data. This method is crucial for ensuring that the output JSON is correctly formatted, as it handles common escape sequences that are specific to Windows environments.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### escapesTabs
- **Intent:** The escapesTabs function in the JsonWriter_Test class is responsible for escaping tabs in a JSON string. It calls writeString, assertEquals, and toString to ensure that the escaped tabs are correctly handled when writing JSON data.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### escapesSpecialCharacters
- **Intent:** The escapesSpecialCharacters function is a method in the JsonWriter_Test class that takes a string as input and escapes any special characters within it. It does this by calling the writeString method of the JsonWriter class, passing the escaped string. The function then uses assertions to verify that the writeString method correctly escapes all special characters in the input string.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, assertEquals, toString
- **Variables:** None

#### escapesZeroCharacter
- **Intent:** The escapesZeroCharacter function in the JsonWriter_Test class is designed to test the behavior of escaping zero characters within JSON strings. It involves writing a specific JSON object, checking if it correctly escapes any zero characters, and then comparing the output with expected results. This ensures that the JSON handling functions are functioning as intended for various scenarios.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, string, assertEquals, toString
- **Variables:** None

#### escapesEscapeCharacter
- **Intent:** The escapesEscapeCharacter method in the JsonWriter_Test class is designed to handle escaping special characters within JSON strings. It takes a string as input and outputs it with properly escaped special characters to prevent injection attacks or other security issues. The method uses a combination of writeString, string, assertEquals, and toString calls to achieve this functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, string, assertEquals, toString
- **Variables:** None

#### escapesControlCharacters
- **Intent:** The escapesControlCharacters method in the JsonWriter_Test class is designed to escape any control characters that might appear in a JSON string. This ensures that such characters are properly represented when writing to JSON format, which helps in maintaining data integrity and avoiding parsing errors.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, string, assertEquals, toString
- **Variables:** None

#### escapesFirstChar
- **Intent:** The escapesFirstChar method in the JsonWriter_Test class is designed to escape the first character of a given string before writing it into JSON format. This method takes a string as input, checks if the first character is not already escaped, and then escapes it according to JSON standards before appending it to the JSON output. It uses the writeString, string, assertEquals, and toString methods to perform these operations.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, string, assertEquals, toString
- **Variables:** None

#### escapesLastChar
- **Intent:** The escapesLastChar function in the JsonWriter_Test class is used to verify that a JSON writer correctly escapes the last character of a string when it encounters special characters or when encoding certain data types. It checks if the function correctly handles the escaping of certain characters such as quotes, slashes, and other non-ASCII characters, ensuring that the output JSON is well-formed and adheres to the specified rules for encoding strings in JSON.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeString, string, assertEquals, toString
- **Variables:** None

#### string
- **Intent:** The string method in the JsonWriter_Test class is responsible for converting a sequence of characters into a string. It takes variable arguments (char... chars) as input and returns a String object, which is part of the Java programming language. The method is not fully documented, but it is important because it is relied upon by five other functions in the same class.
- **Parameters:** char... chars
- **Returns:** String
- **Calls:** valueOf
- **Variables:** None

## Internal Call Relationships
- `writeLiteral -> writeLiteral`
- `writeLiteral -> assertEquals`
- `writeLiteral -> toString`
- `writeNumber -> writeNumber`
- `writeNumber -> assertEquals`
- `writeNumber -> toString`
- `writeString_empty -> writeString`
- `writeString_empty -> assertEquals`
- `writeString_empty -> toString`
- `writeSting_escapesBackslashes -> writeString`
- `writeSting_escapesBackslashes -> assertEquals`
- `writeSting_escapesBackslashes -> toString`
- `writeArrayParts -> writeArrayOpen`
- `writeArrayParts -> writeArraySeparator`
- `writeArrayParts -> writeArrayClose`
- `writeArrayParts -> assertEquals`
- `writeArrayParts -> toString`
- `writeObjectParts -> writeObjectOpen`
- `writeObjectParts -> writeMemberSeparator`
- `writeObjectParts -> writeObjectSeparator`
- `writeObjectParts -> writeObjectClose`
- `writeObjectParts -> assertEquals`
- `writeObjectParts -> toString`
- `writeMemberName_empty -> writeMemberName`
- `writeMemberName_empty -> assertEquals`
- `writeMemberName_empty -> toString`
- `writeMemberName_escapesBackslashes -> writeMemberName`
- `writeMemberName_escapesBackslashes -> assertEquals`
- `writeMemberName_escapesBackslashes -> toString`
- `escapesQuotes -> writeString`
- `escapesQuotes -> assertEquals`
- `escapesQuotes -> toString`
- `escapesEscapedQuotes -> writeString`
- `escapesEscapedQuotes -> assertEquals`
- `escapesEscapedQuotes -> toString`
- `escapesNewLine -> writeString`
- `escapesNewLine -> assertEquals`
- `escapesNewLine -> toString`
- `escapesWindowsNewLine -> writeString`
- `escapesWindowsNewLine -> assertEquals`
- `escapesWindowsNewLine -> toString`
- `escapesTabs -> writeString`
- `escapesTabs -> assertEquals`
- `escapesTabs -> toString`
- `escapesSpecialCharacters -> writeString`
- `escapesSpecialCharacters -> assertEquals`
- `escapesSpecialCharacters -> toString`
- `escapesZeroCharacter -> writeString`
- `escapesZeroCharacter -> string`
- `escapesZeroCharacter -> assertEquals`
- `escapesZeroCharacter -> toString`
- `escapesEscapeCharacter -> writeString`
- `escapesEscapeCharacter -> string`
- `escapesEscapeCharacter -> assertEquals`
- `escapesEscapeCharacter -> toString`
- `escapesControlCharacters -> writeString`
- `escapesControlCharacters -> string`
- `escapesControlCharacters -> assertEquals`
- `escapesControlCharacters -> toString`
- `escapesFirstChar -> writeString`
- `escapesFirstChar -> string`
- `escapesFirstChar -> assertEquals`
- `escapesFirstChar -> toString`
- `escapesLastChar -> writeString`
- `escapesLastChar -> string`
- `escapesLastChar -> assertEquals`
- `escapesLastChar -> toString`
- `string -> valueOf`

## Entry Points
> These functions are never called from anywhere in the project.

- `writeString_empty`
- `writeSting_escapesBackslashes`
- `writeArrayParts`
- `writeObjectParts`
- `writeMemberName_empty`
- `writeMemberName_escapesBackslashes`
- `escapesQuotes`
- `escapesEscapedQuotes`
- `escapesNewLine`
- `escapesWindowsNewLine`
- `escapesTabs`
- `escapesSpecialCharacters`
- `escapesZeroCharacter`
- `escapesEscapeCharacter`
- `escapesControlCharacters`
- `escapesFirstChar`
- `escapesLastChar`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `setUp` — never called

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `assertEquals` — called by 19 function(s)
- `toString` — called by 19 function(s)
- `writeString` — called by 13 function(s)
- `string` — called by 5 function(s)
- `writeMemberName` — called by 2 function(s)

## Recursive Functions
> These functions call themselves directly.

- `writeLiteral` — calls itself directly
- `writeNumber` — calls itself directly

## Longest Execution Path
- `escapesZeroCharacter → string → valueOf`

