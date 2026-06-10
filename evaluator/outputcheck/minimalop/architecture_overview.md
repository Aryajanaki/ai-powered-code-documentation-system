# Architecture Overview

## Summary
measures the performance of reading from a file using a buffered reader. evaluates the speed of writing to a string buffer. investigates the efficiency of writing data through a buffered writer. processes Caliper results files by filtering out specific conditions and normalizing their contents. tests the correctness of the CaliperResultsPreprocessor class with various inputs to ensure it works as expected. orchestrates the execution of a suite of Caliper benchmarks, measuring performance metrics such as throughput and response time. validates the functionality of the CaliperRunner class by executing predefined test cases to ensure its accuracy. tests the impact of using double buffering on data processing operations in Java. demonstrates how to create an ArrayList that supports hashing for quick lookups, suitable for scenarios where speed is crucial. executes a suite of JSON parsing benchmarks using Google's Gson library. compares the performance of converting integers and longs between their string representations. evaluates the efficiency of JSON parsing in Java using Apache Jackson. provides basic functionality for creating and manipulating JSON objects, including adding members and values. allows for the creation and manipulation of JSON arrays containing multiple JSON objects or primitive data types. tests the capabilities of the JsonArray class by ensuring it can correctly parse and manipulate various JSON structures. processes JSON data by extracting specific information or performing custom transformations. represents a literal value in a JSON object, such as numbers, strings, or boolean values. validates the functionality of the JsonLiteral class by ensuring it can correctly parse and serialize different types of literals. handles numeric values within JSON objects, including integers, longs, floats, and doubles. tests the functionality of the JsonNumber class by verifying its ability to convert between string representations and numerical values. represents a JSON object, which contains key-value pairs where keys are strings and values can be any JSON type. measures the performance of iterating through JSON objects to access their elements. validates the correctness of the JsonObject class by ensuring it can handle various operations such as adding, removing, and checking for presence of members. executes a suite of JSON parsing benchmarks using the Jackson library from the Apache Commons Lang project. parses JSON data from a string or file into a JSON object or array structure. tests the functionality of the JsonParser class by verifying its ability to parse different types of JSON data and handle errors gracefully. executes a suite of JSON parsing benchmarks using the Jackson library from the Apache Commons Lang project. creates instances of JsonParser for parsing JSON data. validates the functionality of the JsonRunnerFactory class by ensuring it can correctly create JsonParser instances. implements a custom JSON parser that supports additional features such as handling JSON numbers with decimal points. represents a string value within a JSON object, which includes the value and its length. validates the functionality of the JsonString class by ensuring it can correctly parse and serialize different types of strings. provides a base class for representing values in a JSON object, such as numbers, strings, or boolean values. tests the functionality of the JsonValue class by verifying its ability to convert between string representations and numerical values. writes JSON data to a file or stream. validates the correctness of the JsonWriter class by ensuring it can correctly write different types of JSON data and handle errors gracefully. tests the functionality of the Json class by verifying its ability to parse, serialize, and manipulate JSON objects effectively. compares the performance of using a list versus a hash table for performing lookups on a dataset. represents geographical locations with latitude and longitude coordinates. executes a suite of JSON parsing benchmarks using the Gson library from the Google Code project. demonstrates how to use mocking frameworks to simulate dependencies during unit testing. executes a suite of null value tests to ensure that the application can handle null inputs gracefully. represents an exception thrown when parsing JSON data fails, typically due to incorrect syntax or missing data. validates the functionality of the ParseException class by ensuring it can correctly identify and handle parse errors. formats JSON data for better readability and usability. tests the correctness of the PrettyPrint class by verifying its ability to format JSON data in a readable manner. measures the performance of reading and writing data between different sources and destinations. evaluates the speed of reading and writing small amounts of data. contains resource files such as JSON templates and configuration settings for the application. executes a simple suite of test cases to demonstrate basic functionality of the application. provides utility methods for testing and validating different aspects of the application. defines configuration options for JSON writing, such as indentation level and output format. manages a buffer that is used during JSON writing to store data before it is written to a file or stream. tests the functionality of the WritingBuffer class by verifying its ability to handle data efficiently in large amounts. provides JavaScript benchmarking utilities for testing and measuring performance metrics in web applications The BufferedReaderBenchmark.java file contains the Bufferedreaderbenchmark class. The BufferedStringWriterBenchmark.java file contains the Bufferedstringwriterbenchmark class. The BufferedWriterBenchmark.java file contains the Bufferedwriterbenchmark class. The CaliperResultsPreprocessor_Test.java file contains the Caliperresultspreprocessor_Test class. The CaliperRunner_Test.java file contains the Caliperrunner_Test class. The DoubleBufferingBenchmark.java file contains the Doublebufferingbenchmark class. The ExampleArrayListWithHash.java file contains the Examplearraylistwithhash class. The GsonRunner.java file contains the Gsonrunner class. The IntVsLongBenchmark.java file contains the Intvslongbenchmark class. The JacksonRunner.java file contains the Jacksonrunner class. The JsonArray_Test.java file contains the Jsonarray_Test class. The JsonHandler.java file contains the Jsonhandler class. The JsonLiteral_Test.java file contains the Jsonliteral_Test class. The JsonNumber_Test.java file contains the Jsonnumber_Test class. The JsonObjectIterationBenchmark.java file contains the Jsonobjectiterationbenchmark class. The JsonObject_Test.java file contains the Jsonobject_Test class. The JsonOrgRunner.java file contains the Jsonorgrunner class. The JsonParser_Test.java file contains the Jsonparser_Test class. The JsonRunner_Test.java file contains the Jsonrunner_Test class. The JsonSmartRunner.java file contains the Jsonsmartrunner class. The JsonString_Test.java file contains the Jsonstring_Test class. The JsonValue_Test.java file contains the Jsonvalue_Test class. The JsonWriter_Test.java file contains the Jsonwriter_Test class. The Json_Test.java file contains the Json_Test class. The ListVsHashLookupBenchmark.java file contains the Listvshashlookupbenchmark class. The MinimalJsonRunner.java file contains the Minimaljsonrunner class. The Mocking_Test.java file contains the Mocking_Test class. The NullRunner.java file contains the Nullrunner class. The ParseException_Test.java file contains the Parseexception_Test class. The PrettyPrint_Test.java file contains the Prettyprint_Test class. The ReadWriteBenchmark.java file contains the Readwritebenchmark class. The ReadWriteMicroBenchmark.java file contains the Readwritemicrobenchmark class. The Resources.java file contains the Resources class. The SimpleRunner.java file contains the Simplerunner class. The TestUtil.java file contains the Testutil class. The WriterConfig.java file contains the Writerconfig class. The WritingBuffer_Test.java file contains the Writingbuffer_Test class.

## Component Responsibilities

### BufferedReaderBenchmark.java
- **Classes:** BufferedReaderBenchmark
- **Functions (4):** setUp, timeReader, timeBufferedReader, main
- **Fields:** runner, input, parser
- **Imports:** `import static com.eclipsesource.json.performancetest.resources.Resources.getResourceAsStream;`, `import java.io.BufferedReader;`, `import java.io.IOException;`, `import java.io.InputStream;`, `import java.io.InputStreamReader;`

### BufferedStringWriterBenchmark.java
- **Classes:** BufferedStringWriterBenchmark
- **Functions (4):** setUp, timeStringWriter, timeBufferedStringWriter, main
- **Fields:** buffer
- **Imports:** `import java.io.BufferedWriter;`, `import java.io.IOException;`, `import java.io.StringWriter;`, `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`, `import com.google.caliper.SimpleBenchmark;`

### BufferedWriterBenchmark.java
- **Classes:** BufferedWriterBenchmark
- **Functions (4):** setUp, timeWriter, timeBufferedWriter, main
- **Fields:** runner, json, model, input, parser
- **Imports:** `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`, `import java.io.BufferedWriter;`, `import java.io.ByteArrayOutputStream;`, `import java.io.IOException;`, `import java.io.OutputStreamWriter;`

### DoubleBufferingBenchmark.java
- **Classes:** DoubleBufferingBenchmark
- **Functions (5):** timePlainWriter, timeBufferedWriter, timeDoubleBufferedWriter, writeToWriter, main
- **Fields:** n
- **Imports:** `import java.io.BufferedWriter;`, `import java.io.ByteArrayOutputStream;`, `import java.io.IOException;`, `import java.io.OutputStreamWriter;`, `import java.io.Writer;`

### ExampleArrayListWithHash.java
- **Classes:** HashIndexTable, ExampleArrayListWithHash
- **Functions (7):** ExampleArrayListWithHash, add, indexOf, HashIndexTable, add, get, hashSlotFor
- **Fields:** hashTable, hashTable
- **Imports:** `import java.util.ArrayList;`

### IntVsLongBenchmark.java
- **Classes:** IntVsLongBenchmark
- **Functions (4):** timeValueOfInt, timeValueOfLong, checkValue, main
- **Imports:** `import java.io.IOException;`, `import com.eclipsesource.json.Json;`, `import com.eclipsesource.json.JsonValue;`, `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`, `import com.google.caliper.SimpleBenchmark;`

### JsonObjectIterationBenchmark.java
- **Classes:** JsonObjectIterationBenchmark
- **Functions (5):** setUp, timeIterateMembers, timeIterateNames, checkResult, main
- **Fields:** size, jsonObject
- **Imports:** `import java.io.IOException;`, `import com.eclipsesource.json.JsonObject;`, `import com.eclipsesource.json.JsonObject.Member;`, `import com.eclipsesource.json.JsonValue;`, `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`

### ListVsHashLookupBenchmark.java
- **Classes:** ListVsHashLookupBenchmark
- **Functions (13):** setUp, timeFillArrayList, timeFillArrayListWithHash32, timeFillArrayListWithHash64, timeFillArrayListWithHash128, timeFillHashMap, timeLookupArrayList, timeLookupArrayListWithHash32, timeLookupArrayListWithHash64, timeLookupArrayListWithHash128, timeLookupHashMap, checkIndex, main
- **Fields:** size, names, arrayList, hashedList32, hashedList64, hashedList128, hashMap
- **Imports:** `import java.io.IOException;`, `import java.util.ArrayList;`, `import java.util.HashMap;`, `import java.util.List;`, `import java.util.Map;`

### ReadWriteBenchmark.java
- **Classes:** ReadWriteBenchmark
- **Functions (12):** setUp, timeReadFromString, timeReadFromBytes, timeReadFromReader, timeReadFromStream, timeWriteToString, timeWriteToBytes, timeWriteToWriter, getOutputLength, timeWriteToStream, getOutputSize, main
- **Fields:** runner, json, jsonBytes, model, input, parser
- **Imports:** `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`, `import java.io.ByteArrayInputStream;`, `import java.io.ByteArrayOutputStream;`, `import java.io.IOException;`, `import java.io.InputStream;`

### ReadWriteMicroBenchmark.java
- **Classes:** ReadWriteMicroBenchmark
- **Functions (6):** setUp, timeReadFromString, timeReadFromByteArray, timeWriteToString, timeWriteToByteArray, main
- **Fields:** runner, json, jsonBytes, model, input, parser
- **Imports:** `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`, `import java.io.IOException;`, `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`, `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`, `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`

### CaliperResultsPreprocessor.java
- **Classes:** CaliperResultsPreprocessor
- **Functions (10):** CaliperResultsPreprocessor, getResults, transformResults, extractBenchmarkName, extractSimpleName, extractTimestamp, extractEnvironment, extractMeasurements, extractMeasurement, extractTimes
- **Fields:** results
- **Imports:** `import com.eclipsesource.json.Json;`, `import com.eclipsesource.json.JsonArray;`, `import com.eclipsesource.json.JsonObject;`, `import com.eclipsesource.json.JsonValue;`

### CaliperRunner.java
- **Classes:** CaliperRunner
- **Functions (14):** CaliperRunner, addParameterDefault, exec, getResultsFile, getName, createJsonFile, adjustArgs, copyHtmlResources, copyResource, safeRun, writeToFile, readFromFile, readContent, join
- **Fields:** benchmark, resultsFile
- **Imports:** `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`, `import java.io.BufferedReader;`, `import java.io.File;`, `import java.io.FileInputStream;`, `import java.io.FileOutputStream;`

### GsonRunner.java
- **Classes:** GsonRunner
- **Functions (5):** GsonRunner, readFromString, readFromReader, writeToString, writeToWriter
- **Fields:** gson
- **Imports:** `import java.io.Reader;`, `import java.io.Writer;`, `import java.util.Map;`, `import com.google.gson.Gson;`

### JacksonRunner.java
- **Classes:** JacksonRunner
- **Functions (9):** JacksonRunner, readFromString, readFromByteArray, readFromReader, readFromInputStream, writeToString, writeToByteArray, writeToWriter, writeToOutputStream
- **Fields:** mapper
- **Imports:** `import java.io.InputStream;`, `import java.io.OutputStream;`, `import java.io.Reader;`, `import java.io.Writer;`, `import com.fasterxml.jackson.core.JsonGenerator;`

### JsonOrgRunner.java
- **Classes:** JsonOrgRunner
- **Functions (4):** readFromString, readFromReader, writeToString, writeToWriter
- **Imports:** `import java.io.Reader;`, `import java.io.Writer;`, `import org.json.JSONException;`, `import org.json.JSONObject;`, `import org.json.JSONTokener;`

### JsonRunner.java
- **Classes:** JsonRunner, OutputStreamWrapper
- **Functions (12):** readFromString, readFromByteArray, readFromReader, readFromInputStream, writeToString, writeToByteArray, writeToWriter, writeToOutputStream, OutputStreamWrapper, write, write, write
- **Fields:** out
- **Imports:** `import java.io.BufferedWriter;`, `import java.io.IOException;`, `import java.io.InputStream;`, `import java.io.InputStreamReader;`, `import java.io.OutputStream;`

### JsonRunnerFactory.java
- **Classes:** JsonRunnerFactory
- **Functions (1):** findByName

### JsonSmartRunner.java
- **Classes:** JsonSmartRunner
- **Functions (6):** readFromString, readFromByteArray, readFromReader, readFromInputStream, writeToString, writeToWriter
- **Imports:** `import java.io.InputStream;`, `import java.io.Reader;`, `import java.io.Writer;`, `import net.minidev.json.JSONAware;`, `import net.minidev.json.JSONStreamAware;`

### MinimalJsonRunner.java
- **Classes:** MinimalJsonRunner
- **Functions (4):** readFromString, readFromReader, writeToString, writeToWriter
- **Imports:** `import java.io.IOException;`, `import java.io.Reader;`, `import java.io.Writer;`, `import com.eclipsesource.json.Json;`, `import com.eclipsesource.json.JsonValue;`

### NullRunner.java
- **Classes:** NullRunner
- **Functions (8):** readFromString, readFromByteArray, readFromReader, readFromInputStream, writeToString, writeToByteArray, writeToWriter, writeToOutputStream
- **Imports:** `import java.io.InputStream;`, `import java.io.OutputStream;`, `import java.io.Reader;`, `import java.io.Writer;`

### SimpleRunner.java
- **Classes:** SimpleRunner
- **Functions (4):** readFromString, readFromReader, writeToString, writeToWriter
- **Imports:** `import java.io.Reader;`, `import java.io.Writer;`, `import org.json.simple.JSONObject;`, `import org.json.simple.JSONValue;`

### Resources.java
- **Classes:** Resources
- **Functions (2):** readResource, getResourceAsStream
- **Imports:** `import java.io.BufferedReader;`, `import java.io.IOException;`, `import java.io.InputStream;`, `import java.io.InputStreamReader;`

