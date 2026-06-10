# BufferedWriterBenchmark.java

**Path:** `BufferedWriterBenchmark.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.performancetest.resources.Resources.readResource;`
- `import java.io.BufferedWriter;`
- `import java.io.ByteArrayOutputStream;`
- `import java.io.IOException;`
- `import java.io.OutputStreamWriter;`
- `import java.io.Writer;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunner;`
- `import com.eclipsesource.json.performancetest.jsonrunners.JsonRunnerFactory;`
- `import com.google.caliper.Param;`
- `import com.google.caliper.SimpleBenchmark;`

## Member Variables

### BufferedWriterBenchmark
- **runner** `JsonRunner`
- **json** `String`
- **model** `Object`
- **input** `String`
- **parser** `String`

## Functions

### BufferedWriterBenchmark

#### setUp
- **Intent:** setUp initializes a new BufferedWriterBenchmark instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** readResource, findByName, readFromString
- **Variables:** None

#### timeWriter
- **Intent:** timeWriter executes the write operation in BufferedWriterBenchmark for a specified number of repetitions, measuring the time taken.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** writeToWriter, close, size
- **Variables:** i, output, writer

#### timeBufferedWriter
- **Intent:** timeBufferedWriter performs the same operations but uses a BufferedReader instead of a PrintWriter.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** writeToWriter, close, size
- **Variables:** i, output, writer

#### main
- **Intent:** main sets up and executes the benchmark by adding parameters and running the specified command line arguments.
- **Parameters:** String[] args
- **Returns:** void
- **Calls:** addParameterDefault, exec
- **Variables:** runner

## Internal Call Relationships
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

## Entry Points
> These functions are never called from anywhere in the project.

- `setUp`
- `timeWriter`
- `timeBufferedWriter`
- `main`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `writeToWriter` — called by 2 function(s)
- `close` — called by 2 function(s)
- `size` — called by 2 function(s)
- `readResource` — called by 1 function(s)
- `findByName` — called by 1 function(s)

## Longest Execution Path
- `setUp → readResource`

