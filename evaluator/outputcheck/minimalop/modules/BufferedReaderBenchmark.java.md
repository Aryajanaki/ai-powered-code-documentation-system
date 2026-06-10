# BufferedReaderBenchmark.java

**Path:** `BufferedReaderBenchmark.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.performancetest.resources.Resources.getResourceAsStream;`
- `import java.io.BufferedReader;`
- `import java.io.IOException;`
- `import java.io.InputStream;`
- `import java.io.InputStreamReader;`
- `import java.io.Reader;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`
- `import com.google.caliper.Param;`
- `import com.google.caliper.SimpleBenchmark;`

## Member Variables

### BufferedReaderBenchmark
- **runner** `JsonRunner`
- **input** `String`
- **parser** `String`

## Functions

### BufferedReaderBenchmark

#### setUp
- **Intent:** The setUp method in the BufferedReaderBenchmark class initializes a new instance with parameters for testing file access and processing.
- **Parameters:** None
- **Returns:** void
- **Calls:** findByName
- **Variables:** None

#### timeReader
- **Intent:** The timeReader method in the BufferedReaderBenchmark class measures the time it takes to read data from a file when reading multiple times using an input stream and a bufferedReader.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** getResourceAsStream, readFromReader, close
- **Variables:** i, inputStream, reader, model

#### timeBufferedReader
- **Intent:** The timeBufferedReader method in the BufferedReaderBenchmark class measures the time it takes to read data from a file, handling exceptions such as invalid character encodings, with multiple iterations of trying different configurations for efficient I/O operations.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** getResourceAsStream, readFromReader, close
- **Variables:** i, inputStream, reader, model

#### main
- **Intent:** The main method in the BufferedReaderBenchmark class sets up the benchmark runner and executes the benchmarks by calling the exec method with the specified command line arguments.
- **Parameters:** String[] args
- **Returns:** void
- **Calls:** addParameterDefault, exec
- **Variables:** runner

## Internal Call Relationships
- `setUp -> findByName`
- `timeReader -> getResourceAsStream`
- `timeReader -> readFromReader`
- `timeReader -> close`
- `timeBufferedReader -> getResourceAsStream`
- `timeBufferedReader -> readFromReader`
- `timeBufferedReader -> close`
- `main -> addParameterDefault`
- `main -> exec`

## Entry Points
> These functions are never called from anywhere in the project.

- `setUp`
- `timeReader`
- `timeBufferedReader`
- `main`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `getResourceAsStream` — called by 2 function(s)
- `readFromReader` — called by 2 function(s)
- `close` — called by 2 function(s)
- `findByName` — called by 1 function(s)
- `addParameterDefault` — called by 1 function(s)

## Longest Execution Path
- `setUp → findByName`