### benchmarks.js
- **Functions (65):** benchmarks, mergeObjects, result, addEntry, unique, buffer, exists, createQuery, extractUrlParameters, params, parts, name, value, applyDefault, max0, min0, median0, view, parent, view, multiVars, view, table, th, tr, view, name, filteredMeasurements, subsection, view, view, table, data, tr, chart, chart, xAxis, chart, yAxis, chart, maxValue, chart, chart, groups, chart, chart, hasRows, hasGroups, svg, rows, groupHeight, barsHeight, padding, chart, legend, names, values, max, units, unitNames, tickLengths, scale, min, params, input

### CaliperResultsPreprocessor_Test.java
- **Classes:** CaliperResultsPreprocessor_Test
- **Functions (6):** loadCaliperJson, results_structure, name_isSimpleName, details_containsEnvironmentVariables, details_containsBenchmarkNameAndTime, measurements_structure
- **Fields:** caliperJson
- **Imports:** `import static java.util.Arrays.asList;`, `import static org.junit.Assert.assertEquals;`, `import static org.junit.Assert.assertFalse;`, `import static org.junit.Assert.assertTrue;`, `import java.io.IOException;`

### CaliperRunner_Test.java
- **Classes:** CaliperRunner_Test
- **Functions (3):** caliperArguments, caliperArguments_withParameters, caliperArguments_withOverriddenParameter
- **Imports:** `import static java.util.Arrays.asList;`, `import static org.junit.Assert.assertEquals;`, `import java.io.File;`, `import java.util.List;`, `import org.junit.Test;`

### JsonRunner_Test.java
- **Classes:** JsonRunner_Test
- **Functions (19):** data, setUp, assertJsonCorrect, assertJsonCorrect, testReadWriteString, testReadWriteByteArray, testReadFromReader, testReadFromReader_doesNotCloseReader, testReadFromInputStream, testReadFromInputStream_doesNotCloseInputStream, testWriteToWriter, testWriteToWriter_doesNotCloseWriter, testWriteToWriter_doesNotFlushWriter, testWriteToOutputStream, testWriteToOutputStream_doesNotCloseOutputStream, testWriteToOutputStream_doesNotFlushOutputStream, equalsIgnoreOrder, equalsIgnoreOrder, equalsIgnoreOrder
- **Fields:** json, jsonBytes, minimalJsonModel, runner, name
- **Imports:** `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`, `import static org.junit.Assert.assertTrue;`, `import static org.mockito.Mockito.never;`, `import static org.mockito.Mockito.spy;`, `import static org.mockito.Mockito.verify;`

### Json.java
- **Classes:** DefaultHandler, Json
- **Functions (29):** Json, value, value, value, value, value, value, array, array, array, array, array, array, array, object, parse, parse, cutOffPointZero, startArray, startObject, endNull, endBoolean, endString, endNumber, endArray, endObject, endArrayValue, endObjectValue, getValue
- **Fields:** value
- **Imports:** `import java.io.IOException;`, `import java.io.Reader;`

### JsonArray.java
- **Classes:** JsonArray
- **Functions (34):** JsonArray, JsonArray, JsonArray, readFrom, readFrom, unmodifiableArray, add, add, add, add, add, add, add, set, set, set, set, set, set, set, remove, size, isEmpty, get, values, iterator, hasNext, next, remove, write, isArray, asArray, hashCode, equals
- **Fields:** values
- **Imports:** `import java.io.IOException;`, `import java.io.Reader;`, `import java.util.ArrayList;`, `import java.util.Collections;`, `import java.util.Iterator;`

### JsonHandler.java
- **Classes:** JsonHandler
- **Functions (19):** getLocation, startNull, endNull, startBoolean, endBoolean, startString, endString, startNumber, endNumber, startArray, endArray, startArrayValue, endArrayValue, startObject, endObject, startObjectName, endObjectName, startObjectValue, endObjectValue
- **Fields:** parser

### JsonLiteral.java
- **Classes:** JsonLiteral
- **Functions (10):** JsonLiteral, write, toString, hashCode, isNull, isTrue, isFalse, isBoolean, asBoolean, equals
- **Fields:** value, isNull, isTrue, isFalse
- **Imports:** `import java.io.IOException;`

### JsonNumber.java
- **Classes:** JsonNumber
- **Functions (10):** JsonNumber, toString, write, isNumber, asInt, asLong, asFloat, asDouble, hashCode, equals
- **Fields:** string
- **Imports:** `import java.io.IOException;`

### JsonObject.java
- **Classes:** JsonObject, HashIndexTable, Member
- **Functions (56):** JsonObject, JsonObject, JsonObject, readFrom, readFrom, unmodifiableObject, add, add, add, add, add, add, add, set, set, set, set, set, set, set, remove, contains, merge, get, getInt, getLong, getFloat, getDouble, getBoolean, getString, size, isEmpty, names, iterator, hasNext, next, remove, write, isObject, asObject, hashCode, equals, indexOf, readObject, updateHashIndex, Member, getName, getValue, hashCode, equals, HashIndexTable, HashIndexTable, add, remove, get, hashSlotFor
- **Fields:** names, values, table, name, value
- **Imports:** `import java.io.IOException;`, `import java.io.ObjectInputStream;`, `import java.io.Reader;`, `import java.util.ArrayList;`, `import java.util.Collections;`

### JsonParser.java
- **Classes:** JsonParser
- **Functions (32):** JsonParser, parse, parse, parse, readValue, readArray, readObject, readName, readNull, readTrue, readFalse, readRequiredChar, readString, readStringInternal, readEscape, readNumber, readFraction, readExponent, readChar, readDigit, skipWhiteSpace, read, startCapture, pauseCapture, endCapture, getLocation, expected, error, isWhiteSpace, isDigit, isHexDigit, isEndOfText
- **Fields:** handler, reader, buffer, bufferOffset, index, fill, line, lineOffset
- **Imports:** `import java.io.IOException;`, `import java.io.Reader;`, `import java.io.StringReader;`

### JsonString.java
- **Classes:** JsonString
- **Functions (6):** JsonString, write, isString, asString, hashCode, equals
- **Fields:** string
- **Imports:** `import java.io.IOException;`

### JsonValue.java
- **Classes:** JsonValue
- **Functions (32):** JsonValue, readFrom, readFrom, valueOf, valueOf, valueOf, valueOf, valueOf, valueOf, isObject, isArray, isNumber, isString, isBoolean, isTrue, isFalse, isNull, asObject, asArray, asInt, asLong, asFloat, asDouble, asString, asBoolean, writeTo, writeTo, toString, toString, equals, hashCode, write
- **Imports:** `import java.io.IOException;`, `import java.io.Reader;`, `import java.io.Serializable;`, `import java.io.StringWriter;`, `import java.io.Writer;`

### JsonWriter.java
- **Classes:** JsonWriter
- **Functions (14):** JsonWriter, writeLiteral, writeNumber, writeString, writeArrayOpen, writeArrayClose, writeArraySeparator, writeObjectOpen, writeObjectClose, writeMemberName, writeMemberSeparator, writeObjectSeparator, writeJsonString, getReplacementChars
- **Fields:** writer
- **Imports:** `import java.io.IOException;`, `import java.io.Writer;`

### Location.java
- **Classes:** Location
- **Functions (4):** Location, toString, hashCode, equals
- **Fields:** offset, line, column

### ParseException.java
- **Classes:** ParseException
- **Functions (5):** ParseException, getLocation, getOffset, getLine, getColumn
- **Fields:** location

### PrettyPrint.java
- **Classes:** PrettyPrint, PrettyPrintWriter
- **Functions (14):** PrettyPrint, singleLine, indentWithSpaces, indentWithTabs, createWriter, PrettyPrintWriter, writeArrayOpen, writeArrayClose, writeArraySeparator, writeObjectOpen, writeObjectClose, writeMemberSeparator, writeObjectSeparator, writeNewLine
- **Fields:** indentChars, indentChars, indent
- **Imports:** `import java.io.IOException;`, `import java.io.Writer;`, `import java.util.Arrays;`

### WriterConfig.java
- **Classes:** WriterConfig
- **Functions (2):** createWriter, createWriter
- **Imports:** `import java.io.Writer;`

### WritingBuffer.java
- **Classes:** WritingBuffer
- **Functions (7):** WritingBuffer, WritingBuffer, write, write, write, flush, close
- **Fields:** writer, buffer
- **Imports:** `import java.io.IOException;`, `import java.io.Writer;`

### JsonArray_Test.java
- **Classes:** JsonArray_Test
- **Functions (87):** setUp, copyConstructor_failsWithNull, run, copyConstructor_hasSameValues, copyConstructor_worksOnSafeCopy, unmodifiableArray_hasSameValues, unmodifiableArray_reflectsChanges, unmodifiableArray_preventsModification, readFrom_reader, readFrom_string, readFrom_illegalJson, readFrom_wrongJsonType, isEmpty_isTrueAfterCreation, isEmpty_isFalseAfterAdd, size_isZeroAfterCreation, size_isOneAfterAdd, iterator_isEmptyAfterCreation, iterator_hasNextAfterAdd, iterator_doesNotAllowModification, iterator_detectsConcurrentModification, values_isEmptyAfterCreation, values_containsValueAfterAdd, values_reflectsChanges, values_preventsModification, get_returnsValue, get_failsWithInvalidIndex, add_int, add_int_enablesChaining, add_long, add_long_enablesChaining, add_float, add_float_enablesChaining, add_double, add_double_enablesChaining, add_boolean, add_boolean_enablesChaining, add_string, add_string_enablesChaining, add_string_toleratesNull, add_jsonNull, add_jsonArray, add_jsonObject, add_json_enablesChaining, add_json_failsWithNull, run, add_json_nestedArray, add_json_nestedArray_modifiedAfterAdd, add_json_nestedObject, add_json_nestedObject_modifiedAfterAdd, set_int, set_int_enablesChaining, set_long, set_long_enablesChaining, set_float, set_float_enablesChaining, set_double, set_double_enablesChaining, set_boolean, set_boolean_enablesChaining, set_string, set_string_enablesChaining, set_jsonNull, set_jsonArray, set_jsonObject, set_json_failsWithNull, run, set_json_failsWithInvalidIndex, set_json_enablesChaining, set_json_replacesDifferntArrayElements, remove_failsWithInvalidIndex, remove_removesElement, remove_keepsOtherElements, write_empty, write_withSingleValue, write_withMultipleValues, isArray, asArray, equals_trueForSameInstance, equals_trueForEqualArrays, equals_falseForDifferentArrays, equals_falseForNull, equals_falseForSubclass, hashCode_equalsForEqualArrays, hashCode_differsForDifferentArrays, canBeSerializedAndDeserialized, deserializedArrayCanBeAccessed, array
- **Fields:** array
- **Imports:** `import static com.eclipsesource.json.TestUtil.assertException;`, `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`, `import static org.junit.Assert.*;`, `import static org.mockito.Mockito.inOrder;`, `import static org.mockito.Mockito.mock;`

### JsonLiteral_Test.java
- **Classes:** JsonLiteral_Test
- **Functions (17):** isNull, isTrue, isFalse, isBoolean, NULL_write, TRUE_write, FALSE_write, NULL_toString, TRUE_toString, FALSE_toString, NULL_equals, TRUE_equals, FALSE_equals, NULL_isSerializable, TRUE_isSerializable, FALSE_isSerializable, sameAfterDeserialization
- **Imports:** `import static com.eclipsesource.json.Json.*;`, `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`, `import static org.junit.Assert.*;`, `import static org.mockito.Mockito.*;`, `import java.io.IOException;`

### JsonNumber_Test.java
- **Classes:** JsonNumber_Test
- **Functions (26):** setUp, constructor_failsWithNull, run, write, toString_returnsInputString, isNumber, asInt, asInt_failsWithExceedingValues, asInt_failsWithExponent, asInt_failsWithFractional, asLong, asLong_failsWithExceedingValues, asLong_failsWithExponent, asLong_failsWithFractional, asFloat, asFloat_returnsInfinityForExceedingValues, asDouble, asDouble_returnsInfinityForExceedingValues, equals_trueForSameInstance, equals_trueForEqualNumberStrings, equals_falseForDifferentNumberStrings, equals_falseForNull, equals_falseForSubclass, hashCode_equalsForEqualStrings, hashCode_differsForDifferentStrings, canBeSerializedAndDeserialized
- **Fields:** output, writer
- **Imports:** `import static com.eclipsesource.json.TestUtil.assertException;`, `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`, `import static org.junit.Assert.*;`, `import java.io.IOException;`, `import java.io.StringWriter;`

### JsonObject_Test.java
- **Classes:** JsonObject_Test
- **Functions (143):** setUp, copyConstructor_failsWithNull, run, copyConstructor_hasSameValues, copyConstructor_worksOnSafeCopy, unmodifiableObject_hasSameValues, unmodifiableObject_reflectsChanges, unmodifiableObject_preventsModification, readFrom_reader, readFrom_string, readFrom_illegalJson, readFrom_wrongJsonType, isEmpty_trueAfterCreation, isEmpty_falseAfterAdd, size_zeroAfterCreation, size_oneAfterAdd, keyRepetition_allowsMultipleEntries, keyRepetition_getsLastEntry, keyRepetition_equalityConsidersRepetitions, names_emptyAfterCreation, names_containsNameAfterAdd, names_reflectsChanges, names_preventsModification, iterator_isEmptyAfterCreation, iterator_hasNextAfterAdd, iterator_nextReturnsActualValue, iterator_nextProgressesToNextValue, iterator_nextFailsAtEnd, iterator_doesNotAllowModification, iterator_detectsConcurrentModification, get_failsWithNullName, run, get_returnsNullForNonExistingMember, get_returnsValueForName, get_returnsLastValueForName, get_int_returnsValueFromMember, get_int_returnsDefaultForMissingMember, get_long_returnsValueFromMember, get_long_returnsDefaultForMissingMember, get_float_returnsValueFromMember, get_float_returnsDefaultForMissingMember, get_double_returnsValueFromMember, get_double_returnsDefaultForMissingMember, get_boolean_returnsValueFromMember, get_boolean_returnsDefaultForMissingMember, get_string_returnsValueFromMember, get_string_returnsDefaultForMissingMember, add_failsWithNullName, run, add_int, add_int_enablesChaining, add_long, add_long_enablesChaining, add_float, add_float_enablesChaining, add_double, add_double_enablesChaining, add_boolean, add_boolean_enablesChaining, add_string, add_string_toleratesNull, add_string_enablesChaining, add_jsonNull, add_jsonArray, add_jsonObject, add_json_enablesChaining, add_json_failsWithNull, run, add_json_nestedArray, add_json_nestedArray_modifiedAfterAdd, add_json_nestedObject, add_json_nestedObject_modifiedAfterAdd, set_int, set_int_enablesChaining, set_long, set_long_enablesChaining, set_float, set_float_enablesChaining, set_double, set_double_enablesChaining, set_boolean, set_boolean_enablesChaining, set_string, set_string_enablesChaining, set_jsonNull, set_jsonArray, set_jsonObject, set_json_enablesChaining, set_addsElementIfMissing, set_modifiesElementIfExisting, set_modifiesLastElementIfMultipleExisting, remove_failsWithNullName, run, remove_removesMatchingMember, remove_removesOnlyMatchingMember, remove_removesOnlyLastMatchingMember, remove_removesOnlyLastMatchingMember_afterRemove, remove_doesNotModifyObjectWithoutMatchingMember, contains_findsAddedMembers, contains_doesNotFindAbsentMembers, contains_doesNotFindDeletedMembers, merge_failsWithNull, run, merge_appendsMembers, merge_replacesMembers, write_empty, write_withSingleValue, write_withMultipleValues, isObject, asObject, equals_trueForSameInstance, equals_trueForEqualObjects, equals_falseForDifferentObjects, equals_falseForNull, equals_falseForSubclass, hashCode_equalsForEqualObjects, hashCode_differsForDifferentObjects, indexOf_returnsNoIndexIfEmpty, indexOf_returnsIndexOfMember, indexOf_returnsIndexOfLastMember, indexOf_returnsIndexOfLastMember_afterRemove, indexOf_returnsUpdatedIndexAfterRemove, indexOf_returnsIndexOfLastMember_forBigObject, hashIndexTable_copyConstructor, hashIndexTable_add, hashIndexTable_add_overwritesPreviousValue, hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff, hashIndexTable_remove_deletesMapping, hashIndexTable_remove_deletesMapping_withIndexAbove127, hashIndexTable_remove_updatesSubsequentElements, hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127, hashIndexTable_remove_doesNotChangePrecedingElements, canBeSerializedAndDeserialized, deserializedObjectCanBeAccessed, member_returnsNameAndValue, member_equals_trueForSameInstance, member_equals_trueForEqualObjects, member_equals_falseForDifferingObjects, member_equals_falseForNull, member_equals_falseForSubclass, member_hashCode_equalsForEqualObjects, member_hashCode_differsForDifferingobjects, object
- **Fields:** object
- **Imports:** `import static com.eclipsesource.json.TestUtil.assertException;`, `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`, `import static org.junit.Assert.assertEquals;`, `import static org.junit.Assert.assertFalse;`, `import static org.junit.Assert.assertNotEquals;`

