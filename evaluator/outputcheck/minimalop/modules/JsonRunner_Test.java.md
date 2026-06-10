# JsonRunner_Test.java

**Path:** `JsonRunner_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import static org.junit.Assert.assertTrue;`
- `import static org.mockito.Mockito.never;`
- `import static org.mockito.Mockito.spy;`
- `import static org.mockito.Mockito.verify;`
- `import java.io.ByteArrayInputStream;`
- `import java.io.ByteArrayOutputStream;`
- `import java.io.InputStream;`
- `import java.io.Reader;`
- `import java.io.StringReader;`
- `import java.io.StringWriter;`
- `import java.util.Arrays;`
- `import java.util.List;`
- `import org.junit.Before;`
- `import org.junit.Test;`
- `import org.junit.runner.RunWith;`
- `import org.junit.runners.Parameterized;`
- `import org.junit.runners.Parameterized.Parameter;`
- `import org.junit.runners.Parameterized.Parameters;`
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonArray;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.JsonValue;`

## Member Variables

### JsonRunner_Test
- **json** `String`
- **jsonBytes** `byte[]`
- **minimalJsonModel** `JsonValue`
- **runner** `JsonRunner`
- **name** `String`

## Functions

### JsonRunner_Test

#### data
- **Intent:** The data method in the JsonRunner_Test class returns an iterable collection of objects, which are typically used for processing or displaying JSON data.
- **Parameters:** None
- **Returns:** Iterable<Object[]>
- **Calls:** asList
- **Variables:** None

#### setUp
- **Intent:** The setUp method in the JsonRunner_Test class initializes necessary resources for testing purposes by invoking methods such as findByName, readResource, and parse. It also handles file I/O operations and may involve fetching data from external sources using getBytes to ensure that the testing environment is fully prepared before executing test cases.
- **Parameters:** None
- **Returns:** void
- **Calls:** findByName, readResource, parse
- **Variables:** None

#### assertJsonCorrect
- **Intent:** The assertJsonCorrect method in the JsonRunner_Test class takes a byte array as input and checks if it represents a valid JSON object that is correct according to certain criteria. The method uses various assertions and methods provided by the library to ensure that the JSON data is parsed correctly, matches expected structures, and has no syntax errors.
- **Parameters:** String s
- **Returns:** void
- **Calls:** assertTrue, equalsIgnoreOrder, parse, assertJsonCorrect
- **Variables:** None

#### assertJsonCorrect
- **Intent:** The assertJsonCorrect method in the JsonRunner_Test class takes a byte array as input and checks if it represents a valid JSON object that is correct according to certain criteria. The method uses various assertions and methods provided by the library to ensure that the JSON data is parsed correctly, matches expected structures, and has no syntax errors.
- **Parameters:** byte[] ba
- **Returns:** void
- **Calls:** assertTrue, equalsIgnoreOrder, parse, assertJsonCorrect
- **Variables:** None

#### testReadWriteString
- **Intent:** The testReadWriteString method in the JsonRunner_Test class tests reading and writing JSON strings. It asserts that the correct string is produced when the writeToString method is called, and it also verifies that the JSON is correctly parsed and returned by the readFromString method.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeToString, readFromString, assertJsonCorrect
- **Variables:** result

#### testReadWriteByteArray
- **Intent:** The testReadWriteByteArray function tests writing and reading byte arrays to and from a JSON file using the writeToByteArray and readFromByteArray methods. It also asserts that the resulting JSON is correct using the assertJsonCorrect method. The file size is medium, and the code style is partially documented, making it suitable for entry point testing within a larger project.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeToByteArray, readFromByteArray, assertJsonCorrect
- **Variables:** result

#### testReadFromReader
- **Intent:** The testReadFromReader function in the JsonRunner_Test class reads a JSON string from a StringReader, converts it to a String, and asserts that the resulting JSON is correct. It does this by calling the readFromReader method, which takes a Reader as an argument, reads the JSON data into a byte array, decodes it back into a String, and then uses a JSON parsing library like Jackson or Gson to check if the parsed string matches a predefined expected output.
- **Parameters:** None
- **Returns:** void
- **Calls:** readFromReader, writeToString, assertJsonCorrect
- **Variables:** reader, readFromReader, result

#### testReadFromReader_doesNotCloseReader
- **Intent:** The method testReadFromReader_doesNotCloseReader in the JsonRunner_Test class tests whether reading from a reader does not close it. The test uses spy, readFromReader, and verify methods to ensure that the close() method of the reader is not called during the execution of the method.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, readFromReader, close, verify, never
- **Variables:** reader

#### testReadFromInputStream
- **Intent:** The testReadFromInputStream method in the JsonRunner_Test class checks if a JSON string can be correctly read from an input stream and then written back to a string. The method tests various scenarios, including different character encodings and handling different types of JSON data structures.
- **Parameters:** None
- **Returns:** void
- **Calls:** readFromInputStream, writeToString, assertJsonCorrect
- **Variables:** inputStream, readFromInputStream, result

#### testReadFromInputStream_doesNotCloseInputStream
- **Intent:** The testReadFromInputStream_doesNotCloseInputStream function in the JsonRunner_Test class tests that calling the readFromInputStream method does not close the input stream. The function uses a spy to mock the behavior of the input stream, and verifies that the close method was never called during the test execution.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, readFromInputStream, close, verify, never
- **Variables:** inputStream

#### testWriteToWriter
- **Intent:** The testWriteToWriter method in the JsonRunner_Test class is designed to test the functionality of writing a JSON string from a Model object into a Writer. It includes the expected calls to other methods such as readFromString, writeToWriter, and toString, ensuring that the conversion is accurate. The result is then asserted against a known, correct JSON string using the assertJsonCorrect method.
- **Parameters:** None
- **Returns:** void
- **Calls:** readFromString, writeToWriter, toString, assertJsonCorrect
- **Variables:** model, writer, result

#### testWriteToWriter_doesNotCloseWriter
- **Intent:** The method testWriteToWriter_doesNotCloseWriter tests that the JsonRunner_Test class's writeToWriter method does not attempt to close its writer. It uses Mockito spy and verify methods to check that the writer is never closed, demonstrating proper resource management in handling JSON data.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, readFromString, writeToWriter, close, verify, never
- **Variables:** writer, model

#### testWriteToWriter_doesNotFlushWriter
- **Intent:** The testWriteToWriter_doesNotFlushWriter function in the JsonRunner_Test class checks that when writing to a writer with writeToWriter, the writer does not flush its internal buffer. It uses Mockito's spy functionality to create a mock of the writer and verifies that the write method is called but that flush is never invoked.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, readFromString, writeToWriter, flush, verify, never
- **Variables:** writer, model

#### testWriteToOutputStream
- **Intent:** The testWriteToOutputStream method tests the functionality of writing JSON data to an output stream using the JsonRunner_Test class in a Java application. It calls several other methods within this context, including readFromString, writeToJsonOutputStream, assertJsonCorrect, and toByteArray. The method returns void and depends on the size of 8 KB for its input file.
- **Parameters:** None
- **Returns:** void
- **Calls:** readFromString, writeToOutputStream, assertJsonCorrect
- **Variables:** model, outputStream, result

#### testWriteToOutputStream_doesNotCloseOutputStream
- **Intent:** The testWriteToOutputStream_doesNotCloseOutputStream method in the JsonRunner_Test class verifies that a JSON object is correctly written to an output stream without being closed. This ensures that the JSON data remains accessible and can be safely used or processed further. The method uses spy, readFromString, writeToOutputStream, close, verify, and never methods to simulate different stages of the testing process, covering various aspects like setting up an output stream, serializing a model, writing it to the stream, closing it, and verifying the written data without any unintended consequences such as resource leaks.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, readFromString, writeToOutputStream, close, verify, never
- **Variables:** outputStream, model

#### testWriteToOutputStream_doesNotFlushOutputStream
- **Intent:** This function in the JsonRunner_Test class verifies that a JSON object written to an output stream using the writeToOutputStream method is not flushed immediately after the write operation. It uses Mockito to spy on the flush method of the outputStream, reads a JSON string from a file, writes it to the output stream using the JsonRunner.writeToOutputStream method, and then verifies that the flush method was never called, indicating that the JSON data was not written completely or flush immediately.
- **Parameters:** None
- **Returns:** void
- **Calls:** spy, readFromString, writeToOutputStream, flush, verify, never
- **Variables:** outputStream, model

#### equalsIgnoreOrder
- **Intent:** The equalsIgnoreOrder method in the JsonRunner_Test class checks if two JSON objects or values are equal in terms of their content and structure, ignoring the order of elements.
- **Parameters:** JsonValue value1, JsonValue value2
- **Returns:** boolean
- **Calls:** isObject, equalsIgnoreOrder, asObject, isArray, asArray, equals, size, get, names
- **Variables:** None

#### equalsIgnoreOrder
- **Intent:** The equalsIgnoreOrder method in the JsonRunner_Test class checks if two JSON objects or values are equal in terms of their content and structure, ignoring the order of elements.
- **Parameters:** JsonArray array1, JsonValue value2
- **Returns:** boolean
- **Calls:** isObject, equalsIgnoreOrder, asObject, isArray, asArray, equals, size, get, names
- **Variables:** array2, i

#### equalsIgnoreOrder
- **Intent:** The equalsIgnoreOrder method in the JsonRunner_Test class checks if two JSON objects or values are equal in terms of their content and structure, ignoring the order of elements.
- **Parameters:** JsonObject object1, JsonValue value2
- **Returns:** boolean
- **Calls:** isObject, equalsIgnoreOrder, asObject, isArray, asArray, equals, size, get, names
- **Variables:** object2, names1, names2, name

## Internal Call Relationships
- `data -> asList`
- `setUp -> findByName`
- `setUp -> readResource`
- `setUp -> parse`
- `assertJsonCorrect -> assertTrue`
- `assertJsonCorrect -> equalsIgnoreOrder`
- `assertJsonCorrect -> parse`
- `assertJsonCorrect -> assertJsonCorrect`
- `testReadWriteString -> writeToString`
- `testReadWriteString -> readFromString`
- `testReadWriteString -> assertJsonCorrect`
- `testReadWriteByteArray -> writeToByteArray`
- `testReadWriteByteArray -> readFromByteArray`
- `testReadWriteByteArray -> assertJsonCorrect`
- `testReadFromReader -> readFromReader`
- `testReadFromReader -> writeToString`
- `testReadFromReader -> assertJsonCorrect`
- `testReadFromReader_doesNotCloseReader -> spy`
- `testReadFromReader_doesNotCloseReader -> readFromReader`
- `testReadFromReader_doesNotCloseReader -> close`
- `testReadFromReader_doesNotCloseReader -> verify`
- `testReadFromReader_doesNotCloseReader -> never`
- `testReadFromInputStream -> readFromInputStream`
- `testReadFromInputStream -> writeToString`
- `testReadFromInputStream -> assertJsonCorrect`
- `testReadFromInputStream_doesNotCloseInputStream -> spy`
- `testReadFromInputStream_doesNotCloseInputStream -> readFromInputStream`
- `testReadFromInputStream_doesNotCloseInputStream -> close`
- `testReadFromInputStream_doesNotCloseInputStream -> verify`
- `testReadFromInputStream_doesNotCloseInputStream -> never`
- `testWriteToWriter -> readFromString`
- `testWriteToWriter -> writeToWriter`
- `testWriteToWriter -> toString`
- `testWriteToWriter -> assertJsonCorrect`
- `testWriteToWriter_doesNotCloseWriter -> spy`
- `testWriteToWriter_doesNotCloseWriter -> readFromString`
- `testWriteToWriter_doesNotCloseWriter -> writeToWriter`
- `testWriteToWriter_doesNotCloseWriter -> close`
- `testWriteToWriter_doesNotCloseWriter -> verify`
- `testWriteToWriter_doesNotCloseWriter -> never`
- `testWriteToWriter_doesNotFlushWriter -> spy`
- `testWriteToWriter_doesNotFlushWriter -> readFromString`
- `testWriteToWriter_doesNotFlushWriter -> writeToWriter`
- `testWriteToWriter_doesNotFlushWriter -> flush`
- `testWriteToWriter_doesNotFlushWriter -> verify`
- `testWriteToWriter_doesNotFlushWriter -> never`
- `testWriteToOutputStream -> readFromString`
- `testWriteToOutputStream -> writeToOutputStream`
- `testWriteToOutputStream -> assertJsonCorrect`
- `testWriteToOutputStream_doesNotCloseOutputStream -> spy`
- `testWriteToOutputStream_doesNotCloseOutputStream -> readFromString`
- `testWriteToOutputStream_doesNotCloseOutputStream -> writeToOutputStream`
- `testWriteToOutputStream_doesNotCloseOutputStream -> close`
- `testWriteToOutputStream_doesNotCloseOutputStream -> verify`
- `testWriteToOutputStream_doesNotCloseOutputStream -> never`
- `testWriteToOutputStream_doesNotFlushOutputStream -> spy`
- `testWriteToOutputStream_doesNotFlushOutputStream -> readFromString`
- `testWriteToOutputStream_doesNotFlushOutputStream -> writeToOutputStream`
- `testWriteToOutputStream_doesNotFlushOutputStream -> flush`
- `testWriteToOutputStream_doesNotFlushOutputStream -> verify`
- `testWriteToOutputStream_doesNotFlushOutputStream -> never`
- `equalsIgnoreOrder -> isObject`
- `equalsIgnoreOrder -> equalsIgnoreOrder`
- `equalsIgnoreOrder -> asObject`
- `equalsIgnoreOrder -> isArray`
- `equalsIgnoreOrder -> asArray`
- `equalsIgnoreOrder -> equals`
- `equalsIgnoreOrder -> size`
- `equalsIgnoreOrder -> get`
- `equalsIgnoreOrder -> names`

## Entry Points
> These functions are never called from anywhere in the project.

- `setUp`
- `testReadWriteString`
- `testReadWriteByteArray`
- `testReadFromReader`
- `testReadFromReader_doesNotCloseReader`
- `testReadFromInputStream`
- `testReadFromInputStream_doesNotCloseInputStream`
- `testWriteToWriter`
- `testWriteToWriter_doesNotCloseWriter`
- `testWriteToWriter_doesNotFlushWriter`
- `testWriteToOutputStream`
- `testWriteToOutputStream_doesNotCloseOutputStream`
- `testWriteToOutputStream_doesNotFlushOutputStream`

## Exported Functions
> Not called within this file but used by other files in the project.

- `data`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `assertJsonCorrect` — called by 7 function(s)
- `readFromString` — called by 7 function(s)
- `spy` — called by 6 function(s)
- `verify` — called by 6 function(s)
- `never` — called by 6 function(s)

## Recursive Functions
> These functions call themselves directly.

- `assertJsonCorrect` — calls itself directly
- `equalsIgnoreOrder` — calls itself directly

## Longest Execution Path
- `testReadWriteString → assertJsonCorrect → equalsIgnoreOrder → isObject`

