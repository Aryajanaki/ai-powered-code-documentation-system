# ReadWriteMicroBenchmark.java

**Path:** `ReadWriteMicroBenchmark.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import java.io.IOException;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`
- `import com.google.caliper.Param;`
- `import com.google.caliper.SimpleBenchmark;`

## Member Variables

### ReadWriteMicroBenchmark
- **runner** `JsonRunner`
- **json** `String`
- **jsonBytes** `byte[]`
- **model** `Object`
- **input** `String`
- **parser** `String`

## Functions

### ReadWriteMicroBenchmark

#### setUp
- **Intent:** The setUp function initializes a new ReadWriteMicroBenchmark instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** readResource, findByName, readFromString
- **Variables:** None

#### timeReadFromString
- **Intent:** The timeReadFromString function measures the time taken to read data from a string file using readFromString.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** readFromString
- **Variables:** i, model

#### timeReadFromByteArray
- **Intent:** The timeReadFromByteArray function measures the time taken to read data from a byte array using readFromByteArray.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** readFromByteArray
- **Variables:** i, model

#### timeWriteToString
- **Intent:** The timeWriteToString function measures the time taken to write data from a string to a file using writeToString.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** writeToString
- **Variables:** i, string

#### timeWriteToByteArray
- **Intent:** The timeWriteToByteArray function measures the time taken to write data from a byte array to a file using writeToByteArray.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** writeToByteArray
- **Variables:** i, byteArray

#### main
- **Intent:** The main function initializes a runner and executes it with command-line arguments, calling the addParameterDefault and exec functions.
- **Parameters:** String[] args
- **Returns:** void
- **Calls:** addParameterDefault, exec
- **Variables:** runner

## Internal Call Relationships
- `setUp -> readResource`
- `setUp -> findByName`
- `setUp -> readFromString`
- `timeReadFromString -> readFromString`
- `timeReadFromByteArray -> readFromByteArray`
- `timeWriteToString -> writeToString`
- `timeWriteToByteArray -> writeToByteArray`
- `main -> addParameterDefault`
- `main -> exec`

## Entry Points
> These functions are never called from anywhere in the project.

- `setUp`
- `timeReadFromString`
- `timeReadFromByteArray`
- `timeWriteToString`
- `timeWriteToByteArray`
- `main`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `readFromString` — called by 2 function(s)
- `readResource` — called by 1 function(s)
- `findByName` — called by 1 function(s)
- `readFromByteArray` — called by 1 function(s)
- `writeToString` — called by 1 function(s)

## Longest Execution Path
- `setUp → readResource`

