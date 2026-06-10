# ListVsHashLookupBenchmark.java

**Path:** `ListVsHashLookupBenchmark.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import java.util.ArrayList;`
- `import java.util.HashMap;`
- `import java.util.List;`
- `import java.util.Map;`
- `import com.eclipsesource.json.performancetest.caliper.CaliperRunner;`
- `import com.google.caliper.Param;`
- `import com.google.caliper.SimpleBenchmark;`

## Member Variables

### ListVsHashLookupBenchmark
- **size** `int`
- **names** `String[]`
- **arrayList** `List<String>`
- **hashedList32** `List<String>`
- **hashedList64** `ExampleArrayListWithHash`
- **hashedList128** `ExampleArrayListWithHash`
- **hashMap** `Map<String, Integer>`

## Functions

### ListVsHashLookupBenchmark

#### setUp
- **Intent:** The setUp method initializes a new instance of ListVsHashLookupBenchmark.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, valueOf
- **Variables:** index

#### timeFillArrayList
- **Intent:** The timeFillArrayList method executes the benchmark by filling an ArrayList with random data.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** add
- **Variables:** r, index

#### timeFillArrayListWithHash32
- **Intent:** The timeFillArrayListWithHash32, timeFillArrayListWithHash64, and timeFillArrayListWithHash128 methods fill an ArrayList with different hash functions.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** add
- **Variables:** r, index

#### timeFillArrayListWithHash64
- **Intent:** The timeLookupArrayList and timeLookupArrayListWithHash32, timeLookupArrayListWithHash64, and timeLookupArrayListWithHash128 methods execute the benchmark by looking up random data in the lists.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** add
- **Variables:** r, index

#### timeFillArrayListWithHash128
- **Intent:** The timeLookupHashMap method executes the benchmark by getting random data from a HashMap.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** add
- **Variables:** r, index

#### timeFillHashMap
- **Intent:** The checkIndex method checks if an index is within the bounds of an ArrayList or HashMap.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** valueOf
- **Variables:** r, index

#### timeLookupArrayList
- **Intent:** The main method initializes parameters and runs the benchmarks using the addParameterDefault and exec methods.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** checkIndex, indexOf
- **Variables:** r, index

#### timeLookupArrayListWithHash32
- **Intent:** timeLookupArrayListWithHash32 is a method in the ListVsHashLookupBenchmark class that simulates looking up elements in an ArrayList with a hash-based approach over multiple repetitions. It does so by iterating through each repetition, calling the checkIndex and indexOf methods to determine the performance of both the ArrayList and hash lookup strategies.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** checkIndex, indexOf
- **Variables:** r, index

#### timeLookupArrayListWithHash64
- **Intent:** The timeLookupArrayListWithHash64 method is used to measure the performance of an ArrayList lookup with a hash-based index generation technique, providing a benchmark for the efficiency of different data structures in Java. It takes an integer parameter representing the number of repetitions for the benchmark, and returns void without any explicit return values or side effects. The method calls specific helper methods like checkIndex and indexOf to perform the actual lookups and measure their execution time over multiple iterations.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** checkIndex, indexOf
- **Variables:** r, index

#### timeLookupArrayListWithHash128
- **Intent:** The timeLookupArrayListWithHash128 method measures the performance of an ArrayList implementation with a specific hash function by executing a loop of repetitions. It uses the provided index value to locate elements within the array and records the time taken for each operation.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** checkIndex, indexOf
- **Variables:** r, index

#### timeLookupHashMap
- **Intent:** The timeLookupHashMap function is a method in the ListVsHashLookupBenchmark class that tests the performance of various data structures such as lists and hash maps. It takes an integer parameter representing the number of repetitions to be performed, and does not return any value. The function calls three other methods: checkIndex, get, and intValue. The variable r is used to store a random index for testing, and index is initialized to 0.
- **Parameters:** int reps
- **Returns:** void
- **Calls:** checkIndex, get
- **Variables:** r, index

#### checkIndex
- **Intent:** The checkIndex method in the ListVsHashLookupBenchmark class checks if a given index is valid within the bounds of the list or hash set being tested. It takes two parameters, both integers representing an expected and actual index. If the actual index falls outside the acceptable range for the object type (List or HashSet), it raises an assertion error to indicate that there was an issue with the index's validity. This function is crucial for ensuring that the operations within the benchmark do not access out-of-bounds indices, which could lead to exceptions or incorrect results.
- **Parameters:** int expected, int actual
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### main
- **Intent:** The main method in the ListVsHashLookupBenchmark class is where the execution of the program begins. It is a static method that takes an array of strings as parameters and returns void, which means it does not produce any output. The addParameterDefault and exec methods are called within the main method to set default parameters and execute the benchmarking process, respectively.
- **Parameters:** String[] args
- **Returns:** void
- **Calls:** addParameterDefault, exec
- **Variables:** runner

## Internal Call Relationships
- `setUp -> add`
- `setUp -> valueOf`
- `timeFillArrayList -> add`
- `timeFillArrayListWithHash32 -> add`
- `timeFillArrayListWithHash64 -> add`
- `timeFillArrayListWithHash128 -> add`
- `timeFillHashMap -> valueOf`
- `timeLookupArrayList -> checkIndex`
- `timeLookupArrayList -> indexOf`
- `timeLookupArrayListWithHash32 -> checkIndex`
- `timeLookupArrayListWithHash32 -> indexOf`
- `timeLookupArrayListWithHash64 -> checkIndex`
- `timeLookupArrayListWithHash64 -> indexOf`
- `timeLookupArrayListWithHash128 -> checkIndex`
- `timeLookupArrayListWithHash128 -> indexOf`
- `timeLookupHashMap -> checkIndex`
- `timeLookupHashMap -> get`
- `main -> addParameterDefault`
- `main -> exec`

## Entry Points
> These functions are never called from anywhere in the project.

- `setUp`
- `timeFillArrayList`
- `timeFillArrayListWithHash32`
- `timeFillArrayListWithHash64`
- `timeFillArrayListWithHash128`
- `timeFillHashMap`
- `timeLookupArrayList`
- `timeLookupArrayListWithHash32`
- `timeLookupArrayListWithHash64`
- `timeLookupArrayListWithHash128`
- `timeLookupHashMap`
- `main`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `add` — called by 5 function(s)
- `checkIndex` — called by 5 function(s)
- `indexOf` — called by 4 function(s)
- `valueOf` — called by 2 function(s)
- `get` — called by 1 function(s)

## Longest Execution Path
- `setUp → add`

