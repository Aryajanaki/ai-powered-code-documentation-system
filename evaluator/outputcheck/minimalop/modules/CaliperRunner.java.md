# CaliperRunner.java

**Path:** `CaliperRunner.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import java.io.BufferedReader;`
- `import java.io.File;`
- `import java.io.FileInputStream;`
- `import java.io.FileOutputStream;`
- `import java.io.IOException;`
- `import java.io.InputStream;`
- `import java.io.InputStreamReader;`
- `import java.io.OutputStreamWriter;`
- `import java.io.UnsupportedEncodingException;`
- `import java.util.ArrayList;`
- `import java.util.Arrays;`
- `import java.util.LinkedHashMap;`
- `import java.util.List;`
- `import java.util.Map;`
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.google.caliper.Arguments;`
- `import com.google.caliper.Benchmark;`
- `import com.google.caliper.Runner;`
- `import com.google.caliper.UserException;`
- `import com.google.caliper.UserException.DisplayUsageException;`

## Member Variables

### CaliperRunner
- **benchmark** `Class<? extends Benchmark>`
- **resultsFile** `File`

## Functions

### CaliperRunner

#### CaliperRunner
- **Intent:** The CaliperRunner class is a Java utility that helps in running benchmarks by providing an entry point where the necessary parameters are specified. It takes a benchmark class as input and returns an instance of the constructor, which is used to execute the benchmarks. The getResultsFile method is called to obtain the file size of the results, and the code style is partially documented, indicating that some parts may need more explanation or documentation.
- **Parameters:** Class<? extends Benchmark> benchmark
- **Returns:** constructor
- **Calls:** getResultsFile
- **Variables:** None

#### addParameterDefault
- **Intent:** The addParameterDefault function in the CaliperRunner class adds a default parameter value for a method when invoked. This function is responsible for setting up parameters with predefined values before calling the method being tested, ensuring that test runs are consistent across different scenarios without manual intervention.
- **Parameters:** String name, String... values
- **Returns:** void
- **Calls:** None
- **Variables:** displaced

#### exec
- **Intent:** The exec method in the CaliperRunner class is used to execute external programs or scripts specified by the input arguments (args) and handle their output. It involves calling methods like safeRun, createJsonFile, and copyHtmlResources for execution, while also managing the exit code of the executed program and possibly writing a JSON file with its size.
- **Parameters:** String[] args
- **Returns:** void
- **Calls:** safeRun, createJsonFile, copyHtmlResources
- **Variables:** exitCode

#### getResultsFile
- **Intent:** The getResultsFile method in the CaliperRunner class retrieves a file that stores results for testing. It involves calling methods like getName, checking if the file exists using exists, and then returning the file object. The code uses basic practices such as partially documenting the methods with comments, which helps in understanding their functionality.
- **Parameters:** None
- **Returns:** File
- **Calls:** getName, exists
- **Variables:** file, i

#### getName
- **Intent:** The getName method in the CaliperRunner class returns a string representing the name of the CaliperRunner. It is typically used to identify or differentiate instances of this class from others within a system.
- **Parameters:** None
- **Returns:** String
- **Calls:** None
- **Variables:** name

#### createJsonFile
- **Intent:** The createJsonFile method in the CaliperRunner class is responsible for generating a JSON file containing the results of Caliper tests. It performs several steps such as converting objects to strings, parsing them into JSON format, reading from an input file, and finally writing the resulting JSON data to a specified output file.
- **Parameters:** None
- **Returns:** void
- **Calls:** asObject, parse, readFromFile, toString, getResults, writeToFile
- **Variables:** caliperJson, resultsJson

#### adjustArgs
- **Intent:** The adjustArgs function in the CaliperRunner class takes an array of strings as input parameters and returns a new array containing the modified arguments. It performs several operations on the input args, including adding a default value if it is not present, parsing any arguments that can be parsed into specific types, and joining them back together into a single string for output. The function also handles various exceptions such as ClassCastException when attempting to parse an argument into the expected type and FileNotFoundException if a file cannot be found. The function uses several helper methods such as add, getName, asList, parse, join, getValue, addAll, toArray, entrySet, containsKey, getUserParameters, getKey, getSaveResultsFile, and getAbsolutePath to perform its operations.
- **Parameters:** String[] args
- **Returns:** String[]
- **Calls:** add, getName, asList, parse, join, getValue
- **Variables:** adjustedArgs, parsed, paramDefault

#### copyHtmlResources
- **Intent:** The copyHtmlResources method in the CaliperRunner class copies HTML resources to a specified parent directory. It uses the copyResource method from another class and has a medium size, with some parts of the code left unexplained or partially documented.
- **Parameters:** File parent
- **Returns:** void
- **Calls:** copyResource
- **Variables:** None

#### copyResource
- **Intent:** The copyResource method in the CaliperRunner class is used to copy a resource from the specified directory to a new file. It takes two parameters: a string representing the name of the resource and a File object representing the parent directory where the new file will be created. The method returns void, indicating that it does not return any value. It calls other methods such as exists, writeToFile, and readResource to perform these operations. The size of the files involved is medium, and the code style follows partially-documented guidelines.
- **Parameters:** String name, File parent
- **Returns:** void
- **Calls:** exists, writeToFile, readResource
- **Variables:** file

#### safeRun
- **Intent:** The safeRun method in the CaliperRunner class takes an array of strings as parameters, runs a Caliper measurement, adjusts arguments based on these parameters, and then displays the results.
- **Parameters:** String[] args
- **Returns:** int
- **Calls:** run, adjustArgs
- **Variables:** None

#### writeToFile
- **Intent:** The writeToFile function in the CaliperRunner class writes a string to a file.
- **Parameters:** String string, File file
- **Returns:** void
- **Calls:** write, close
- **Variables:** writer

#### readFromFile
- **Intent:** The readFromFile function in the CaliperRunner class reads a text file from disk and returns its content as a string. The function uses the FileInputStream to open the file, reads its contents using readContent, closes the file with close, and does not modify any variables other than inputStream.
- **Parameters:** File file
- **Returns:** String
- **Calls:** readContent, close
- **Variables:** inputStream

#### readContent
- **Intent:** The readContent method in the CaliperRunner class reads from an input stream and converts it into a string using the specified character set. It then calls the toString method to convert the result to a string representation. The method uses the readLine and append methods to parse the input stream line by line and construct the final string output.
- **Parameters:** InputStream inputStream, String charset
- **Returns:** String
- **Calls:** toString
- **Variables:** reader, builder, line

#### join
- **Intent:** The join method in the CaliperRunner class concatenates the elements of an array into a single string with a specified separator between each element.
- **Parameters:** String[] parts, String glue
- **Returns:** String
- **Calls:** toString
- **Variables:** buffer, i

## Internal Call Relationships
- `CaliperRunner -> getResultsFile`
- `exec -> safeRun`
- `exec -> createJsonFile`
- `exec -> copyHtmlResources`
- `getResultsFile -> getName`
- `getResultsFile -> exists`
- `createJsonFile -> asObject`
- `createJsonFile -> parse`
- `createJsonFile -> readFromFile`
- `createJsonFile -> toString`
- `createJsonFile -> getResults`
- `createJsonFile -> writeToFile`
- `adjustArgs -> add`
- `adjustArgs -> getName`
- `adjustArgs -> asList`
- `adjustArgs -> parse`
- `adjustArgs -> join`
- `adjustArgs -> getValue`
- `copyHtmlResources -> copyResource`
- `copyResource -> exists`
- `copyResource -> writeToFile`
- `copyResource -> readResource`
- `safeRun -> run`
- `safeRun -> adjustArgs`
- `writeToFile -> write`
- `writeToFile -> close`
- `readFromFile -> readContent`
- `readFromFile -> close`
- `readContent -> toString`
- `join -> toString`

## Entry Points
> These functions are never called from anywhere in the project.

- `CaliperRunner`

## Exported Functions
> Not called within this file but used by other files in the project.

- `addParameterDefault`
- `exec`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `toString` — called by 3 function(s)
- `getName` — called by 2 function(s)
- `exists` — called by 2 function(s)
- `parse` — called by 2 function(s)
- `writeToFile` — called by 2 function(s)

## Longest Execution Path
- `exec → safeRun → adjustArgs → getName`