### JsonParser_Test.java
- **Classes:** JsonParser_Test, TestHandler
- **Functions (106):** setUp, constructor_rejectsNullHandler, parse_string_rejectsNull, parse_reader_rejectsNull, parse_reader_rejectsNegativeBufferSize, parse_string_rejectsEmpty, parse_reader_rejectsEmpty, run, parse_null, parse_true, parse_false, parse_string, parse_string_empty, parse_number, parse_number_negative, parse_number_negative_exponent, parse_array, parse_array_empty, parse_object, parse_object_empty, parse_stripsPadding, parse_ignoresAllWhiteSpace, parse_failsWithUnterminatedString, parse_lineAndColumn_onFirstLine, parse_lineAndColumn_afterLF, parse_lineAndColumn_afterCRLF, parse_lineAndColumn_afterCR, parse_handlesInputsThatExceedBufferSize, parse_handlesStringsThatExceedBufferSize, parse_handlesNumbersThatExceedBufferSize, parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize, run, parse_failsOnTooDeeplyNestedArray, run, parse_failsOnTooDeeplyNestedObject, run, parse_failsOnTooDeeplyNestedMixedObject, run, parse_doesNotFailWithManyArrays, parse_doesNotFailWithManyEmptyArrays, parse_doesNotFailWithManyObjects, parse_doesNotFailWithManyEmptyObjects, parse_canBeCalledTwice, arrays_empty, arrays_singleValue, arrays_multipleValues, arrays_withWhitespaces, arrays_nested, arrays_illegalSyntax, arrays_incomplete, objects_empty, objects_singleValue, objects_multipleValues, objects_whitespace, objects_nested, objects_illegalSyntax, objects_incomplete, strings_emptyString_isAccepted, strings_asciiCharacters_areAccepted, strings_nonAsciiCharacters_areAccepted, strings_controlCharacters_areRejected, strings_validEscapes_areAccepted, strings_escape_atStart, strings_escape_atEnd, strings_illegalEscapes_areRejected, strings_validUnicodeEscapes_areAccepted, strings_illegalUnicodeEscapes_areRejected, strings_incompleteStrings_areRejected, numbers_integer, numbers_minusZero, numbers_decimal, numbers_withExponent, numbers_withInvalidFormat, numbers_incomplete, null_complete, null_incomplete, null_withIllegalCharacter, true_complete, true_incomplete, true_withIllegalCharacter, false_complete, false_incomplete, false_withIllegalCharacter, assertParseException, run, join, startNull, endNull, startBoolean, endBoolean, startString, endString, startNumber, endNumber, startArray, endArray, startArrayValue, endArrayValue, startObject, endObject, startObjectName, endObjectName, startObjectValue, endObjectValue, record, getLog
- **Fields:** handler, parser, lastLocation
- **Imports:** `import static com.eclipsesource.json.Json.parse;`, `import static com.eclipsesource.json.TestUtil.assertException;`, `import static org.hamcrest.core.StringStartsWith.startsWith;`, `import static org.junit.Assert.*;`, `import java.io.IOException;`

### JsonString_Test.java
- **Classes:** JsonString_Test
- **Functions (15):** setUp, constructor_failsWithNull, run, write, write_escapesStrings, isString, asString, equals_trueForSameInstance, equals_trueForEqualStrings, equals_falseForDifferentStrings, equals_falseForNull, equals_falseForSubclass, hashCode_equalsForEqualStrings, hashCode_differsForDifferentStrings, canBeSerializedAndDeserialized
- **Fields:** stringWriter, jsonWriter
- **Imports:** `import static com.eclipsesource.json.TestUtil.assertException;`, `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`, `import static org.junit.Assert.*;`, `import java.io.IOException;`, `import java.io.StringWriter;`

### JsonValue_Test.java
- **Classes:** JsonValue_Test
- **Functions (36):** testConstantsAreLiterals, valueOf_int, valueOf_long, valueOf_float, valueOf_double, valueOf_boolean, valueOf_string, readFrom_string, readFrom_reader, readFrom_reader_doesNotCloseReader, writeTo, writeTo_failsWithNullWriter, run, writeTo_failsWithNullConfig, run, toString_failsWithNullConfig, run, writeTo_doesNotCloseWriter, asObject_failsOnIncompatibleType, run, asArray_failsOnIncompatibleType, run, asString_failsOnIncompatibleType, run, asInt_failsOnIncompatibleType, run, asLong_failsOnIncompatibleType, run, asFloat_failsOnIncompatibleType, run, asDouble_failsOnIncompatibleType, run, asBoolean_failsOnIncompatibleType, run, isXxx_returnsFalseForIncompatibleType, write
- **Imports:** `import static com.eclipsesource.json.TestUtil.assertException;`, `import static org.junit.Assert.*;`, `import static org.mockito.Mockito.*;`, `import java.io.IOException;`, `import java.io.Reader;`

### JsonWriter_Test.java
- **Classes:** JsonWriter_Test
- **Functions (21):** setUp, writeLiteral, writeNumber, writeString_empty, writeSting_escapesBackslashes, writeArrayParts, writeObjectParts, writeMemberName_empty, writeMemberName_escapesBackslashes, escapesQuotes, escapesEscapedQuotes, escapesNewLine, escapesWindowsNewLine, escapesTabs, escapesSpecialCharacters, escapesZeroCharacter, escapesEscapeCharacter, escapesControlCharacters, escapesFirstChar, escapesLastChar, string
- **Fields:** output, writer
- **Imports:** `import static org.junit.Assert.assertEquals;`, `import java.io.IOException;`, `import java.io.StringWriter;`, `import org.junit.Before;`, `import org.junit.Test;`

### Json_Test.java
- **Classes:** Json_Test
- **Functions (44):** literalConstants, value_int, value_long, value_float, value_float_cutsOffPointZero, value_float_failsWithInfinity, run, value_float_failsWithNaN, run, value_double, value_double_cutsOffPointZero, value_double_failsWithInfinity, run, value_double_failsWithNaN, run, value_boolean, value_string, value_string_toleratesNull, array, array_int, array_int_failsWithNull, run, array_long, array_long_failsWithNull, run, array_float, array_float_failsWithNull, run, array_double, array_double_failsWithNull, run, array_boolean, array_boolean_failsWithNull, run, array_string, array_string_failsWithNull, run, object, parse_string, parse_string_failsWithNull, run, parse_reader, parse_reader_failsWithNull, run
- **Imports:** `import static com.eclipsesource.json.TestUtil.assertException;`, `import static org.junit.Assert.*;`, `import java.io.IOException;`, `import java.io.Reader;`, `import java.io.StringReader;`

### ParseException_Test.java
- **Classes:** ParseException_Test
- **Functions (4):** setUp, location, position, message
- **Fields:** location
- **Imports:** `import static org.junit.Assert.assertEquals;`, `import static org.junit.Assert.assertSame;`, `import org.junit.Before;`, `import org.junit.Test;`

### PrettyPrint_Test.java
- **Classes:** PrettyPrint_Test
- **Functions (16):** setUp, testIndentWithSpaces_emptyArray, testIndentWithSpaces_emptyObject, testIndentWithSpaces_array, testIndentWithSpaces_nestedArray, testIndentWithSpaces_object, testIndentWithSpaces_nestedObject, testIndentWithSpaces_zero, testIndentWithSpaces_one, testIndentWithSpaces_failsWithNegativeValues, testIndentWithSpaces_createsIndependentInstances, testIndentWithTabs, testIndentWithTabs_createsIndependentInstances, testSingleLine_nestedArray, testSingleLine_nestedObject, testSingleLine_createsIndependentInstances
- **Fields:** output
- **Imports:** `import static com.eclipsesource.json.PrettyPrint.*;`, `import static java.util.Locale.US;`, `import static org.junit.Assert.*;`, `import static org.mockito.Mockito.mock;`, `import java.io.IOException;`

### TestUtil.java
- **Classes:** RunnableEx, TestUtil
- **Functions (11):** assertException, assertException, assertException, assertException, catchException, serializeAndDeserialize, serialize, deserialize, adapt, run, run
- **Imports:** `import static org.junit.Assert.assertEquals;`, `import static org.junit.Assert.assertNotNull;`, `import java.io.ByteArrayInputStream;`, `import java.io.ByteArrayOutputStream;`, `import java.io.IOException;`

### WritingBuffer_Test.java
- **Classes:** WritingBuffer_Test
- **Functions (15):** setUp, testFlushEmpty, testWriteChar, testWriteChar_fit, testWriteChar_exceeding, testWriteCharArray, testWriteCharArray_fit, testWriteCharArray_exceeding, testWriteCharArray_exceedingBuffer, testWriteString, testWriteString_fit, testWriteString_exceeding, testWriteString_exceedingBuffer, createString, createChars
- **Fields:** wrapped, writer
- **Imports:** `import static org.junit.Assert.assertEquals;`, `import java.io.IOException;`, `import java.io.StringWriter;`, `import java.util.Arrays;`, `import org.junit.Before;`

### Mocking_Test.java
- **Classes:** Mocking_Test
- **Functions (4):** mockValue, mockObject, mockArray, mockParseException
- **Imports:** `import static org.junit.Assert.assertNotNull;`, `import org.junit.Test;`, `import org.mockito.Mockito;`, `import com.eclipsesource.json.JsonArray;`, `import com.eclipsesource.json.JsonObject;`

## Data Flow (Cross-File Calls)

### BufferedReaderBenchmark.java
- `setUp -> findByName`
- `timeReader -> getResourceAsStream`
- `timeReader -> readFromReader`
- `timeReader -> close`
- `timeBufferedReader -> getResourceAsStream`
- `timeBufferedReader -> readFromReader`
- `timeBufferedReader -> close`
- `main -> addParameterDefault`
- `main -> exec`

### BufferedStringWriterBenchmark.java
- `timeStringWriter -> write`
- `timeBufferedStringWriter -> write`
- `timeBufferedStringWriter -> close`
- `main -> exec`

### BufferedWriterBenchmark.java
- `setUp -> readResource`
- `setUp -> findByName`
- `setUp -> readFromString`
- `timeWriter -> writeToWriter`
- `timeWriter -> close`
- `timeWriter -> size`
- `timeBufferedWriter -> writeToWriter`
- `timeBufferedWriter -> close`
- `timeBufferedWriter -> size`
- `main -> addParameterDefault`
- `main -> exec`

### CaliperResultsPreprocessor.java
- `transformResults -> add`
- `extractBenchmarkName -> get`
- `extractBenchmarkName -> asObject`
- `extractSimpleName -> asString`
- `extractSimpleName -> get`
- `extractSimpleName -> asObject`
- `extractSimpleName -> value`
- `extractTimestamp -> get`
- `extractTimestamp -> asObject`
- `extractEnvironment -> asObject`
- `extractEnvironment -> get`
- `extractEnvironment -> add`
- `extractMeasurements -> asArray`
- `extractMeasurements -> get`
- `extractMeasurements -> asObject`
- `extractMeasurements -> add`
- `extractMeasurement -> asObject`
- `extractMeasurement -> get`
- `extractMeasurement -> add`
- `extractMeasurement -> asArray`
- `extractTimes -> add`
- `extractTimes -> get`
- `extractTimes -> asObject`

### CaliperResultsPreprocessor_Test.java
- `loadCaliperJson -> asObject`
- `loadCaliperJson -> parse`
- `loadCaliperJson -> readResource`
- `results_structure -> getResults`
- `results_structure -> names`
- `results_structure -> isString`
- `results_structure -> get`
- `results_structure -> isObject`
- `results_structure -> isArray`
- `name_isSimpleName -> getResults`
- `name_isSimpleName -> asString`
- `name_isSimpleName -> get`
- `name_isSimpleName -> contains`
- `details_containsEnvironmentVariables -> getResults`
- `details_containsEnvironmentVariables -> contains`
- `details_containsEnvironmentVariables -> names`
- `details_containsEnvironmentVariables -> asObject`
- `details_containsEnvironmentVariables -> get`
- `details_containsBenchmarkNameAndTime -> getResults`
- `details_containsBenchmarkNameAndTime -> asString`
- `details_containsBenchmarkNameAndTime -> get`
- `details_containsBenchmarkNameAndTime -> asObject`
- `details_containsBenchmarkNameAndTime -> contains`
- `measurements_structure -> getResults`
- `measurements_structure -> isEmpty`
- `measurements_structure -> asArray`
- `measurements_structure -> get`
- `measurements_structure -> asObject`
- `measurements_structure -> names`
- `measurements_structure -> contains`
- `measurements_structure -> isNumber`

### CaliperRunner.java
- `getResultsFile -> exists`
- `createJsonFile -> asObject`
- `createJsonFile -> parse`
- `createJsonFile -> toString`
- `createJsonFile -> getResults`
- `adjustArgs -> add`
- `adjustArgs -> parse`
- `adjustArgs -> getValue`
- `copyResource -> exists`
- `copyResource -> readResource`
- `safeRun -> run`
- `writeToFile -> write`
- `writeToFile -> close`
- `readFromFile -> close`
- `readContent -> toString`
- `join -> toString`

### CaliperRunner_Test.java
- `caliperArguments -> adjustArgs`
- `caliperArguments -> getName`
- `caliperArguments_withParameters -> addParameterDefault`
- `caliperArguments_withParameters -> adjustArgs`
- `caliperArguments_withParameters -> getName`
- `caliperArguments_withOverriddenParameter -> addParameterDefault`
- `caliperArguments_withOverriddenParameter -> adjustArgs`
- `caliperArguments_withOverriddenParameter -> getName`

### DoubleBufferingBenchmark.java
- `timePlainWriter -> close`
- `timePlainWriter -> size`
- `timeBufferedWriter -> close`
- `timeBufferedWriter -> size`
- `timeDoubleBufferedWriter -> close`
- `timeDoubleBufferedWriter -> size`
- `writeToWriter -> write`
- `main -> addParameterDefault`
- `main -> exec`

### ExampleArrayListWithHash.java
- `add -> size`
- `indexOf -> equals`
- `hashSlotFor -> hashCode`

### IntVsLongBenchmark.java
- `timeValueOfInt -> value`
- `timeValueOfLong -> value`
- `main -> exec`

### Json.java
- `value -> toString`
- `array -> add`
- `endArrayValue -> add`
- `endObjectValue -> add`

