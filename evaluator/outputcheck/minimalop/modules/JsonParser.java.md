# JsonParser.java

**Path:** `JsonParser.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import java.io.Reader;`
- `import java.io.StringReader;`

## Member Variables

### JsonParser
- **handler** `JsonHandler<Object, Object>`
- **reader** `Reader`
- **buffer** `char[]`
- **bufferOffset** `int`
- **index** `int`
- **fill** `int`
- **line** `int`
- **lineOffset** `int`
- **current** `int`
- **captureBuffer** `StringBuilder`
- **captureStart** `int`
- **nestingLevel** `int`

## Functions

### JsonParser

#### JsonParser
- **Intent:** The JsonParser class in Java is used to parse JSON data and provides a way to handle the parsed results through an instance of JsonHandler. It's typically not called directly by developers but rather used internally by more complex JSON processing libraries or frameworks that use it as part of their functionality.
- **Parameters:** JsonHandler<?, ?> handler
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### parse
- **Intent:** The 'parse' method in the JsonParser class is responsible for reading and parsing JSON data from a reader. It processes data character by character, identifying structure and extracting values, and constructs an object model that represents the data in memory. The method handles large data sets efficiently by using a buffer to store intermediate results and calls several helper methods such as 'max', 'min', 'parse', 'read', 'skipWhiteSpace', 'readValue', 'isEndOfText', and 'error' to manage different aspects of the parsing process.
- **Parameters:** String string
- **Returns:** void
- **Calls:** max, min, parse, read, skipWhiteSpace, readValue, isEndOfText, error
- **Variables:** bufferSize

#### parse
- **Intent:** The 'parse' method in the JsonParser class is responsible for reading and parsing JSON data from a reader. It processes data character by character, identifying structure and extracting values, and constructs an object model that represents the data in memory. The method handles large data sets efficiently by using a buffer to store intermediate results and calls several helper methods such as 'max', 'min', 'parse', 'read', 'skipWhiteSpace', 'readValue', 'isEndOfText', and 'error' to manage different aspects of the parsing process.
- **Parameters:** Reader reader
- **Returns:** void
- **Calls:** max, min, parse, read, skipWhiteSpace, readValue, isEndOfText, error
- **Variables:** None

#### parse
- **Intent:** The 'parse' method in the JsonParser class is responsible for reading and parsing JSON data from a reader. It processes data character by character, identifying structure and extracting values, and constructs an object model that represents the data in memory. The method handles large data sets efficiently by using a buffer to store intermediate results and calls several helper methods such as 'max', 'min', 'parse', 'read', 'skipWhiteSpace', 'readValue', 'isEndOfText', and 'error' to manage different aspects of the parsing process.
- **Parameters:** Reader reader, int buffersize
- **Returns:** void
- **Calls:** max, min, parse, read, skipWhiteSpace, readValue, isEndOfText, error
- **Variables:** None

#### readValue
- **Intent:** The readValue method in the JsonParser class is responsible for parsing a JSON object or array and populating its corresponding Java objects. It handles various data types such as strings, numbers, booleans, nulls, arrays, and objects, following the JSON syntax rules. This method ensures that the JSON structure is correctly decoded into its Java equivalents, facilitating the extraction of structured data from JSON files or APIs.
- **Parameters:** None
- **Returns:** void
- **Calls:** readNull, readTrue, readFalse, readString, readArray, readObject, readNumber, expected
- **Variables:** None

#### readArray
- **Intent:** The readArray method in the JsonParser class reads an array from a JSON file and converts it into a Java array. It handles different types of data within the array, such as numbers, strings, boolean values, and nested arrays. The method calls several other helper methods to parse the JSON data correctly, including handling whitespace, character parsing, and error management.
- **Parameters:** None
- **Returns:** void
- **Calls:** startArray, read, error, skipWhiteSpace, readChar, endArray, startArrayValue, readValue, endArrayValue, expected
- **Variables:** array

