# DoubleBufferingBenchmark.java

**Path:** `DoubleBufferingBenchmark.java`

**Language:** Java

## Imports
- `import java.io.BufferedWriter;`
- `import java.io.ByteArrayOutputStream;`
- `import java.io.IOException;`
- `import java.io.OutputStreamWriter;`
- `import java.io.Writer;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.google.caliper.Param;`
- `import com.google.caliper.SimpleBenchmark;`

## Member Variables

### DoubleBufferingBenchmark
- **n** `int`

## Functions

### DoubleBufferingBenchmark

#### timePlainWriter
- **Intent:** EXACTLY timePlainWriter initializes a new DoubleBufferingBenchmark instance with the specified number of repetitions.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** writeToWriter, close, size
- **Variables:** i, output, writer

#### timeBufferedWriter
- **Intent:** EXACTLY timeBufferedWriter initializes a new DoubleBufferingBenchmark instance with the specified number of repetitions.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** writeToWriter, close, size
- **Variables:** i, output, writer

#### timeDoubleBufferedWriter
- **Intent:** EXACTLY timeDoubleBufferedWriter initializes a new DoubleBufferingBenchmark instance with the specified number of repetitions.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** writeToWriter, close, size
- **Variables:** i, output, writer

#### writeToWriter
- **Intent:** EXACTLY writeToWriter writes the current value of i to the provided Writer object.
- **Parameters:** Writer writer
- **Returns:** void
- **Calls:** write
- **Variables:** i

#### main
- **Intent:** EXACTLY main adds default parameters and executes the benchmark execution process in the DoubleBufferingBenchmark class.
- **Parameters:** String[] rgs
- **Returns:** void
- **Calls:** addParameterDefault, exec
- **Variables:** runner

## Internal Call Relationships
- `timePlainWriter -> writeToWriter`
- `timePlainWriter -> close`
- `timePlainWriter -> size`
- `timeBufferedWriter -> writeToWriter`
- `timeBufferedWriter -> close`
- `timeBufferedWriter -> size`
- `timeDoubleBufferedWriter -> writeToWriter`
- `timeDoubleBufferedWriter -> close`
- `timeDoubleBufferedWriter -> size`
- `writeToWriter -> write`
- `main -> addParameterDefault`
- `main -> exec`

## Entry Points
> These functions are never called from anywhere in the project.

- `timePlainWriter`
- `timeBufferedWriter`
- `timeDoubleBufferedWriter`
- `main`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `writeToWriter` — called by 3 function(s)
- `close` — called by 3 function(s)
- `size` — called by 3 function(s)
- `write` — called by 1 function(s)
- `addParameterDefault` — called by 1 function(s)

## Longest Execution Path
- `timePlainWriter → writeToWriter → write`