### JsonArray.java
- `add -> value`
- `set -> value`
- `write -> writeArrayOpen`
- `write -> writeArraySeparator`
- `write -> writeArrayClose`

### JsonArray_Test.java
- `copyConstructor_failsWithNull -> assertException`
- `run -> add`
- `run -> set`
- `copyConstructor_hasSameValues -> add`
- `copyConstructor_hasSameValues -> values`
- `copyConstructor_worksOnSafeCopy -> add`
- `copyConstructor_worksOnSafeCopy -> isEmpty`
- `unmodifiableArray_hasSameValues -> add`
- `unmodifiableArray_hasSameValues -> unmodifiableArray`
- `unmodifiableArray_hasSameValues -> values`
- `unmodifiableArray_reflectsChanges -> unmodifiableArray`
- `unmodifiableArray_reflectsChanges -> add`
- `unmodifiableArray_reflectsChanges -> values`
- `unmodifiableArray_preventsModification -> unmodifiableArray`
- `unmodifiableArray_preventsModification -> add`
- `readFrom_reader -> readFrom`
- `readFrom_reader -> add`
- `readFrom_string -> readFrom`
- `readFrom_string -> add`
- `readFrom_illegalJson -> readFrom`
- `readFrom_wrongJsonType -> readFrom`
- `isEmpty_isTrueAfterCreation -> isEmpty`
- `isEmpty_isFalseAfterAdd -> add`
- `isEmpty_isFalseAfterAdd -> isEmpty`
- `size_isZeroAfterCreation -> size`
- `size_isOneAfterAdd -> add`
- `size_isOneAfterAdd -> size`
- `iterator_isEmptyAfterCreation -> hasNext`
- `iterator_isEmptyAfterCreation -> iterator`
- `iterator_hasNextAfterAdd -> add`
- `iterator_hasNextAfterAdd -> iterator`
- `iterator_hasNextAfterAdd -> hasNext`
- `iterator_hasNextAfterAdd -> next`
- `iterator_doesNotAllowModification -> add`
- `iterator_doesNotAllowModification -> iterator`
- `iterator_doesNotAllowModification -> next`
- `iterator_doesNotAllowModification -> remove`
- `iterator_detectsConcurrentModification -> iterator`
- `iterator_detectsConcurrentModification -> add`
- `iterator_detectsConcurrentModification -> next`
- `values_isEmptyAfterCreation -> isEmpty`
- `values_isEmptyAfterCreation -> values`
- `values_containsValueAfterAdd -> add`
- `values_containsValueAfterAdd -> size`
- `values_containsValueAfterAdd -> values`
- `values_containsValueAfterAdd -> get`
- `values_reflectsChanges -> values`
- `values_reflectsChanges -> add`
- `values_preventsModification -> values`
- `values_preventsModification -> add`
- `get_returnsValue -> add`
- `get_returnsValue -> get`
- `get_returnsValue -> value`
- `get_failsWithInvalidIndex -> get`
- `add_int -> add`
- `add_int -> toString`
- `add_int_enablesChaining -> add`
- `add_long -> add`
- `add_long -> toString`
- `add_long_enablesChaining -> add`
- `add_float -> add`
- `add_float -> toString`
- `add_float_enablesChaining -> add`
- `add_double -> add`
- `add_double -> toString`
- `add_double_enablesChaining -> add`
- `add_boolean -> add`
- `add_boolean -> toString`
- `add_boolean_enablesChaining -> add`
- `add_string -> add`
- `add_string -> toString`
- `add_string_enablesChaining -> add`
- `add_string_toleratesNull -> add`
- `add_string_toleratesNull -> toString`
- `add_jsonNull -> add`
- `add_jsonNull -> toString`
- `add_jsonArray -> add`
- `add_jsonArray -> toString`
- `add_jsonObject -> add`
- `add_jsonObject -> toString`
- `add_json_enablesChaining -> add`
- `add_json_failsWithNull -> assertException`
- `add_json_nestedArray -> add`
- `add_json_nestedArray -> toString`
- `add_json_nestedArray_modifiedAfterAdd -> add`
- `add_json_nestedArray_modifiedAfterAdd -> toString`
- `add_json_nestedObject -> add`
- `add_json_nestedObject -> toString`
- `add_json_nestedObject_modifiedAfterAdd -> add`
- `add_json_nestedObject_modifiedAfterAdd -> toString`
- `set_int -> add`
- `set_int -> set`
- `set_int -> toString`
- `set_int_enablesChaining -> add`
- `set_int_enablesChaining -> set`
- `set_long -> add`
- `set_long -> set`
- `set_long -> toString`
- `set_long_enablesChaining -> add`
- `set_long_enablesChaining -> set`
- `set_float -> add`
- `set_float -> set`
- `set_float -> toString`
- `set_float_enablesChaining -> add`
- `set_float_enablesChaining -> set`
- `set_double -> add`
- `set_double -> set`
- `set_double -> toString`
- `set_double_enablesChaining -> add`
- `set_double_enablesChaining -> set`
- `set_boolean -> add`
- `set_boolean -> set`
- `set_boolean -> toString`
- `set_boolean_enablesChaining -> add`
- `set_boolean_enablesChaining -> set`
- `set_string -> add`
- `set_string -> set`
- `set_string -> toString`
- `set_string_enablesChaining -> add`
- `set_string_enablesChaining -> set`
- `set_jsonNull -> add`
- `set_jsonNull -> set`
- `set_jsonNull -> toString`
- `set_jsonArray -> add`
- `set_jsonArray -> set`
- `set_jsonArray -> toString`
- `set_jsonObject -> add`
- `set_jsonObject -> set`
- `set_jsonObject -> toString`
- `set_json_failsWithNull -> add`
- `set_json_failsWithNull -> assertException`
- `set_json_failsWithInvalidIndex -> set`
- `set_json_enablesChaining -> add`
- `set_json_enablesChaining -> set`
- `set_json_replacesDifferntArrayElements -> add`
- `set_json_replacesDifferntArrayElements -> set`
- `set_json_replacesDifferntArrayElements -> toString`
- `remove_failsWithInvalidIndex -> remove`
- `remove_removesElement -> add`
- `remove_removesElement -> remove`
- `remove_removesElement -> toString`
- `remove_keepsOtherElements -> add`
- `remove_keepsOtherElements -> remove`
- `remove_keepsOtherElements -> toString`
- `write_empty -> write`
- `write_empty -> writeArrayOpen`
- `write_empty -> writeArrayClose`
- `write_withSingleValue -> add`
- `write_withSingleValue -> write`
- `write_withSingleValue -> writeArrayOpen`
- `write_withSingleValue -> writeNumber`
- `write_withSingleValue -> writeArrayClose`
- `write_withMultipleValues -> add`
- `write_withMultipleValues -> write`
- `write_withMultipleValues -> writeArrayOpen`
- `write_withMultipleValues -> writeNumber`
- `write_withMultipleValues -> writeArraySeparator`
- `write_withMultipleValues -> writeString`
- `write_withMultipleValues -> writeLiteral`
- `write_withMultipleValues -> writeArrayClose`
- `equals_trueForSameInstance -> equals`
- `equals_trueForEqualArrays -> equals`
- `equals_falseForDifferentArrays -> equals`
- `equals_falseForNull -> equals`
- `equals_falseForSubclass -> equals`
- `hashCode_equalsForEqualArrays -> hashCode`
- `hashCode_differsForDifferentArrays -> hashCode`
- `canBeSerializedAndDeserialized -> add`
- `canBeSerializedAndDeserialized -> serializeAndDeserialize`
- `deserializedArrayCanBeAccessed -> add`
- `deserializedArrayCanBeAccessed -> serializeAndDeserialize`
- `deserializedArrayCanBeAccessed -> asInt`
- `deserializedArrayCanBeAccessed -> get`
- `array -> add`

### JsonLiteral.java
- `write -> writeLiteral`

### JsonLiteral_Test.java
- `NULL_write -> write`
- `NULL_write -> writeLiteral`
- `TRUE_write -> write`
- `TRUE_write -> writeLiteral`
- `FALSE_write -> write`
- `FALSE_write -> writeLiteral`
- `NULL_toString -> toString`
- `TRUE_toString -> toString`
- `FALSE_toString -> toString`
- `NULL_equals -> equals`
- `NULL_equals -> value`
- `TRUE_equals -> equals`
- `TRUE_equals -> value`
- `FALSE_equals -> equals`
- `FALSE_equals -> value`
- `NULL_isSerializable -> serializeAndDeserialize`
- `TRUE_isSerializable -> serializeAndDeserialize`
- `FALSE_isSerializable -> serializeAndDeserialize`
- `sameAfterDeserialization -> add`
- `sameAfterDeserialization -> serializeAndDeserialize`
- `sameAfterDeserialization -> get`

### JsonNumber.java
- `write -> writeNumber`

### JsonNumber_Test.java
- `constructor_failsWithNull -> assertException`
- `write -> toString`
- `toString_returnsInputString -> toString`
- `equals_trueForSameInstance -> equals`
- `equals_trueForEqualNumberStrings -> equals`
- `equals_falseForDifferentNumberStrings -> equals`
- `equals_falseForNull -> equals`
- `equals_falseForSubclass -> equals`
- `hashCode_equalsForEqualStrings -> hashCode`
- `hashCode_differsForDifferentStrings -> hashCode`
- `canBeSerializedAndDeserialized -> serializeAndDeserialize`

### JsonObject.java
- `add -> value`
- `set -> value`
- `getInt -> asInt`
- `getLong -> asLong`
- `getFloat -> asFloat`
- `getDouble -> asDouble`
- `getBoolean -> asBoolean`
- `getString -> asString`
- `write -> writeObjectOpen`
- `write -> writeMemberName`
- `write -> writeMemberSeparator`
- `write -> writeObjectSeparator`
- `write -> writeObjectClose`

### JsonObjectIterationBenchmark.java
- `setUp -> add`
- `timeIterateMembers -> getName`
- `timeIterateMembers -> getValue`
- `timeIterateNames -> names`
- `timeIterateNames -> get`
- `main -> addParameterDefault`
- `main -> exec`

