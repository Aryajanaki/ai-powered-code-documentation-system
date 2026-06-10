# CaliperResultsPreprocessor.java

**Path:** `CaliperResultsPreprocessor.java`

**Language:** Java

## Imports
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonArray;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.JsonValue;`

## Member Variables

### CaliperResultsPreprocessor
- **results** `JsonObject`

## Functions

### CaliperResultsPreprocessor

#### CaliperResultsPreprocessor
- **Intent:** The CaliperResultsPreprocessor class is designed to preprocess the JSON results returned by a Caliper performance measurement tool, ensuring that the data conforms to expected standards and structures before processing further.
- **Parameters:** JsonObject results
- **Returns:** constructor
- **Calls:** transformResults
- **Variables:** None

#### getResults
- **Intent:** The getResults function in the CaliperResultsPreprocessor class returns a JSON object representing the collected test results. It's moderately sized and uses clear, well-documented code. The output is crucial for being shared with other modules in the project.
- **Parameters:** None
- **Returns:** JsonObject
- **Calls:** None
- **Variables:** None

#### transformResults
- **Intent:** The transformResults function takes a JSON object representing Caliper results as input and returns a new JSON object with the Caliper measurements transformed according to specific rules. It calls various helper methods to extract essential information such as simple names, environments, and measurements from the original data. This method is crucial for preparing the results for further analysis or reporting in applications that require specific formatting of measurement data.
- **Parameters:** JsonObject caliperResults
- **Returns:** JsonObject
- **Calls:** add, extractSimpleName, extractEnvironment, extractMeasurements
- **Variables:** None

#### extractBenchmarkName
- **Intent:** The extractBenchmarkName method takes a JSON object containing Caliper results and extracts the benchmark name from it. It returns a JSON value representing the extracted benchmark name, which is useful for further processing or reporting in test scenarios.
- **Parameters:** JsonObject caliperResults
- **Returns:** JsonValue
- **Calls:** get, asObject
- **Variables:** None

#### extractSimpleName
- **Intent:** The extractSimpleName function takes a JSON object representing Caliper results and extracts the base name of a specific file from it. It replaces any leading paths or prefixes with an empty string, effectively simplifying the filename to its basic name without directories.
- **Parameters:** JsonObject caliperResults
- **Returns:** JsonValue
- **Calls:** asString, get, asObject, value
- **Variables:** name

#### extractTimestamp
- **Intent:** The extractTimestamp method in the CaliperResultsPreprocessor class takes a JSON object representing Caliper results as input and returns a JSON value containing the timestamp associated with those results.
- **Parameters:** JsonObject caliperResults
- **Returns:** JsonValue
- **Calls:** get, asObject
- **Variables:** None

#### extractEnvironment
- **Intent:** The 'extractEnvironment' function in the CaliperResultsPreprocessor class takes a JSON object representing Caliper results and extracts various environment details such as benchmark names and timestamps. It uses helper methods like asObject, get, add, extractBenchmarkName, and extractTimestamp to retrieve and process the necessary data from the input JSON.
- **Parameters:** JsonObject caliperResults
- **Returns:** JsonValue
- **Calls:** asObject, get, add, extractBenchmarkName, extractTimestamp
- **Variables:** details

#### extractMeasurements
- **Intent:** The extractMeasurements function takes a JSON object containing calibration results and converts it into a JSON array of individual measurements. It retrieves various data from the input JSON using methods like asArray, get, asObject, and add. The function also extracts specific measurements using the extractMeasurement method, which is likely part of another class within the same package.
- **Parameters:** JsonObject caliperResults
- **Returns:** JsonArray
- **Calls:** asArray, get, asObject, add, extractMeasurement
- **Variables:** result, measurements, measurement

#### extractMeasurement
- **Intent:** The extractMeasurement function takes a JSON object representing a measurement and returns an updated version of that object with additional information extracted.
- **Parameters:** JsonObject measurement
- **Returns:** JsonObject
- **Calls:** asObject, get, add, extractTimes, asArray
- **Variables:** times

#### extractTimes
- **Intent:** The extractTimes function in the CaliperResultsPreprocessor class takes an array of JsonArray objects representing measurements and processes them to return a JsonValue containing the extracted times. It uses the add, get, and asObject methods from other classes within the same package or their respective libraries, demonstrating good code organization and modularity. The function is well-documented with comments explaining its purpose, parameters, and output type.
- **Parameters:** JsonArray measurements
- **Returns:** JsonValue
- **Calls:** add, get, asObject
- **Variables:** result, measurement

## Internal Call Relationships
- `CaliperResultsPreprocessor -> transformResults`
- `transformResults -> add`
- `transformResults -> extractSimpleName`
- `transformResults -> extractEnvironment`
- `transformResults -> extractMeasurements`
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
- `extractEnvironment -> extractBenchmarkName`
- `extractEnvironment -> extractTimestamp`
- `extractMeasurements -> asArray`
- `extractMeasurements -> get`
- `extractMeasurements -> asObject`
- `extractMeasurements -> add`
- `extractMeasurements -> extractMeasurement`
- `extractMeasurement -> asObject`
- `extractMeasurement -> get`
- `extractMeasurement -> add`
- `extractMeasurement -> extractTimes`
- `extractMeasurement -> asArray`
- `extractTimes -> add`
- `extractTimes -> get`
- `extractTimes -> asObject`

## Entry Points
> These functions are never called from anywhere in the project.

- `CaliperResultsPreprocessor`

## Exported Functions
> Not called within this file but used by other files in the project.

- `getResults`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `get` — called by 7 function(s)
- `asObject` — called by 7 function(s)
- `add` — called by 5 function(s)
- `asArray` — called by 2 function(s)
- `transformResults` — called by 1 function(s)

## Longest Execution Path
- `CaliperResultsPreprocessor → transformResults → extractMeasurements → extractMeasurement → extractTimes`

