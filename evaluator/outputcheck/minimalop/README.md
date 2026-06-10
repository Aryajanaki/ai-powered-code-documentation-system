# Json

This project contains benchmarking tests for various I/O operations in Java and JavaScript. It includes a Json class with methods like value, array, and object to handle JSON data.

## Tech Stack
- **Language:** Java, JavaScript
- static

## Architecture
BufferedReaderBenchmark.java measures the time taken to read data from a file using BufferedReader. BufferedStringWriterBenchmark.java measures the time taken to write data to a file using BufferedWriter. BufferedWriterBenchmark.java measures the time taken to write data to a file using BufferedWriter. CaliperResultsPreprocessor.java extracts benchmark names and simple names from JSON results files. CaliperResultsPreprocessorTest.java loads Caliper JSON and checks its structure. CaliperRunner.java executes Caliper benchmarks and collects results. CaliperRunnerTest.java tests various scenarios for Caliper execution. DoubleBufferingBenchmark.java measures the time taken to write data to a file using BufferedWriter. ExampleArrayListWithHash.java adds elements to an ArrayList with a hash-based index table. GsonRunner.java reads JSON from strings and files, writes JSON to files, and handles serialization. IntVsLongBenchmark.java measures the performance of converting integers to longs. JacksonRunner.java reads data from various sources, including files and byte arrays, and writes JSON. Json.java provides methods for reading, writing, and manipulating JSON values. JsonArray.java implements an array-like structure for JSON objects. JsonArrayTest.java tests various array-related functionalities of JsonArray. JsonHandler.java handles JSON object location and parsing. JsonLiteral.java represents literal JSON values such as strings, booleans, and numbers. JsonLiteralTest.java tests the behavior of JsonLiteral. JsonNumber.java provides methods for reading, writing, and manipulating JSON numbers. JsonNumberTest.java tests various number-related functionalities of JsonNumber. JsonObject.java represents a JSON object with methods for adding, accessing, and iterating over members. JsonObjectIterationBenchmark.java measures the performance of iterating over JSON object members. JsonObjectTest.java tests various object iteration functionalities of JsonObject. JsonOrgRunner.java reads JSON from strings and files, writes JSON to files, and handles serialization. JsonParser.java parses JSON data into a tree structure. JsonParserTest.java tests the parsing functionality of JsonParser. JsonRunner.java executes various JSON parsing scenarios. JsonRunnerFactory.java retrieves runners by name. JsonRunnerTest.java tests various JSON runner functionalities. JsonSmartRunner.java provides smart JSON parsing capabilities. JsonString.java represents a string with methods for writing, checking if it is a string, and converting to a string. JsonStringTest.java tests the behavior of JsonString. JsonValue.java provides methods for reading, writing, and manipulating JSON values. JsonValueTest.java tests various value-related functionalities of JsonValue. JsonWriter.java writes JSON data in different formats such as literal, number, string, array, and object. JsonWriterTest.java tests the writing functionality of JsonWriter. JsonTest.java contains constants for JSON literals and their corresponding values. ListVsHashLookupBenchmark.java measures the performance of list vs hash lookup operations. Location.java provides methods for getting location information from strings. MinimalJsonRunner.java reads and writes JSON data in a minimal format. MockingTest.java tests mocking capabilities for various classes. NullRunner.java reads and writes null values. ParseException.java represents exceptions related to parsing JSON data. ParseExceptionTest.java tests the behavior of ParseException. PrettyPrint.java provides methods for pretty-printing JSON data with indentation. PrettyPrintTest.java tests various pretty-printing functionalities. ReadWriteBenchmark.java measures the performance of reading and writing JSON data. ReadWriteMicroBenchmark.java measures the performance of reading and writing small JSON data. Resources.java provides methods for loading resources and obtaining resource streams. SimpleRunner.java reads and writes JSON data using various methods. TestUtil.java provides utility methods for testing scenarios. WriterConfig.java provides methods for creating writers for different formats. WritingBuffer.java manages a buffer for writing JSON data. WritingBufferTest.java tests the functionality of WritingBuffer. benchmarks.js provides an interface for defining and executing benchmarks The CaliperResultsPreprocessor_Test.java file contains the Caliperresultspreprocessor_Test class. The CaliperRunner_Test.java file contains the Caliperrunner_Test class. The JsonArray_Test.java file contains the Jsonarray_Test class. The JsonLiteral_Test.java file contains the Jsonliteral_Test class. The JsonNumber_Test.java file contains the Jsonnumber_Test class. The JsonObject_Test.java file contains the Jsonobject_Test class. The JsonParser_Test.java file contains the Jsonparser_Test class. The JsonRunner_Test.java file contains the Jsonrunner_Test class. The JsonString_Test.java file contains the Jsonstring_Test class. The JsonValue_Test.java file contains the Jsonvalue_Test class. The JsonWriter_Test.java file contains the Jsonwriter_Test class. The Json_Test.java file contains the Json_Test class. The Mocking_Test.java file contains the Mocking_Test class. The ParseException_Test.java file contains the Parseexception_Test class. The PrettyPrint_Test.java file contains the Prettyprint_Test class. The WritingBuffer_Test.java file contains the Writingbuffer_Test class.

## Project Structure
```
    BufferedReaderBenchmark.java
    BufferedStringWriterBenchmark.java
    BufferedWriterBenchmark.java
    DoubleBufferingBenchmark.java
    ExampleArrayListWithHash.java
    IntVsLongBenchmark.java
    JsonObjectIterationBenchmark.java
    ListVsHashLookupBenchmark.java
    ReadWriteBenchmark.java
    ReadWriteMicroBenchmark.java
    CaliperResultsPreprocessor.java
    CaliperRunner.java
    GsonRunner.java
    JacksonRunner.java
    JsonOrgRunner.java
    JsonRunner.java
    JsonRunnerFactory.java
    JsonSmartRunner.java
    MinimalJsonRunner.java
    NullRunner.java
    SimpleRunner.java
    Resources.java
    benchmarks.js
    CaliperResultsPreprocessor_Test.java
    CaliperRunner_Test.java
    JsonRunner_Test.java
    Json.java
    JsonArray.java
    JsonHandler.java
    JsonLiteral.java
    JsonNumber.java
    JsonObject.java
    JsonParser.java
    JsonString.java
    JsonValue.java
    JsonWriter.java
    Location.java
    ParseException.java
    PrettyPrint.java
    WriterConfig.java
    WritingBuffer.java
    JsonArray_Test.java
    JsonLiteral_Test.java
    JsonNumber_Test.java
    JsonObject_Test.java
    JsonParser_Test.java
    JsonString_Test.java
    JsonValue_Test.java
    JsonWriter_Test.java
    Json_Test.java
    ParseException_Test.java
    PrettyPrint_Test.java
    TestUtil.java
    WritingBuffer_Test.java
    Mocking_Test.java
```

## Running
_Mixed-language project — see individual module docs._