### JsonObject_Test.java
- `copyConstructor_failsWithNull -> assertException`
- `run -> get`
- `run -> add`
- `run -> remove`
- `run -> merge`
- `copyConstructor_hasSameValues -> add`
- `copyConstructor_hasSameValues -> names`
- `copyConstructor_hasSameValues -> get`
- `copyConstructor_worksOnSafeCopy -> add`
- `copyConstructor_worksOnSafeCopy -> isEmpty`
- `unmodifiableObject_hasSameValues -> add`
- `unmodifiableObject_hasSameValues -> unmodifiableObject`
- `unmodifiableObject_hasSameValues -> names`
- `unmodifiableObject_hasSameValues -> get`
- `unmodifiableObject_reflectsChanges -> unmodifiableObject`
- `unmodifiableObject_reflectsChanges -> add`
- `unmodifiableObject_reflectsChanges -> names`
- `unmodifiableObject_reflectsChanges -> get`
- `unmodifiableObject_preventsModification -> unmodifiableObject`
- `unmodifiableObject_preventsModification -> add`
- `readFrom_reader -> readFrom`
- `readFrom_reader -> add`
- `readFrom_string -> readFrom`
- `readFrom_string -> add`
- `readFrom_illegalJson -> readFrom`
- `readFrom_wrongJsonType -> readFrom`
- `isEmpty_trueAfterCreation -> isEmpty`
- `isEmpty_falseAfterAdd -> add`
- `isEmpty_falseAfterAdd -> isEmpty`
- `size_zeroAfterCreation -> size`
- `size_oneAfterAdd -> add`
- `size_oneAfterAdd -> size`
- `keyRepetition_allowsMultipleEntries -> add`
- `keyRepetition_allowsMultipleEntries -> size`
- `keyRepetition_getsLastEntry -> add`
- `keyRepetition_getsLastEntry -> getString`
- `keyRepetition_equalityConsidersRepetitions -> add`
- `names_emptyAfterCreation -> isEmpty`
- `names_emptyAfterCreation -> names`
- `names_containsNameAfterAdd -> add`
- `names_containsNameAfterAdd -> names`
- `names_containsNameAfterAdd -> size`
- `names_containsNameAfterAdd -> get`
- `names_reflectsChanges -> names`
- `names_reflectsChanges -> add`
- `names_reflectsChanges -> size`
- `names_reflectsChanges -> get`
- `names_preventsModification -> names`
- `names_preventsModification -> add`
- `iterator_isEmptyAfterCreation -> hasNext`
- `iterator_isEmptyAfterCreation -> iterator`
- `iterator_hasNextAfterAdd -> add`
- `iterator_hasNextAfterAdd -> iterator`
- `iterator_hasNextAfterAdd -> hasNext`
- `iterator_nextReturnsActualValue -> add`
- `iterator_nextReturnsActualValue -> iterator`
- `iterator_nextReturnsActualValue -> next`
- `iterator_nextProgressesToNextValue -> add`
- `iterator_nextProgressesToNextValue -> iterator`
- `iterator_nextProgressesToNextValue -> next`
- `iterator_nextProgressesToNextValue -> hasNext`
- `iterator_nextFailsAtEnd -> iterator`
- `iterator_nextFailsAtEnd -> next`
- `iterator_doesNotAllowModification -> add`
- `iterator_doesNotAllowModification -> iterator`
- `iterator_doesNotAllowModification -> next`
- `iterator_doesNotAllowModification -> remove`
- `iterator_detectsConcurrentModification -> iterator`
- `iterator_detectsConcurrentModification -> add`
- `iterator_detectsConcurrentModification -> next`
- `get_failsWithNullName -> assertException`
- `get_returnsNullForNonExistingMember -> get`
- `get_returnsValueForName -> add`
- `get_returnsValueForName -> get`
- `get_returnsLastValueForName -> add`
- `get_returnsLastValueForName -> get`
- `get_int_returnsValueFromMember -> add`
- `get_int_returnsValueFromMember -> getInt`
- `get_int_returnsDefaultForMissingMember -> getInt`
- `get_long_returnsValueFromMember -> add`
- `get_long_returnsValueFromMember -> getLong`
- `get_long_returnsDefaultForMissingMember -> getLong`
- `get_float_returnsValueFromMember -> add`
- `get_float_returnsValueFromMember -> getFloat`
- `get_float_returnsDefaultForMissingMember -> getFloat`
- `get_double_returnsValueFromMember -> add`
- `get_double_returnsValueFromMember -> getDouble`
- `get_double_returnsDefaultForMissingMember -> getDouble`
- `get_boolean_returnsValueFromMember -> add`
- `get_boolean_returnsValueFromMember -> getBoolean`
- `get_boolean_returnsDefaultForMissingMember -> getBoolean`
- `get_string_returnsValueFromMember -> add`
- `get_string_returnsValueFromMember -> getString`
- `get_string_returnsDefaultForMissingMember -> getString`
- `add_failsWithNullName -> assertException`
- `add_int -> add`
- `add_int -> toString`
- `add_int_enablesChaining -> add`
- `add_long -> add`
- `add_long -> toString`
- `add_long_enablesChaining -> add`
- `add_float -> add`
- `add_float -> toString`
- `add_float_enablesChaining -> add`
- `add_double -> add`
- `add_double -> toString`
- `add_double_enablesChaining -> add`
- `add_boolean -> add`
- `add_boolean -> toString`
- `add_boolean_enablesChaining -> add`
- `add_string -> add`
- `add_string -> toString`
- `add_string_toleratesNull -> add`
- `add_string_toleratesNull -> toString`
- `add_string_enablesChaining -> add`
- `add_jsonNull -> add`
- `add_jsonNull -> toString`
- `add_jsonArray -> add`
- `add_jsonArray -> toString`
- `add_jsonObject -> add`
- `add_jsonObject -> toString`
- `add_json_enablesChaining -> add`
- `add_json_failsWithNull -> assertException`
- `add_json_nestedArray -> add`
- `add_json_nestedArray -> toString`
- `add_json_nestedArray_modifiedAfterAdd -> add`
- `add_json_nestedArray_modifiedAfterAdd -> toString`
- `add_json_nestedObject -> add`
- `add_json_nestedObject -> toString`
- `add_json_nestedObject_modifiedAfterAdd -> add`
- `add_json_nestedObject_modifiedAfterAdd -> toString`
- `set_int -> set`
- `set_int -> toString`
- `set_int_enablesChaining -> set`
- `set_long -> set`
- `set_long -> toString`
- `set_long_enablesChaining -> set`
- `set_float -> set`
- `set_float -> toString`
- `set_float_enablesChaining -> set`
- `set_double -> set`
- `set_double -> toString`
- `set_double_enablesChaining -> set`
- `set_boolean -> set`
- `set_boolean -> toString`
- `set_boolean_enablesChaining -> set`
- `set_string -> set`
- `set_string -> toString`
- `set_string_enablesChaining -> set`
- `set_jsonNull -> set`
- `set_jsonNull -> toString`
- `set_jsonArray -> set`
- `set_jsonArray -> toString`
- `set_jsonObject -> set`
- `set_jsonObject -> toString`
- `set_json_enablesChaining -> set`
- `set_addsElementIfMissing -> set`
- `set_addsElementIfMissing -> toString`
- `set_modifiesElementIfExisting -> add`
- `set_modifiesElementIfExisting -> set`
- `set_modifiesElementIfExisting -> toString`
- `set_modifiesLastElementIfMultipleExisting -> add`
- `set_modifiesLastElementIfMultipleExisting -> set`
- `set_modifiesLastElementIfMultipleExisting -> toString`
- `remove_failsWithNullName -> assertException`
- `remove_removesMatchingMember -> add`
- `remove_removesMatchingMember -> remove`
- `remove_removesMatchingMember -> toString`
- `remove_removesOnlyMatchingMember -> add`
- `remove_removesOnlyMatchingMember -> remove`
- `remove_removesOnlyMatchingMember -> toString`
- `remove_removesOnlyLastMatchingMember -> add`
- `remove_removesOnlyLastMatchingMember -> remove`
- `remove_removesOnlyLastMatchingMember -> toString`
- `remove_removesOnlyLastMatchingMember_afterRemove -> add`
- `remove_removesOnlyLastMatchingMember_afterRemove -> remove`
- `remove_removesOnlyLastMatchingMember_afterRemove -> toString`
- `remove_doesNotModifyObjectWithoutMatchingMember -> add`
- `remove_doesNotModifyObjectWithoutMatchingMember -> remove`
- `remove_doesNotModifyObjectWithoutMatchingMember -> toString`
- `contains_findsAddedMembers -> add`
- `contains_findsAddedMembers -> contains`
- `contains_doesNotFindAbsentMembers -> contains`
- `contains_doesNotFindDeletedMembers -> add`
- `contains_doesNotFindDeletedMembers -> remove`
- `contains_doesNotFindDeletedMembers -> contains`
- `merge_failsWithNull -> assertException`
- `merge_appendsMembers -> add`
- `merge_appendsMembers -> merge`
- `merge_replacesMembers -> add`
- `merge_replacesMembers -> merge`
- `write_empty -> write`
- `write_empty -> writeObjectOpen`
- `write_empty -> writeObjectClose`
- `write_withSingleValue -> add`
- `write_withSingleValue -> write`
- `write_withSingleValue -> writeObjectOpen`
- `write_withSingleValue -> writeMemberName`
- `write_withSingleValue -> writeMemberSeparator`
- `write_withSingleValue -> writeNumber`
- `write_withSingleValue -> writeObjectClose`
- `write_withMultipleValues -> add`
- `write_withMultipleValues -> write`
- `write_withMultipleValues -> writeObjectOpen`
- `write_withMultipleValues -> writeMemberName`
- `write_withMultipleValues -> writeMemberSeparator`
- `write_withMultipleValues -> writeNumber`
- `write_withMultipleValues -> writeObjectSeparator`
- `write_withMultipleValues -> writeString`
- `write_withMultipleValues -> writeLiteral`
- `write_withMultipleValues -> writeObjectClose`
- `equals_trueForSameInstance -> equals`
- `equals_trueForEqualObjects -> equals`
- `equals_falseForDifferentObjects -> equals`
- `equals_falseForNull -> equals`
- `equals_falseForSubclass -> equals`
- `hashCode_equalsForEqualObjects -> hashCode`
- `hashCode_differsForDifferentObjects -> hashCode`
- `indexOf_returnsNoIndexIfEmpty -> indexOf`
- `indexOf_returnsIndexOfMember -> add`
- `indexOf_returnsIndexOfMember -> indexOf`
- `indexOf_returnsIndexOfLastMember -> add`
- `indexOf_returnsIndexOfLastMember -> indexOf`
- `indexOf_returnsIndexOfLastMember_afterRemove -> add`
- `indexOf_returnsIndexOfLastMember_afterRemove -> remove`
- `indexOf_returnsIndexOfLastMember_afterRemove -> indexOf`
- `indexOf_returnsUpdatedIndexAfterRemove -> add`
- `indexOf_returnsUpdatedIndexAfterRemove -> remove`
- `indexOf_returnsUpdatedIndexAfterRemove -> indexOf`
- `indexOf_returnsIndexOfLastMember_forBigObject -> add`
- `indexOf_returnsIndexOfLastMember_forBigObject -> indexOf`
- `hashIndexTable_copyConstructor -> add`
- `hashIndexTable_copyConstructor -> get`
- `hashIndexTable_add -> add`
- `hashIndexTable_add -> get`
- `hashIndexTable_add_overwritesPreviousValue -> add`
- `hashIndexTable_add_overwritesPreviousValue -> get`
- `hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff -> add`
- `hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff -> get`
- `hashIndexTable_remove_deletesMapping -> add`
- `hashIndexTable_remove_deletesMapping -> remove`
- `hashIndexTable_remove_deletesMapping -> get`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127 -> add`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127 -> remove`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127 -> get`
- `hashIndexTable_remove_updatesSubsequentElements -> add`
- `hashIndexTable_remove_updatesSubsequentElements -> remove`
- `hashIndexTable_remove_updatesSubsequentElements -> get`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 -> add`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 -> remove`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 -> get`
- `hashIndexTable_remove_doesNotChangePrecedingElements -> add`
- `hashIndexTable_remove_doesNotChangePrecedingElements -> remove`
- `hashIndexTable_remove_doesNotChangePrecedingElements -> get`
- `canBeSerializedAndDeserialized -> add`
- `canBeSerializedAndDeserialized -> serializeAndDeserialize`
- `deserializedObjectCanBeAccessed -> add`
- `deserializedObjectCanBeAccessed -> serializeAndDeserialize`
- `deserializedObjectCanBeAccessed -> asInt`
- `deserializedObjectCanBeAccessed -> get`
- `member_returnsNameAndValue -> getName`
- `member_returnsNameAndValue -> getValue`
- `member_equals_trueForSameInstance -> equals`
- `member_equals_trueForEqualObjects -> equals`
- `member_equals_falseForDifferingObjects -> equals`
- `member_equals_falseForNull -> equals`
- `member_equals_falseForSubclass -> equals`
- `member_hashCode_equalsForEqualObjects -> hashCode`
- `member_hashCode_differsForDifferingobjects -> hashCode`
- `object -> add`

### JsonOrgRunner.java
- `writeToString -> toString`
- `writeToWriter -> write`

### JsonParser.java
- `parse -> max`
- `parse -> min`
- `readArray -> startArray`
- `readArray -> endArray`
- `readArray -> startArrayValue`
- `readArray -> endArrayValue`
- `readObject -> startObject`
- `readObject -> endObject`
- `readObject -> startObjectName`
- `readObject -> endObjectName`
- `readObject -> startObjectValue`
- `readObject -> endObjectValue`
- `readNull -> startNull`
- `readNull -> endNull`
- `readTrue -> startBoolean`
- `readTrue -> endBoolean`
- `readFalse -> startBoolean`
- `readFalse -> endBoolean`
- `readString -> startString`
- `readString -> endString`
- `readNumber -> startNumber`
- `readNumber -> endNumber`
- `endCapture -> toString`

### JsonParser_Test.java
- `parse_string_rejectsNull -> parse`
- `parse_reader_rejectsNull -> parse`
- `parse_reader_rejectsNegativeBufferSize -> parse`
- `parse_reader_rejectsEmpty -> assertException`
- `parse_reader_rejectsEmpty -> getLocation`
- `run -> parse`
- `parse_null -> parse`
- `parse_true -> parse`
- `parse_false -> parse`
- `parse_string -> parse`
- `parse_string_empty -> parse`
- `parse_number -> parse`
- `parse_number_negative -> parse`
- `parse_number_negative_exponent -> parse`
- `parse_array -> parse`
- `parse_array_empty -> parse`
- `parse_object -> parse`
- `parse_object_empty -> parse`
- `parse_stripsPadding -> parse`
- `parse_ignoresAllWhiteSpace -> parse`
- `parse_lineAndColumn_onFirstLine -> parse`
- `parse_lineAndColumn_onFirstLine -> toString`
- `parse_lineAndColumn_afterLF -> parse`
- `parse_lineAndColumn_afterLF -> toString`
- `parse_lineAndColumn_afterCRLF -> parse`
- `parse_lineAndColumn_afterCRLF -> toString`
- `parse_lineAndColumn_afterCR -> parse`
- `parse_lineAndColumn_afterCR -> toString`
- `parse_handlesInputsThatExceedBufferSize -> parse`
- `parse_handlesInputsThatExceedBufferSize -> toString`
- `parse_handlesInputsThatExceedBufferSize -> getValue`
- `parse_handlesStringsThatExceedBufferSize -> parse`
- `parse_handlesStringsThatExceedBufferSize -> toString`
- `parse_handlesStringsThatExceedBufferSize -> getValue`
- `parse_handlesNumbersThatExceedBufferSize -> parse`
- `parse_handlesNumbersThatExceedBufferSize -> toString`
- `parse_handlesNumbersThatExceedBufferSize -> getValue`
- `parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize -> assertException`
- `parse_handlesPositionsCorrectlyWhenInputExceedsBufferSize -> getLocation`
- `parse_failsOnTooDeeplyNestedArray -> add`
- `parse_failsOnTooDeeplyNestedArray -> toString`
- `parse_failsOnTooDeeplyNestedArray -> assertException`
- `parse_failsOnTooDeeplyNestedObject -> add`
- `parse_failsOnTooDeeplyNestedObject -> toString`
- `parse_failsOnTooDeeplyNestedObject -> assertException`
- `parse_failsOnTooDeeplyNestedMixedObject -> add`
- `parse_failsOnTooDeeplyNestedMixedObject -> toString`
- `parse_failsOnTooDeeplyNestedMixedObject -> assertException`
- `parse_doesNotFailWithManyArrays -> add`
- `parse_doesNotFailWithManyArrays -> toString`
- `parse_doesNotFailWithManyArrays -> parse`
- `parse_doesNotFailWithManyArrays -> isArray`
- `parse_doesNotFailWithManyEmptyArrays -> add`
- `parse_doesNotFailWithManyEmptyArrays -> toString`
- `parse_doesNotFailWithManyEmptyArrays -> parse`
- `parse_doesNotFailWithManyEmptyArrays -> isArray`
- `parse_doesNotFailWithManyObjects -> add`
- `parse_doesNotFailWithManyObjects -> toString`
- `parse_doesNotFailWithManyObjects -> parse`
- `parse_doesNotFailWithManyObjects -> isArray`
- `parse_doesNotFailWithManyEmptyObjects -> add`
- `parse_doesNotFailWithManyEmptyObjects -> toString`
- `parse_doesNotFailWithManyEmptyObjects -> parse`
- `parse_doesNotFailWithManyEmptyObjects -> isArray`
- `parse_canBeCalledTwice -> parse`
- `arrays_empty -> toString`
- `arrays_empty -> parse`
- `arrays_singleValue -> toString`
- `arrays_singleValue -> parse`
- `arrays_multipleValues -> toString`
- `arrays_multipleValues -> parse`
- `arrays_withWhitespaces -> toString`
- `arrays_withWhitespaces -> parse`
- `arrays_nested -> toString`
- `arrays_nested -> parse`
- `objects_empty -> toString`
- `objects_empty -> parse`
- `objects_singleValue -> toString`
- `objects_singleValue -> parse`
- `objects_multipleValues -> toString`
- `objects_multipleValues -> parse`
- `objects_whitespace -> toString`
- `objects_whitespace -> parse`
- `objects_nested -> toString`
- `objects_nested -> parse`
- `strings_emptyString_isAccepted -> asString`
- `strings_emptyString_isAccepted -> parse`
- `strings_asciiCharacters_areAccepted -> asString`
- `strings_asciiCharacters_areAccepted -> parse`
- `strings_nonAsciiCharacters_areAccepted -> asString`
- `strings_nonAsciiCharacters_areAccepted -> parse`
- `strings_validEscapes_areAccepted -> asString`
- `strings_validEscapes_areAccepted -> parse`
- `strings_escape_atStart -> asString`
- `strings_escape_atStart -> parse`
- `strings_escape_atEnd -> asString`
- `strings_escape_atEnd -> parse`
- `strings_validUnicodeEscapes_areAccepted -> asString`
- `strings_validUnicodeEscapes_areAccepted -> parse`
- `numbers_integer -> parse`
- `numbers_minusZero -> parse`
- `numbers_minusZero -> asInt`
- `numbers_minusZero -> asLong`
- `numbers_minusZero -> asFloat`
- `numbers_minusZero -> asDouble`
- `numbers_decimal -> parse`
- `numbers_withExponent -> parse`
- `null_complete -> parse`
- `true_complete -> parse`
- `false_complete -> parse`
- `assertParseException -> assertException`
- `assertParseException -> getLocation`
- `join -> toString`
- `endBoolean -> valueOf`
- `record -> getLocation`
- `getLog -> toString`

### JsonRunner.java
- `writeToOutputStream -> flush`

### JsonRunnerFactory.java
- `findByName -> equals`

### JsonRunner_Test.java
- `setUp -> findByName`
- `setUp -> readResource`
- `setUp -> parse`
- `assertJsonCorrect -> parse`
- `testReadWriteString -> writeToString`
- `testReadWriteString -> readFromString`
- `testReadWriteByteArray -> writeToByteArray`
- `testReadWriteByteArray -> readFromByteArray`
- `testReadFromReader -> readFromReader`
- `testReadFromReader -> writeToString`
- `testReadFromReader_doesNotCloseReader -> readFromReader`
- `testReadFromReader_doesNotCloseReader -> close`
- `testReadFromInputStream -> readFromInputStream`
- `testReadFromInputStream -> writeToString`
- `testReadFromInputStream_doesNotCloseInputStream -> readFromInputStream`
- `testReadFromInputStream_doesNotCloseInputStream -> close`
- `testWriteToWriter -> readFromString`
- `testWriteToWriter -> writeToWriter`
- `testWriteToWriter -> toString`
- `testWriteToWriter_doesNotCloseWriter -> readFromString`
- `testWriteToWriter_doesNotCloseWriter -> writeToWriter`
- `testWriteToWriter_doesNotCloseWriter -> close`
- `testWriteToWriter_doesNotFlushWriter -> readFromString`
- `testWriteToWriter_doesNotFlushWriter -> writeToWriter`
- `testWriteToWriter_doesNotFlushWriter -> flush`
- `testWriteToOutputStream -> readFromString`
- `testWriteToOutputStream -> writeToOutputStream`
- `testWriteToOutputStream_doesNotCloseOutputStream -> readFromString`
- `testWriteToOutputStream_doesNotCloseOutputStream -> writeToOutputStream`
- `testWriteToOutputStream_doesNotCloseOutputStream -> close`
- `testWriteToOutputStream_doesNotFlushOutputStream -> readFromString`
- `testWriteToOutputStream_doesNotFlushOutputStream -> writeToOutputStream`
- `testWriteToOutputStream_doesNotFlushOutputStream -> flush`
- `equalsIgnoreOrder -> isObject`
- `equalsIgnoreOrder -> asObject`
- `equalsIgnoreOrder -> isArray`
- `equalsIgnoreOrder -> asArray`
- `equalsIgnoreOrder -> equals`
- `equalsIgnoreOrder -> size`
- `equalsIgnoreOrder -> get`
- `equalsIgnoreOrder -> names`