#### readObject
- **Intent:** The readObject method in the JsonParser class is used to deserialize a JSON object. It starts by calling the startObject method and then proceeds to read the key-value pairs using various methods like read, error, skipWhiteSpace, readChar, endObject, startObjectName, readName, endObjectName, expected, startObjectValue, and readValue. It also ends with the endObject method. The object variable is used to store the parsed JSON object, and there are several warnings related to potential circular call chains.
- **Parameters:** None
- **Returns:** void
- **Calls:** startObject, read, error, skipWhiteSpace, readChar, endObject, startObjectName, readName, endObjectName, expected, startObjectValue, readValue, endObjectValue
- **Variables:** object, name

#### readName
- **Intent:** The readName function in the JsonParser class is used to extract a name from a JSON object. It calls expected, which checks for the correct JSON name format. The method returns a string representing the extracted name, and it processes large JSON files efficiently by calling readStringInternal.
- **Parameters:** None
- **Returns:** String
- **Calls:** expected, readStringInternal
- **Variables:** None

#### readNull
- **Intent:** The readNull method in the JsonParser class reads a null value from the JSON data stream. It starts by calling the startNull method to indicate that a null value is coming next, then proceeds to call read, which parses the actual character representing the null value, followed by readRequiredChar, which checks that the expected null character is present in the stream, and finally ends with endNull.
- **Parameters:** None
- **Returns:** void
- **Calls:** startNull, read, readRequiredChar, endNull
- **Variables:** None

#### readTrue
- **Intent:** The readTrue function in the JsonParser class reads a boolean value from a JSON input stream and converts it to true if found. It is part of a larger parser designed to handle JSON data.
- **Parameters:** None
- **Returns:** void
- **Calls:** startBoolean, read, readRequiredChar, endBoolean
- **Variables:** None

#### readFalse
- **Intent:** The readFalse function in the JsonParser class is used to parse a boolean value as "false" from a JSON file. It calls other helper methods such as startBoolean, read, and readRequiredChar before and after parsing the boolean value, respectively. This function is crucial for correctly handling boolean data within JSON documents when using libraries like Jackson or Gson.
- **Parameters:** None
- **Returns:** void
- **Calls:** startBoolean, read, readRequiredChar, endBoolean
- **Variables:** None

#### readRequiredChar
- **Intent:** The method readRequiredChar in the class JsonParser is designed to ensure that it reads a specific character (ch) from the input data stream. It checks if the current character matches the required character and throws an exception if they do not match. The method also calls other helper methods like readChar and expected to handle different parsing scenarios such as unexpected characters or missing tokens.
- **Parameters:** char ch
- **Returns:** void
- **Calls:** readChar, expected
- **Variables:** None

