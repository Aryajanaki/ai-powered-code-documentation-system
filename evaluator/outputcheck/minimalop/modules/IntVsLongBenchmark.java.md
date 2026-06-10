# IntVsLongBenchmark.java

**Path:** `IntVsLongBenchmark.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonValue;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.google.caliper.SimpleBenchmark;`

## Functions

### IntVsLongBenchmark

#### timeValueOfInt
- **Intent:** The constructor initializes a new IntVsLongBenchmark instance.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** checkValue, value
- **Variables:** i

#### timeValueOfLong
- **Intent:** The timeValueOfInt function measures the execution time of checkValue with 5 repetitions, and it returns void. This is called from the main method.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** checkValue, value
- **Variables:** i

#### checkValue
- **Intent:** The checkValue function takes a JsonValue object as input, compares it with the current value in the loop, and prints a message indicating whether they are equal or not.
- **Parameters:** JsonValue value
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### main
- **Intent:** The main function executes the exec method, which calls both timeValueOfInt and checkValue.
- **Parameters:** String[] args
- **Returns:** void
- **Calls:** exec
- **Variables:** None

## Internal Call Relationships
- `timeValueOfInt -> checkValue`
- `timeValueOfInt -> value`
- `timeValueOfLong -> checkValue`
- `timeValueOfLong -> value`
- `main -> exec`

## Entry Points
> These functions are never called from anywhere in the project.

- `timeValueOfInt`
- `timeValueOfLong`
- `main`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `checkValue` — called by 2 function(s)
- `value` — called by 2 function(s)
- `exec` — called by 1 function(s)

## Longest Execution Path
- `timeValueOfInt → checkValue`