### JsonSmartRunner.java
- `readFromString -> parse`
- `readFromByteArray -> parse`
- `readFromReader -> parse`
- `readFromInputStream -> parse`

### JsonString.java
- `write -> writeString`

### JsonString_Test.java
- `constructor_failsWithNull -> assertException`
- `write -> toString`
- `write_escapesStrings -> toString`
- `equals_trueForSameInstance -> equals`
- `equals_trueForEqualStrings -> equals`
- `equals_falseForDifferentStrings -> equals`
- `equals_falseForNull -> equals`
- `equals_falseForSubclass -> equals`
- `hashCode_equalsForEqualStrings -> hashCode`
- `hashCode_differsForDifferentStrings -> hashCode`
- `canBeSerializedAndDeserialized -> serializeAndDeserialize`

### JsonValue.java
- `readFrom -> parse`
- `valueOf -> value`
- `writeTo -> createWriter`
- `writeTo -> flush`

### JsonValue_Test.java
- `valueOf_int -> value`
- `valueOf_int -> valueOf`
- `valueOf_long -> value`
- `valueOf_long -> valueOf`
- `valueOf_float -> value`
- `valueOf_float -> valueOf`
- `valueOf_double -> value`
- `valueOf_double -> valueOf`
- `valueOf_boolean -> value`
- `valueOf_boolean -> valueOf`
- `valueOf_string -> value`
- `valueOf_string -> valueOf`
- `readFrom_string -> readFrom`
- `readFrom_string -> value`
- `readFrom_reader -> readFrom`
- `readFrom_reader -> value`
- `readFrom_reader_doesNotCloseReader -> readFrom`
- `readFrom_reader_doesNotCloseReader -> close`
- `writeTo -> toString`
- `writeTo_failsWithNullWriter -> assertException`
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
- `writeTo_doesNotCloseWriter -> close`
- `asObject_failsOnIncompatibleType -> assertException`
- `asArray_failsOnIncompatibleType -> assertException`
- `asString_failsOnIncompatibleType -> assertException`
- `asInt_failsOnIncompatibleType -> assertException`
- `asLong_failsOnIncompatibleType -> assertException`
- `asFloat_failsOnIncompatibleType -> assertException`
- `asDouble_failsOnIncompatibleType -> assertException`
- `asBoolean_failsOnIncompatibleType -> assertException`
- `isXxx_returnsFalseForIncompatibleType -> isArray`
- `isXxx_returnsFalseForIncompatibleType -> isObject`
- `isXxx_returnsFalseForIncompatibleType -> isString`
- `isXxx_returnsFalseForIncompatibleType -> isNumber`
- `isXxx_returnsFalseForIncompatibleType -> isBoolean`
- `isXxx_returnsFalseForIncompatibleType -> isNull`
- `isXxx_returnsFalseForIncompatibleType -> isTrue`
- `isXxx_returnsFalseForIncompatibleType -> isFalse`

### JsonWriter.java
- `writeLiteral -> write`
- `writeNumber -> write`
- `writeString -> write`
- `writeArrayOpen -> write`
- `writeArrayClose -> write`
- `writeArraySeparator -> write`
- `writeObjectOpen -> write`
- `writeObjectClose -> write`
- `writeMemberName -> write`
- `writeMemberSeparator -> write`
- `writeObjectSeparator -> write`
- `writeJsonString -> write`

### JsonWriter_Test.java
- `writeLiteral -> toString`
- `writeNumber -> toString`
- `writeString_empty -> writeString`
- `writeString_empty -> toString`
- `writeSting_escapesBackslashes -> writeString`
- `writeSting_escapesBackslashes -> toString`
- `writeArrayParts -> writeArrayOpen`
- `writeArrayParts -> writeArraySeparator`
- `writeArrayParts -> writeArrayClose`
- `writeArrayParts -> toString`
- `writeObjectParts -> writeObjectOpen`
- `writeObjectParts -> writeMemberSeparator`
- `writeObjectParts -> writeObjectSeparator`
- `writeObjectParts -> writeObjectClose`
- `writeObjectParts -> toString`
- `writeMemberName_empty -> writeMemberName`
- `writeMemberName_empty -> toString`
- `writeMemberName_escapesBackslashes -> writeMemberName`
- `writeMemberName_escapesBackslashes -> toString`
- `escapesQuotes -> writeString`
- `escapesQuotes -> toString`
- `escapesEscapedQuotes -> writeString`
- `escapesEscapedQuotes -> toString`
- `escapesNewLine -> writeString`
- `escapesNewLine -> toString`
- `escapesWindowsNewLine -> writeString`
- `escapesWindowsNewLine -> toString`
- `escapesTabs -> writeString`
- `escapesTabs -> toString`
- `escapesSpecialCharacters -> writeString`
- `escapesSpecialCharacters -> toString`
- `escapesZeroCharacter -> writeString`
- `escapesZeroCharacter -> toString`
- `escapesEscapeCharacter -> writeString`
- `escapesEscapeCharacter -> toString`
- `escapesControlCharacters -> writeString`
- `escapesControlCharacters -> toString`
- `escapesFirstChar -> writeString`
- `escapesFirstChar -> toString`
- `escapesLastChar -> writeString`
- `escapesLastChar -> toString`
- `string -> valueOf`

### Json_Test.java
- `literalConstants -> isNull`
- `literalConstants -> isTrue`
- `literalConstants -> isFalse`
- `value_int -> toString`
- `value_int -> value`
- `value_long -> toString`
- `value_long -> value`
- `value_float -> toString`
- `value_float -> value`
- `value_float_cutsOffPointZero -> toString`
- `value_float_cutsOffPointZero -> value`
- `value_float_failsWithInfinity -> assertException`
- `run -> value`
- `run -> parse`
- `value_float_failsWithNaN -> assertException`
- `value_double -> toString`
- `value_double -> value`
- `value_double_cutsOffPointZero -> toString`
- `value_double_cutsOffPointZero -> value`
- `value_double_failsWithInfinity -> assertException`
- `value_double_failsWithNaN -> assertException`
- `value_boolean -> value`
- `value_string -> asString`
- `value_string -> value`
- `value_string_toleratesNull -> value`
- `array_int -> add`
- `array_int_failsWithNull -> assertException`
- `array_long -> add`
- `array_long_failsWithNull -> assertException`
- `array_float -> add`
- `array_float_failsWithNull -> assertException`
- `array_double -> add`
- `array_double_failsWithNull -> assertException`
- `array_boolean -> add`
- `array_boolean_failsWithNull -> assertException`
- `array_string -> add`
- `array_string_failsWithNull -> assertException`
- `parse_string -> value`
- `parse_string -> parse`
- `parse_string_failsWithNull -> assertException`
- `parse_reader -> value`
- `parse_reader -> parse`
- `parse_reader_failsWithNull -> assertException`

### ListVsHashLookupBenchmark.java
- `setUp -> add`
- `setUp -> valueOf`
- `timeFillArrayList -> add`
- `timeFillArrayListWithHash32 -> add`
- `timeFillArrayListWithHash64 -> add`
- `timeFillArrayListWithHash128 -> add`
- `timeFillHashMap -> valueOf`
- `timeLookupArrayList -> indexOf`
- `timeLookupArrayListWithHash32 -> indexOf`
- `timeLookupArrayListWithHash64 -> indexOf`
- `timeLookupArrayListWithHash128 -> indexOf`
- `timeLookupHashMap -> get`
- `main -> addParameterDefault`
- `main -> exec`

### MinimalJsonRunner.java
- `readFromString -> parse`
- `readFromReader -> parse`
- `writeToString -> toString`
- `writeToWriter -> writeTo`

### NullRunner.java
- `writeToWriter -> write`
- `writeToOutputStream -> write`

### ParseException_Test.java
- `location -> getLocation`
- `position -> getOffset`
- `position -> getLine`
- `position -> getColumn`

### PrettyPrint.java
- `writeArrayOpen -> write`
- `writeArrayClose -> write`
- `writeArraySeparator -> write`
- `writeObjectOpen -> write`
- `writeObjectClose -> write`
- `writeMemberSeparator -> write`
- `writeObjectSeparator -> write`
- `writeNewLine -> write`

### PrettyPrint_Test.java
- `testIndentWithSpaces_emptyArray -> writeTo`
- `testIndentWithSpaces_emptyArray -> indentWithSpaces`
- `testIndentWithSpaces_emptyArray -> toString`
- `testIndentWithSpaces_emptyObject -> writeTo`
- `testIndentWithSpaces_emptyObject -> indentWithSpaces`
- `testIndentWithSpaces_emptyObject -> toString`
- `testIndentWithSpaces_array -> writeTo`
- `testIndentWithSpaces_array -> add`
- `testIndentWithSpaces_array -> indentWithSpaces`
- `testIndentWithSpaces_array -> toString`
- `testIndentWithSpaces_nestedArray -> writeTo`
- `testIndentWithSpaces_nestedArray -> add`
- `testIndentWithSpaces_nestedArray -> indentWithSpaces`
- `testIndentWithSpaces_nestedArray -> toString`
- `testIndentWithSpaces_object -> writeTo`
- `testIndentWithSpaces_object -> add`
- `testIndentWithSpaces_object -> indentWithSpaces`
- `testIndentWithSpaces_object -> toString`
- `testIndentWithSpaces_nestedObject -> writeTo`
- `testIndentWithSpaces_nestedObject -> add`
- `testIndentWithSpaces_nestedObject -> indentWithSpaces`
- `testIndentWithSpaces_nestedObject -> toString`
- `testIndentWithSpaces_zero -> writeTo`
- `testIndentWithSpaces_zero -> add`
- `testIndentWithSpaces_zero -> indentWithSpaces`
- `testIndentWithSpaces_zero -> toString`
- `testIndentWithSpaces_one -> writeTo`
- `testIndentWithSpaces_one -> add`
- `testIndentWithSpaces_one -> indentWithSpaces`
- `testIndentWithSpaces_one -> toString`
- `testIndentWithSpaces_failsWithNegativeValues -> indentWithSpaces`
- `testIndentWithSpaces_failsWithNegativeValues -> contains`
- `testIndentWithSpaces_createsIndependentInstances -> indentWithSpaces`
- `testIndentWithSpaces_createsIndependentInstances -> createWriter`
- `testIndentWithTabs -> writeTo`
- `testIndentWithTabs -> add`
- `testIndentWithTabs -> indentWithTabs`
- `testIndentWithTabs -> toString`
- `testIndentWithTabs_createsIndependentInstances -> indentWithTabs`
- `testIndentWithTabs_createsIndependentInstances -> createWriter`
- `testSingleLine_nestedArray -> writeTo`
- `testSingleLine_nestedArray -> add`
- `testSingleLine_nestedArray -> singleLine`
- `testSingleLine_nestedArray -> toString`
- `testSingleLine_nestedObject -> writeTo`
- `testSingleLine_nestedObject -> add`
- `testSingleLine_nestedObject -> singleLine`
- `testSingleLine_nestedObject -> toString`
- `testSingleLine_createsIndependentInstances -> singleLine`
- `testSingleLine_createsIndependentInstances -> createWriter`

### ReadWriteBenchmark.java
- `setUp -> readResource`
- `setUp -> findByName`
- `setUp -> readFromString`
- `timeReadFromString -> readFromString`
- `timeReadFromBytes -> readFromByteArray`
- `timeReadFromReader -> readFromReader`
- `timeReadFromReader -> close`
- `timeReadFromStream -> readFromInputStream`
- `timeReadFromStream -> close`
- `timeWriteToString -> writeToString`
- `timeWriteToBytes -> writeToByteArray`
- `timeWriteToWriter -> writeToWriter`
- `getOutputLength -> writeToWriter`
- `timeWriteToStream -> writeToOutputStream`
- `timeWriteToStream -> size`
- `getOutputSize -> writeToOutputStream`
- `getOutputSize -> size`
- `main -> addParameterDefault`
- `main -> exec`

### ReadWriteMicroBenchmark.java
- `setUp -> readResource`
- `setUp -> findByName`
- `setUp -> readFromString`
- `timeReadFromString -> readFromString`
- `timeReadFromByteArray -> readFromByteArray`
- `timeWriteToString -> writeToString`
- `timeWriteToByteArray -> writeToByteArray`
- `main -> addParameterDefault`
- `main -> exec`

### Resources.java
- `readResource -> read`
- `readResource -> close`
- `readResource -> toString`

### SimpleRunner.java
- `readFromString -> parse`
- `readFromReader -> parse`

### TestUtil.java
- `assertException -> getName`
- `deserialize -> readObject`

### WriterConfig.java
- `__module__ -> indentWithSpaces`

### WritingBuffer_Test.java
- `testFlushEmpty -> flush`
- `testFlushEmpty -> toString`
- `testWriteChar -> write`
- `testWriteChar -> flush`
- `testWriteChar -> toString`
- `testWriteChar_fit -> write`
- `testWriteChar_fit -> flush`
- `testWriteChar_fit -> toString`
- `testWriteChar_exceeding -> write`
- `testWriteChar_exceeding -> flush`
- `testWriteChar_exceeding -> toString`
- `testWriteCharArray -> write`
- `testWriteCharArray -> flush`
- `testWriteCharArray -> toString`
- `testWriteCharArray_fit -> write`
- `testWriteCharArray_fit -> flush`
- `testWriteCharArray_fit -> toString`
- `testWriteCharArray_exceeding -> write`
- `testWriteCharArray_exceeding -> flush`
- `testWriteCharArray_exceeding -> toString`
- `testWriteCharArray_exceedingBuffer -> write`
- `testWriteCharArray_exceedingBuffer -> flush`
- `testWriteCharArray_exceedingBuffer -> toString`
- `testWriteString -> write`
- `testWriteString -> flush`
- `testWriteString -> toString`
- `testWriteString_fit -> write`
- `testWriteString_fit -> flush`
- `testWriteString_fit -> toString`
- `testWriteString_exceeding -> write`
- `testWriteString_exceeding -> flush`
- `testWriteString_exceeding -> toString`
- `testWriteString_exceedingBuffer -> write`
- `testWriteString_exceedingBuffer -> flush`
- `testWriteString_exceedingBuffer -> toString`

### benchmarks.js
- `__module__ -> remove`
- `__module__ -> join`
- `__module__ -> merge`

## Module Dependencies

**BufferedReaderBenchmark.java** depends on:
- `import static com.eclipsesource.json.performancetest.resources.Resources.getResourceAsStream;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`
- calls `addParameterDefault, exec` from `CaliperRunner.java`
- calls `readFromReader` from `GsonRunner.java`
- calls `readFromReader` from `JacksonRunner.java`
- calls `readFromReader` from `JsonOrgRunner.java`
- calls `readFromReader` from `JsonRunner.java`
- calls `findByName` from `JsonRunnerFactory.java`
- calls `readFromReader` from `JsonSmartRunner.java`
- calls `readFromReader` from `MinimalJsonRunner.java`
- calls `readFromReader` from `NullRunner.java`
- calls `readFromReader` from `SimpleRunner.java`
- calls `getResourceAsStream` from `Resources.java`
- calls `close` from `WritingBuffer.java`