#### readString
- **Intent:** The readString method in the JsonParser class is used to parse and extract a string from JSON data. It starts by calling startString() to indicate the beginning of a string, then reads characters until it encounters the closing double quote ("), at which point it calls endString() to mark the end of the string. The method internally processes the string using readStringInternal().
- **Parameters:** None
- **Returns:** void
- **Calls:** startString, endString, readStringInternal
- **Variables:** None

#### readStringInternal
- **Intent:** The readStringInternal method in the JsonParser class reads a string from the JSON file without performing any escaping. It does so by calling other helper methods like read, startCapture, pauseCapture, readEscape, and expected. The method maintains state using instance variables, including string, to build the resulting string. It handles cases where large files may be parsed efficiently, adhering to partially-documented coding practices.
- **Parameters:** None
- **Returns:** String
- **Calls:** read, startCapture, pauseCapture, readEscape, expected, endCapture
- **Variables:** string

#### readEscape
- **Intent:** The readEscape method in the JsonParser class reads escape sequences from a JSON file and converts them into their corresponding characters. It calls other methods like read, isHexDigit, and expected to validate the escaped characters and handle any unexpected characters in the JSON stream.
- **Parameters:** None
- **Returns:** void
- **Calls:** read, isHexDigit, expected
- **Variables:** hexChars, i

#### readNumber
- **Intent:** The readNumber function in the JsonParser class reads numbers from a JSON file by parsing digits, fractions, and exponents. It uses helper methods like startNumber, startCapture, readChar, readDigit, expected, readFraction, readExponent, and endNumber, along with variables like firstDigit.
- **Parameters:** None
- **Returns:** void
- **Calls:** startNumber, startCapture, readChar, readDigit, expected, readFraction, readExponent, endNumber, endCapture
- **Variables:** firstDigit

#### readFraction
- **Intent:** The readFraction method in the JsonParser class reads a fraction from a JSON source and returns a boolean indicating whether the entire fraction was successfully parsed. It calls other helper methods like readChar, readDigit, and expected to handle character and digit parsing, respectively.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** readChar, readDigit, expected
- **Variables:** None

#### readExponent
- **Intent:** The readExponent method in the JsonParser class determines whether a JSON number's exponent part is present and calls the necessary helper methods to parse it if so.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** readChar, readDigit, expected
- **Variables:** None

#### readChar
- **Intent:** The readChar function in the JsonParser class reads a single character from a JSON file.
- **Parameters:** char ch
- **Returns:** boolean
- **Calls:** read
- **Variables:** None

#### readDigit
- **Intent:** The readDigit method in the JsonParser class determines if the current character in a JSON string represents a digit. It uses helper methods like isDigit to check for digits and then reads the next characters as part of the tokenization process, ensuring that the data being parsed is correct according to JSON rules.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** isDigit, read
- **Variables:** None

#### skipWhiteSpace
- **Intent:** The skipWhiteSpace method in the JsonParser class is responsible for discarding any leading whitespace characters in a JSON input stream. It achieves this by iterating through the character array until it encounters a non-whitespace character, effectively skipping over all initial space characters before parsing the actual data. This method plays a crucial role in handling the formatting of JSON inputs, ensuring that only meaningful content is processed for further analysis or manipulation.
- **Parameters:** None
- **Returns:** void
- **Calls:** isWhiteSpace, read
- **Variables:** None

#### read
- **Intent:** The read method in the JsonParser class is responsible for parsing a JSON document and returning a void value. It performs recursive calls to other methods within the class, such as append, to handle nested elements of the JSON structure. The read method requires access to large files due to its recursion depth, but it is partially documented in terms of what it does. The importance of this method lies in its role in parsing and interpreting JSON data, and its calls to other methods ensure that the entire JSON structure is properly represented and processed by the system.
- **Parameters:** None
- **Returns:** void
- **Calls:** read
- **Variables:** None

#### startCapture
- **Intent:** The startCapture method in the JsonParser class is used to initiate a capture operation on a large file, which involves reading and parsing data from the file. It takes no parameters and returns void, indicating that it does not return any value. The code style of this function is partially-documented, meaning that some parts may be unclear or incomplete due to lack of documentation.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### pauseCapture
- **Intent:** The pauseCapture function in the JsonParser class stops the parsing process of a JSON file. It takes no arguments and returns nothing. The function is called after appending data to the parser, allowing it to pause until more data is available or the end of the JSON file is reached.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** end

#### endCapture
- **Intent:** The endCapture function in the JsonParser class captures and returns a substring from a predefined range of characters within the JSON data being parsed. It involves setting appropriate starting and ending positions, ensuring that all relevant data is included in the output string. This method is crucial for extracting specific sections of a JSON document for further processing or analysis.
- **Parameters:** None
- **Returns:** String
- **Calls:** toString
- **Variables:** start, end, captured

#### getLocation
- **Intent:** The getLocation function in the JsonParser class returns the location of a JSON token or event, providing information about its position within the JSON data.
- **Parameters:** None
- **Returns:** Location
- **Calls:** None
- **Variables:** offset, column

#### expected
- **Intent:** The expected method in the JsonParser class takes a string parameter and returns a ParseException. It calls methods like isEndOfText and error, which are crucial for parsing JSON. The file size is large, indicating that this method might be complex to understand and maintain, and it has been partially-documented, meaning there is limited documentation available about what the method does or how it should be used. This method is important because it plays a critical role in parsing JSON data, which many other functions depend on.
- **Parameters:** String expected
- **Returns:** ParseException
- **Calls:** isEndOfText, error
- **Variables:** None

#### error
- **Intent:** The error function in the JsonParser class throws a ParseException and calls getLocation() to provide more context about where the parsing error occurred.
- **Parameters:** String message
- **Returns:** ParseException
- **Calls:** getLocation
- **Variables:** None

#### isWhiteSpace
- **Intent:** The isWhiteSpace method in the JsonParser class checks if a character is considered whitespace in JSON format, which includes spaces, tabs, newlines, and carriage returns. This method helps in parsing JSON data by skipping unwanted characters that do not affect the structure of the data.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### isDigit
- **Intent:** The isDigit function in the JsonParser class checks if a character represents a digit. It returns a boolean value indicating whether the input character can be interpreted as a decimal digit.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### isHexDigit
- **Intent:** The isHexDigit method checks if a given character is a valid hexadecimal digit, which means it can be either a number from 0 to 9 or one of the letters A through F (case-insensitive). It's used in JSON parsing to determine whether characters are part of a valid hexadecimal number.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### isEndOfText
- **Intent:** The isEndOfText method in the JsonParser class determines whether it has reached the end of the JSON data being parsed, allowing for proper termination or further processing.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

## Internal Call Relationships
- `parse -> max`
- `parse -> min`
- `parse -> parse`
- `parse -> read`
- `parse -> skipWhiteSpace`
- `parse -> readValue`
- `parse -> isEndOfText`
- `parse -> error`
- `readValue -> readNull`
- `readValue -> readTrue`
- `readValue -> readFalse`
- `readValue -> readString`
- `readValue -> readArray`
- `readValue -> readObject`
- `readValue -> readNumber`
- `readValue -> expected`
- `readArray -> startArray`
- `readArray -> read`
- `readArray -> error`
- `readArray -> skipWhiteSpace`
- `readArray -> readChar`
- `readArray -> endArray`
- `readArray -> startArrayValue`
- `readArray -> readValue`
- `readArray -> endArrayValue`
- `readArray -> expected`
- `readObject -> startObject`
- `readObject -> read`
- `readObject -> error`
- `readObject -> skipWhiteSpace`
- `readObject -> readChar`
- `readObject -> endObject`
- `readObject -> startObjectName`
- `readObject -> readName`
- `readObject -> endObjectName`
- `readObject -> expected`
- `readObject -> startObjectValue`
- `readObject -> readValue`
- `readObject -> endObjectValue`
- `readName -> expected`
- `readName -> readStringInternal`
- `readNull -> startNull`
- `readNull -> read`
- `readNull -> readRequiredChar`
- `readNull -> endNull`
- `readTrue -> startBoolean`
- `readTrue -> read`
- `readTrue -> readRequiredChar`
- `readTrue -> endBoolean`
- `readFalse -> startBoolean`
- `readFalse -> read`
- `readFalse -> readRequiredChar`
- `readFalse -> endBoolean`
- `readRequiredChar -> readChar`
- `readRequiredChar -> expected`
- `readString -> startString`
- `readString -> endString`
- `readString -> readStringInternal`
- `readStringInternal -> read`
- `readStringInternal -> startCapture`
- `readStringInternal -> pauseCapture`
- `readStringInternal -> readEscape`
- `readStringInternal -> expected`
- `readStringInternal -> endCapture`
- `readEscape -> read`
- `readEscape -> isHexDigit`
- `readEscape -> expected`
- `readNumber -> startNumber`
- `readNumber -> startCapture`
- `readNumber -> readChar`
- `readNumber -> readDigit`
- `readNumber -> expected`
- `readNumber -> readFraction`
- `readNumber -> readExponent`
- `readNumber -> endNumber`
- `readNumber -> endCapture`
- `readFraction -> readChar`
- `readFraction -> readDigit`
- `readFraction -> expected`
- `readExponent -> readChar`
- `readExponent -> readDigit`
- `readExponent -> expected`
- `readChar -> read`
- `readDigit -> isDigit`
- `readDigit -> read`
- `skipWhiteSpace -> isWhiteSpace`
- `skipWhiteSpace -> read`
- `read -> read`
- `endCapture -> toString`
- `expected -> isEndOfText`
- `expected -> error`
- `error -> getLocation`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `JsonParser` — never called

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `read` — called by 12 function(s)
- `expected` — called by 10 function(s)
- `readChar` — called by 6 function(s)
- `error` — called by 4 function(s)
- `skipWhiteSpace` — called by 3 function(s)

## Recursive Functions
> These functions call themselves directly.

- `parse` — calls itself directly
- `read` — calls itself directly

## Circular Call Warnings
> These functions form mutual or chain circular call chains.

- `readValue → readArray`
- `readValue → readObject`