**BufferedStringWriterBenchmark.java** depends on:
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- calls `exec` from `CaliperRunner.java`
- calls `write` from `JsonRunner.java`
- calls `write` from `JsonArray.java`
- calls `write` from `JsonLiteral.java`
- calls `write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `write` from `JsonValue.java`
- calls `close, write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**BufferedWriterBenchmark.java** depends on:
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`
- calls `writeToWriter` from `DoubleBufferingBenchmark.java`
- calls `addParameterDefault, exec` from `CaliperRunner.java`
- calls `readFromString, writeToWriter` from `GsonRunner.java`
- calls `readFromString, writeToWriter` from `JacksonRunner.java`
- calls `readFromString, writeToWriter` from `JsonOrgRunner.java`
- calls `readFromString, writeToWriter` from `JsonRunner.java`
- calls `findByName` from `JsonRunnerFactory.java`
- calls `readFromString, writeToWriter` from `JsonSmartRunner.java`
- calls `readFromString, writeToWriter` from `MinimalJsonRunner.java`
- calls `readFromString, writeToWriter` from `NullRunner.java`
- calls `readFromString, writeToWriter` from `SimpleRunner.java`
- calls `readResource` from `Resources.java`
- calls `size` from `JsonArray.java`
- calls `size` from `JsonObject.java`
- calls `close` from `WritingBuffer.java`

**DoubleBufferingBenchmark.java** depends on:
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- calls `addParameterDefault, exec` from `CaliperRunner.java`
- calls `writeToWriter` from `GsonRunner.java`
- calls `writeToWriter` from `JacksonRunner.java`
- calls `writeToWriter` from `JsonOrgRunner.java`
- calls `write, writeToWriter` from `JsonRunner.java`
- calls `writeToWriter` from `JsonSmartRunner.java`
- calls `writeToWriter` from `MinimalJsonRunner.java`
- calls `writeToWriter` from `NullRunner.java`
- calls `writeToWriter` from `SimpleRunner.java`
- calls `size, write` from `JsonArray.java`
- calls `write` from `JsonLiteral.java`
- calls `write` from `JsonNumber.java`
- calls `size, write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `write` from `JsonValue.java`
- calls `close, write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**ExampleArrayListWithHash.java** depends on:
- calls `add, equals, get, hashCode, size` from `JsonArray.java`
- calls `equals, hashCode` from `JsonLiteral.java`
- calls `equals, hashCode` from `JsonNumber.java`
- calls `add, equals, get, hashCode, hashSlotFor, indexOf, size` from `JsonObject.java`
- calls `equals, hashCode` from `JsonString.java`
- calls `equals, hashCode` from `JsonValue.java`
- calls `equals, hashCode` from `Location.java`

**IntVsLongBenchmark.java** depends on:
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonValue;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- calls `exec` from `CaliperRunner.java`
- calls `value` from `benchmarks.js`
- calls `value` from `Json.java`

**JsonObjectIterationBenchmark.java** depends on:
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.JsonObject.Member;`
- `import com.eclipsesource.json.JsonValue;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- calls `add, get` from `ExampleArrayListWithHash.java`
- calls `addParameterDefault, exec, getName` from `CaliperRunner.java`
- calls `names` from `benchmarks.js`
- calls `getValue` from `Json.java`
- calls `add, get` from `JsonArray.java`
- calls `add, get, getName, getValue, names` from `JsonObject.java`

**ListVsHashLookupBenchmark.java** depends on:
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- calls `add, get, indexOf` from `ExampleArrayListWithHash.java`
- calls `addParameterDefault, exec` from `CaliperRunner.java`
- calls `add, get` from `JsonArray.java`
- calls `add, get, indexOf` from `JsonObject.java`
- calls `valueOf` from `JsonValue.java`

**ReadWriteBenchmark.java** depends on:
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`
- calls `writeToWriter` from `DoubleBufferingBenchmark.java`
- calls `addParameterDefault, exec` from `CaliperRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `GsonRunner.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToByteArray, writeToOutputStream, writeToString, writeToWriter` from `JacksonRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `JsonOrgRunner.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToByteArray, writeToOutputStream, writeToString, writeToWriter` from `JsonRunner.java`
- calls `findByName` from `JsonRunnerFactory.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToString, writeToWriter` from `JsonSmartRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `MinimalJsonRunner.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToByteArray, writeToOutputStream, writeToString, writeToWriter` from `NullRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `SimpleRunner.java`
- calls `readResource` from `Resources.java`
- calls `size` from `JsonArray.java`
- calls `size` from `JsonObject.java`
- calls `close` from `WritingBuffer.java`

**ReadWriteMicroBenchmark.java** depends on:
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`
- calls `addParameterDefault, exec` from `CaliperRunner.java`
- calls `readFromString, writeToString` from `GsonRunner.java`
- calls `readFromByteArray, readFromString, writeToByteArray, writeToString` from `JacksonRunner.java`
- calls `readFromString, writeToString` from `JsonOrgRunner.java`
- calls `readFromByteArray, readFromString, writeToByteArray, writeToString` from `JsonRunner.java`
- calls `findByName` from `JsonRunnerFactory.java`
- calls `readFromByteArray, readFromString, writeToString` from `JsonSmartRunner.java`
- calls `readFromString, writeToString` from `MinimalJsonRunner.java`
- calls `readFromByteArray, readFromString, writeToByteArray, writeToString` from `NullRunner.java`
- calls `readFromString, writeToString` from `SimpleRunner.java`
- calls `readResource` from `Resources.java`

**CaliperResultsPreprocessor.java** depends on:
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonArray;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.JsonValue;`
- calls `add, get` from `ExampleArrayListWithHash.java`
- calls `value` from `benchmarks.js`
- calls `value` from `Json.java`
- calls `add, asArray, get` from `JsonArray.java`
- calls `add, asObject, get` from `JsonObject.java`
- calls `asString` from `JsonString.java`
- calls `asArray, asObject, asString` from `JsonValue.java`
- calls `asArray` from `JsonArray_Test.java`
- calls `asObject` from `JsonObject_Test.java`
- calls `asString` from `JsonString_Test.java`

**CaliperRunner.java** depends on:
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonObject;`
- calls `add` from `ExampleArrayListWithHash.java`
- calls `getResults` from `CaliperResultsPreprocessor.java`
- calls `write` from `JsonRunner.java`
- calls `readResource` from `Resources.java`
- calls `exists` from `benchmarks.js`
- calls `getValue, parse` from `Json.java`
- calls `add, write` from `JsonArray.java`
- calls `toString, write` from `JsonLiteral.java`
- calls `toString, write` from `JsonNumber.java`
- calls `add, asObject, getName, getValue, write` from `JsonObject.java`
- calls `parse` from `JsonParser.java`
- calls `write` from `JsonString.java`
- calls `asObject, toString, write` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `close, write` from `WritingBuffer.java`
- calls `run` from `JsonArray_Test.java`
- calls `run, write` from `JsonNumber_Test.java`
- calls `asObject, run` from `JsonObject_Test.java`
- calls `join, run` from `JsonParser_Test.java`
- calls `run, write` from `JsonString_Test.java`
- calls `run, write` from `JsonValue_Test.java`
- calls `run` from `Json_Test.java`
- calls `run` from `TestUtil.java`

**JacksonRunner.java** depends on:
- `import com.fasterxml.jackson.core.JsonGenerator;`
- `import com.fasterxml.jackson.core.JsonParser;`

**JsonOrgRunner.java** depends on:
- calls `write` from `JsonRunner.java`
- calls `write` from `JsonArray.java`
- calls `toString, write` from `JsonLiteral.java`
- calls `toString, write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `toString, write` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**JsonRunner.java** depends on:
- calls `writeToWriter` from `DoubleBufferingBenchmark.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `GsonRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `JacksonRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `JsonOrgRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `JsonSmartRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `MinimalJsonRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `NullRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `SimpleRunner.java`
- calls `write` from `JsonArray.java`
- calls `write` from `JsonLiteral.java`
- calls `write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `write` from `JsonValue.java`
- calls `flush, write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**JsonRunnerFactory.java** depends on:
- calls `equals` from `JsonArray.java`
- calls `equals` from `JsonLiteral.java`
- calls `equals` from `JsonNumber.java`
- calls `equals` from `JsonObject.java`
- calls `equals` from `JsonString.java`
- calls `equals` from `JsonValue.java`
- calls `equals` from `Location.java`

**JsonSmartRunner.java** depends on:
- calls `parse` from `Json.java`
- calls `parse` from `JsonParser.java`

**MinimalJsonRunner.java** depends on:
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonValue;`
- calls `parse` from `Json.java`
- calls `toString` from `JsonLiteral.java`
- calls `toString` from `JsonNumber.java`
- calls `parse` from `JsonParser.java`
- calls `toString, writeTo` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `writeTo` from `JsonValue_Test.java`

**NullRunner.java** depends on:
- calls `write` from `JsonRunner.java`
- calls `write` from `JsonArray.java`
- calls `write` from `JsonLiteral.java`
- calls `write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `write` from `JsonValue.java`
- calls `write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**SimpleRunner.java** depends on:
- calls `parse` from `Json.java`
- calls `parse` from `JsonParser.java`

**Resources.java** depends on:
- calls `toString` from `JsonLiteral.java`
- calls `toString` from `JsonNumber.java`
- calls `read` from `JsonParser.java`
- calls `toString` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `close` from `WritingBuffer.java`

**benchmarks.js** depends on:
- calls `join` from `CaliperRunner.java`
- calls `data` from `JsonRunner_Test.java`
- calls `remove` from `JsonArray.java`
- calls `merge, remove` from `JsonObject.java`
- calls `join` from `JsonParser_Test.java`

**CaliperResultsPreprocessor_Test.java** depends on:
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.performancetest.resources.Resources;`
- calls `get` from `ExampleArrayListWithHash.java`
- calls `getResults` from `CaliperResultsPreprocessor.java`
- calls `readResource` from `Resources.java`
- calls `names` from `benchmarks.js`
- calls `parse` from `Json.java`
- calls `asArray, get, isArray, isEmpty` from `JsonArray.java`
- calls `isNumber` from `JsonNumber.java`
- calls `asObject, contains, get, isEmpty, isObject, names` from `JsonObject.java`
- calls `parse` from `JsonParser.java`
- calls `asString, isString` from `JsonString.java`
- calls `asArray, asObject, asString, isArray, isNumber, isObject, isString` from `JsonValue.java`
- calls `asArray, isArray` from `JsonArray_Test.java`
- calls `isNumber` from `JsonNumber_Test.java`
- calls `asObject, isObject` from `JsonObject_Test.java`
- calls `asString, isString` from `JsonString_Test.java`

**CaliperRunner_Test.java** depends on:
- calls `addParameterDefault, adjustArgs, getName` from `CaliperRunner.java`
- calls `getName` from `JsonObject.java`

**JsonRunner_Test.java** depends on:
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonArray;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.JsonValue;`
- calls `writeToWriter` from `DoubleBufferingBenchmark.java`
- calls `get` from `ExampleArrayListWithHash.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `GsonRunner.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToByteArray, writeToOutputStream, writeToString, writeToWriter` from `JacksonRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `JsonOrgRunner.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToByteArray, writeToOutputStream, writeToString, writeToWriter` from `JsonRunner.java`
- calls `findByName` from `JsonRunnerFactory.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToString, writeToWriter` from `JsonSmartRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `MinimalJsonRunner.java`
- calls `readFromByteArray, readFromInputStream, readFromReader, readFromString, writeToByteArray, writeToOutputStream, writeToString, writeToWriter` from `NullRunner.java`
- calls `readFromReader, readFromString, writeToString, writeToWriter` from `SimpleRunner.java`
- calls `readResource` from `Resources.java`
- calls `names` from `benchmarks.js`
- calls `parse` from `Json.java`
- calls `asArray, equals, get, isArray, size` from `JsonArray.java`
- calls `equals, toString` from `JsonLiteral.java`
- calls `equals, toString` from `JsonNumber.java`
- calls `asObject, equals, get, isObject, names, size` from `JsonObject.java`
- calls `parse` from `JsonParser.java`
- calls `equals` from `JsonString.java`
- calls `asArray, asObject, equals, isArray, isObject, toString` from `JsonValue.java`
- calls `equals, toString` from `Location.java`
- calls `close, flush` from `WritingBuffer.java`
- calls `asArray, isArray` from `JsonArray_Test.java`
- calls `asObject, isObject` from `JsonObject_Test.java`

**Json.java** depends on:
- calls `add` from `ExampleArrayListWithHash.java`
- calls `add` from `JsonArray.java`
- calls `toString` from `JsonLiteral.java`
- calls `toString` from `JsonNumber.java`
- calls `add, getValue` from `JsonObject.java`
- calls `parse` from `JsonParser.java`
- calls `toString` from `JsonValue.java`
- calls `toString` from `Location.java`

**JsonArray.java** depends on:
- calls `add, get` from `ExampleArrayListWithHash.java`
- calls `write` from `JsonRunner.java`
- calls `value` from `benchmarks.js`
- calls `value` from `Json.java`
- calls `equals, hashCode, write` from `JsonLiteral.java`
- calls `equals, hashCode, write` from `JsonNumber.java`
- calls `add, equals, get, hasNext, hashCode, isEmpty, iterator, next, readFrom, remove, set, size, write` from `JsonObject.java`
- calls `equals, hashCode, write` from `JsonString.java`
- calls `asArray, equals, hashCode, readFrom, write` from `JsonValue.java`
- calls `writeArrayClose, writeArrayOpen, writeArraySeparator` from `JsonWriter.java`
- calls `equals, hashCode` from `Location.java`
- calls `writeArrayClose, writeArrayOpen, writeArraySeparator` from `PrettyPrint.java`
- calls `write` from `WritingBuffer.java`
- calls `asArray` from `JsonArray_Test.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**JsonHandler.java** depends on:
- calls `getLocation` from `JsonParser.java`
- calls `getLocation` from `ParseException.java`

**JsonLiteral.java** depends on:
- calls `equals, hashCode` from `JsonArray.java`
- calls `equals, hashCode` from `JsonNumber.java`
- calls `equals, hashCode` from `JsonObject.java`
- calls `equals, hashCode` from `JsonString.java`
- calls `asBoolean, equals, hashCode` from `JsonValue.java`
- calls `writeLiteral` from `JsonWriter.java`
- calls `equals, hashCode` from `Location.java`
- calls `writeLiteral` from `JsonWriter_Test.java`

**JsonNumber.java** depends on:
- calls `equals, hashCode` from `JsonArray.java`
- calls `equals, hashCode` from `JsonLiteral.java`
- calls `equals, hashCode` from `JsonObject.java`
- calls `equals, hashCode` from `JsonString.java`
- calls `equals, hashCode` from `JsonValue.java`
- calls `writeNumber` from `JsonWriter.java`
- calls `equals, hashCode` from `Location.java`
- calls `writeNumber` from `JsonWriter_Test.java`

**JsonObject.java** depends on:
- `import com.eclipsesource.json.JsonObject.Member;`
- calls `add, get, hashSlotFor, indexOf` from `ExampleArrayListWithHash.java`
- calls `write` from `JsonRunner.java`
- calls `value` from `benchmarks.js`
- calls `value` from `Json.java`
- calls `add, equals, get, hasNext, hashCode, isEmpty, iterator, next, readFrom, remove, set, size, write` from `JsonArray.java`
- calls `asBoolean, equals, hashCode, write` from `JsonLiteral.java`
- calls `asDouble, asFloat, asInt, asLong, equals, hashCode, write` from `JsonNumber.java`
- calls `asString, equals, hashCode, write` from `JsonString.java`
- calls `asBoolean, asDouble, asFloat, asInt, asLong, asObject, asString, equals, hashCode, readFrom, write` from `JsonValue.java`
- calls `writeMemberName, writeMemberSeparator, writeObjectClose, writeObjectOpen, writeObjectSeparator` from `JsonWriter.java`
- calls `equals, hashCode` from `Location.java`
- calls `writeMemberSeparator, writeObjectClose, writeObjectOpen, writeObjectSeparator` from `PrettyPrint.java`
- calls `write` from `WritingBuffer.java`
- calls `asDouble, asFloat, asInt, asLong, write` from `JsonNumber_Test.java`
- calls `asObject` from `JsonObject_Test.java`
- calls `asString, write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**JsonParser.java** depends on:
- calls `max, min` from `benchmarks.js`
- calls `endArray, endArrayValue, endBoolean, endNull, endNumber, endObject, endObjectValue, endString, parse, startArray, startObject` from `Json.java`
- calls `endArray, endArrayValue, endBoolean, endNull, endNumber, endObject, endObjectName, endObjectValue, endString, getLocation, startArray, startArrayValue, startBoolean, startNull, startNumber, startObject, startObjectName, startObjectValue, startString` from `JsonHandler.java`
- calls `toString` from `JsonLiteral.java`
- calls `toString` from `JsonNumber.java`
- calls `readObject` from `JsonObject.java`
- calls `toString` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `getLocation` from `ParseException.java`
- calls `endArray, endArrayValue, endBoolean, endNull, endNumber, endObject, endObjectName, endObjectValue, endString, startArray, startArrayValue, startBoolean, startNull, startNumber, startObject, startObjectName, startObjectValue, startString` from `JsonParser_Test.java`

**JsonString.java** depends on:
- calls `equals, hashCode` from `JsonArray.java`
- calls `equals, hashCode` from `JsonLiteral.java`
- calls `equals, hashCode` from `JsonNumber.java`
- calls `equals, hashCode` from `JsonObject.java`
- calls `equals, hashCode` from `JsonValue.java`
- calls `writeString` from `JsonWriter.java`
- calls `equals, hashCode` from `Location.java`

**JsonValue.java** depends on:
- calls `write` from `JsonRunner.java`
- calls `value` from `benchmarks.js`
- calls `parse, value` from `Json.java`
- calls `equals, hashCode, write` from `JsonArray.java`
- calls `equals, hashCode, toString, write` from `JsonLiteral.java`
- calls `equals, hashCode, toString, write` from `JsonNumber.java`
- calls `equals, hashCode, write` from `JsonObject.java`
- calls `parse` from `JsonParser.java`
- calls `equals, hashCode, write` from `JsonString.java`
- calls `equals, hashCode, toString` from `Location.java`
- calls `createWriter` from `PrettyPrint.java`
- calls `createWriter` from `WriterConfig.java`
- calls `flush, write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write, writeTo` from `JsonValue_Test.java`

**JsonWriter.java** depends on:
- calls `write` from `JsonRunner.java`
- calls `write` from `JsonArray.java`
- calls `write` from `JsonLiteral.java`
- calls `write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `write` from `JsonValue.java`
- calls `write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**PrettyPrint.java** depends on:
- calls `write` from `JsonRunner.java`
- calls `write` from `JsonArray.java`
- calls `write` from `JsonLiteral.java`
- calls `write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `write` from `JsonValue.java`
- calls `write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**WriterConfig.java** depends on:
- calls `indentWithSpaces` from `PrettyPrint.java`

**WritingBuffer.java** depends on:
- calls `write` from `JsonRunner.java`
- calls `write` from `JsonArray.java`
- calls `write` from `JsonLiteral.java`
- calls `write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `write` from `JsonValue.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**JsonArray_Test.java** depends on:
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- calls `add, get` from `ExampleArrayListWithHash.java`
- calls `write` from `JsonRunner.java`
- calls `value, values` from `benchmarks.js`
- calls `array, value` from `Json.java`
- calls `add, asArray, equals, get, hasNext, hashCode, isArray, isEmpty, iterator, next, readFrom, remove, set, size, unmodifiableArray, values, write` from `JsonArray.java`
- calls `equals, hashCode, toString, write` from `JsonLiteral.java`
- calls `asInt, equals, hashCode, toString, write` from `JsonNumber.java`
- calls `add, equals, get, hasNext, hashCode, isEmpty, iterator, next, readFrom, remove, set, size, write` from `JsonObject.java`
- calls `equals, hashCode, write` from `JsonString.java`
- calls `asArray, asInt, equals, hashCode, isArray, readFrom, toString, write` from `JsonValue.java`
- calls `writeArrayClose, writeArrayOpen, writeArraySeparator, writeLiteral, writeNumber, writeString` from `JsonWriter.java`
- calls `equals, hashCode, toString` from `Location.java`
- calls `writeArrayClose, writeArrayOpen, writeArraySeparator` from `PrettyPrint.java`
- calls `write` from `WritingBuffer.java`
- calls `asInt, write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`
- calls `writeLiteral, writeNumber` from `JsonWriter_Test.java`
- calls `array` from `Json_Test.java`
- calls `assertException, serializeAndDeserialize` from `TestUtil.java`

**JsonLiteral_Test.java** depends on:
- `import static com.eclipsesource.json.Json.*;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- calls `add, get` from `ExampleArrayListWithHash.java`
- calls `write` from `JsonRunner.java`
- calls `value` from `benchmarks.js`
- calls `value` from `Json.java`
- calls `add, equals, get, write` from `JsonArray.java`
- calls `equals, isBoolean, isFalse, isNull, isTrue, toString, write` from `JsonLiteral.java`
- calls `equals, toString, write` from `JsonNumber.java`
- calls `add, equals, get, write` from `JsonObject.java`
- calls `equals, write` from `JsonString.java`
- calls `equals, isBoolean, isFalse, isNull, isTrue, toString, write` from `JsonValue.java`
- calls `writeLiteral` from `JsonWriter.java`
- calls `equals, toString` from `Location.java`
- calls `write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`
- calls `writeLiteral` from `JsonWriter_Test.java`
- calls `serializeAndDeserialize` from `TestUtil.java`

**JsonNumber_Test.java** depends on:
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- calls `write` from `JsonRunner.java`
- calls `equals, hashCode, write` from `JsonArray.java`
- calls `equals, hashCode, toString, write` from `JsonLiteral.java`
- calls `asDouble, asFloat, asInt, asLong, equals, hashCode, isNumber, toString, write` from `JsonNumber.java`
- calls `equals, hashCode, write` from `JsonObject.java`
- calls `equals, hashCode, write` from `JsonString.java`
- calls `asDouble, asFloat, asInt, asLong, equals, hashCode, isNumber, toString, write` from `JsonValue.java`
- calls `equals, hashCode, toString` from `Location.java`
- calls `write` from `WritingBuffer.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`
- calls `assertException, serializeAndDeserialize` from `TestUtil.java`

**JsonObject_Test.java** depends on:
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- `import com.eclipsesource.json.JsonObject.HashIndexTable;`
- `import com.eclipsesource.json.JsonObject.Member;`
- calls `add, get, indexOf` from `ExampleArrayListWithHash.java`
- calls `getName` from `CaliperRunner.java`
- calls `write` from `JsonRunner.java`
- calls `names` from `benchmarks.js`
- calls `getValue, object` from `Json.java`
- calls `add, equals, get, hasNext, hashCode, isEmpty, iterator, next, readFrom, remove, set, size, write` from `JsonArray.java`
- calls `equals, hashCode, toString, write` from `JsonLiteral.java`
- calls `asInt, equals, hashCode, toString, write` from `JsonNumber.java`
- calls `add, asObject, contains, equals, get, getBoolean, getDouble, getFloat, getInt, getLong, getName, getString, getValue, hasNext, hashCode, indexOf, isEmpty, isObject, iterator, merge, names, next, readFrom, remove, set, size, unmodifiableObject, write` from `JsonObject.java`
- calls `equals, hashCode, write` from `JsonString.java`
- calls `asInt, asObject, equals, hashCode, isObject, readFrom, toString, write` from `JsonValue.java`
- calls `writeLiteral, writeMemberName, writeMemberSeparator, writeNumber, writeObjectClose, writeObjectOpen, writeObjectSeparator, writeString` from `JsonWriter.java`
- calls `equals, hashCode, toString` from `Location.java`
- calls `writeMemberSeparator, writeObjectClose, writeObjectOpen, writeObjectSeparator` from `PrettyPrint.java`
- calls `write` from `WritingBuffer.java`
- calls `asInt, write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`
- calls `writeLiteral, writeNumber` from `JsonWriter_Test.java`
- calls `object` from `Json_Test.java`
- calls `assertException, serializeAndDeserialize` from `TestUtil.java`

**JsonParser_Test.java** depends on:
- `import static com.eclipsesource.json.Json.parse;`
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import com.eclipsesource.json.Json.DefaultHandler;`
- `import com.eclipsesource.json.TestUtil.RunnableEx;`
- calls `add` from `ExampleArrayListWithHash.java`
- calls `join` from `CaliperRunner.java`
- calls `getValue, parse` from `Json.java`
- calls `add, isArray` from `JsonArray.java`
- calls `getLocation` from `JsonHandler.java`
- calls `toString` from `JsonLiteral.java`
- calls `asDouble, asFloat, asInt, asLong, toString` from `JsonNumber.java`
- calls `add, getValue` from `JsonObject.java`
- calls `getLocation, parse` from `JsonParser.java`
- calls `asString` from `JsonString.java`
- calls `asDouble, asFloat, asInt, asLong, asString, isArray, toString, valueOf` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `getLocation` from `ParseException.java`
- calls `isArray` from `JsonArray_Test.java`
- calls `asDouble, asFloat, asInt, asLong` from `JsonNumber_Test.java`
- calls `asString` from `JsonString_Test.java`
- calls `assertException` from `TestUtil.java`

**JsonString_Test.java** depends on:
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- calls `write` from `JsonRunner.java`
- calls `equals, hashCode, write` from `JsonArray.java`
- calls `equals, hashCode, toString, write` from `JsonLiteral.java`
- calls `equals, hashCode, toString, write` from `JsonNumber.java`
- calls `equals, hashCode, write` from `JsonObject.java`
- calls `asString, equals, hashCode, isString, write` from `JsonString.java`
- calls `asString, equals, hashCode, isString, toString, write` from `JsonValue.java`
- calls `equals, hashCode, toString` from `Location.java`
- calls `write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonValue_Test.java`
- calls `assertException, serializeAndDeserialize` from `TestUtil.java`

**JsonValue_Test.java** depends on:
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import com.eclipsesource.json.TestUtil.RunnableEx;`
- calls `value` from `benchmarks.js`
- calls `value` from `Json.java`
- calls `asArray, isArray, readFrom` from `JsonArray.java`
- calls `asBoolean, isBoolean, isFalse, isNull, isTrue, toString` from `JsonLiteral.java`
- calls `asDouble, asFloat, asInt, asLong, isNumber, toString` from `JsonNumber.java`
- calls `asObject, isObject, readFrom` from `JsonObject.java`
- calls `asString, isString` from `JsonString.java`
- calls `asArray, asBoolean, asDouble, asFloat, asInt, asLong, asObject, asString, isArray, isBoolean, isFalse, isNull, isNumber, isObject, isString, isTrue, readFrom, toString, valueOf, writeTo` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `close` from `WritingBuffer.java`
- calls `asArray, isArray` from `JsonArray_Test.java`
- calls `isBoolean, isFalse, isNull, isTrue` from `JsonLiteral_Test.java`
- calls `asDouble, asFloat, asInt, asLong, isNumber` from `JsonNumber_Test.java`
- calls `asObject, isObject` from `JsonObject_Test.java`
- calls `asString, isString` from `JsonString_Test.java`
- calls `assertException` from `TestUtil.java`

**JsonWriter_Test.java** depends on:
- calls `toString` from `JsonLiteral.java`
- calls `toString` from `JsonNumber.java`
- calls `toString, valueOf` from `JsonValue.java`
- calls `writeArrayClose, writeArrayOpen, writeArraySeparator, writeLiteral, writeMemberName, writeMemberSeparator, writeNumber, writeObjectClose, writeObjectOpen, writeObjectSeparator, writeString` from `JsonWriter.java`
- calls `toString` from `Location.java`
- calls `writeArrayClose, writeArrayOpen, writeArraySeparator, writeMemberSeparator, writeObjectClose, writeObjectOpen, writeObjectSeparator` from `PrettyPrint.java`

**Json_Test.java** depends on:
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import com.eclipsesource.json.TestUtil.RunnableEx;`
- calls `add` from `ExampleArrayListWithHash.java`
- calls `value` from `benchmarks.js`
- calls `array, object, parse, value` from `Json.java`
- calls `add` from `JsonArray.java`
- calls `isFalse, isNull, isTrue, toString` from `JsonLiteral.java`
- calls `toString` from `JsonNumber.java`
- calls `add` from `JsonObject.java`
- calls `parse` from `JsonParser.java`
- calls `asString` from `JsonString.java`
- calls `asString, isFalse, isNull, isTrue, toString` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `array` from `JsonArray_Test.java`
- calls `isFalse, isNull, isTrue` from `JsonLiteral_Test.java`
- calls `object` from `JsonObject_Test.java`
- calls `asString` from `JsonString_Test.java`
- calls `assertException` from `TestUtil.java`

**ParseException_Test.java** depends on:
- calls `getLocation` from `JsonHandler.java`
- calls `getLocation` from `JsonParser.java`
- calls `getColumn, getLine, getLocation, getOffset` from `ParseException.java`

**PrettyPrint_Test.java** depends on:
- `import static com.eclipsesource.json.PrettyPrint.*;`
- calls `add` from `ExampleArrayListWithHash.java`
- calls `add` from `JsonArray.java`
- calls `toString` from `JsonLiteral.java`
- calls `toString` from `JsonNumber.java`
- calls `add, contains` from `JsonObject.java`
- calls `toString, writeTo` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `createWriter, indentWithSpaces, indentWithTabs, singleLine` from `PrettyPrint.java`
- calls `createWriter` from `WriterConfig.java`
- calls `writeTo` from `JsonValue_Test.java`

**TestUtil.java** depends on:
- calls `getName` from `CaliperRunner.java`
- calls `getName, readObject` from `JsonObject.java`
- calls `readObject` from `JsonParser.java`
- calls `run` from `JsonArray_Test.java`
- calls `run` from `JsonNumber_Test.java`
- calls `run` from `JsonObject_Test.java`
- calls `run` from `JsonParser_Test.java`
- calls `run` from `JsonString_Test.java`
- calls `run` from `JsonValue_Test.java`
- calls `run` from `Json_Test.java`

**WritingBuffer_Test.java** depends on:
- calls `write` from `JsonRunner.java`
- calls `write` from `JsonArray.java`
- calls `toString, write` from `JsonLiteral.java`
- calls `toString, write` from `JsonNumber.java`
- calls `write` from `JsonObject.java`
- calls `write` from `JsonString.java`
- calls `toString, write` from `JsonValue.java`
- calls `toString` from `Location.java`
- calls `flush, write` from `WritingBuffer.java`
- calls `write` from `JsonNumber_Test.java`
- calls `write` from `JsonString_Test.java`
- calls `write` from `JsonValue_Test.java`

**Mocking_Test.java** depends on:
- `import com.eclipsesource.json.JsonArray;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.JsonValue;`
- `import com.eclipsesource.json.ParseException;`

