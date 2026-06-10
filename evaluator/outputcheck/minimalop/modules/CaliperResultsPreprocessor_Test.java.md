# CaliperResultsPreprocessor_Test.java

**Path:** `CaliperResultsPreprocessor_Test.java`

**Language:** Java

## Imports
- `import static java.util.Arrays.asList;`
- `import static org.junit.Assert.assertEquals;`
- `import static org.junit.Assert.assertFalse;`
- `import static org.junit.Assert.assertTrue;`
- `import java.io.IOException;`
- `import org.junit.BeforeClass;`
- `import org.junit.Test;`
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonObject;`
- `import com.eclipsesource.json.performancetest.resources.Resources;`

## Member Variables

### CaliperResultsPreprocessor_Test
- **caliperJson** `JsonObject`

## Functions

### CaliperResultsPreprocessor_Test

#### loadCaliperJson
- **Intent:** EXACTLY that function name: loadCaliperJson initializes a new CaliperResultsPreprocessor instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** asObject, parse, readResource
- **Variables:** None

#### results_structure
- **Intent:** EXACTLY that function name: results_structure initializes a new CaliperResultsPreprocessor instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** getResults, assertEquals, asList, names, assertTrue, isString, get, isObject, isArray
- **Variables:** preprocessor, results

#### name_isSimpleName
- **Intent:** EXACTLY that function name: name_isSimpleName initializes a new CaliperResultsPreprocessor instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** getResults, asString, get, assertTrue, contains, assertFalse
- **Variables:** preprocessor, results, name

#### details_containsEnvironmentVariables
- **Intent:** EXACTLY that function name: details_containsEnvironmentVariables initializes a new CaliperResultsPreprocessor instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** getResults, assertTrue, contains, names, asObject, get
- **Variables:** preprocessor, results

#### details_containsBenchmarkNameAndTime
- **Intent:** EXACTLY that function name: details_containsBenchmarkNameAndTime initializes a new CaliperResultsPreprocessor instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** getResults, asString, get, asObject, assertTrue, contains
- **Variables:** preprocessor, results, name, time

#### measurements_structure
- **Intent:** EXACTLY that function name: measurements_structure initializes a new CaliperResultsPreprocessor instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** getResults, assertFalse, isEmpty, asArray, get, asObject, assertEquals, asList, names, assertTrue, contains, isNumber
- **Variables:** preprocessor, results, measurement

## Internal Call Relationships
- `loadCaliperJson -> asObject`
- `loadCaliperJson -> parse`
- `loadCaliperJson -> readResource`
- `results_structure -> getResults`
- `results_structure -> assertEquals`
- `results_structure -> asList`
- `results_structure -> names`
- `results_structure -> assertTrue`
- `results_structure -> isString`
- `results_structure -> get`
- `results_structure -> isObject`
- `results_structure -> isArray`
- `name_isSimpleName -> getResults`
- `name_isSimpleName -> asString`
- `name_isSimpleName -> get`
- `name_isSimpleName -> assertTrue`
- `name_isSimpleName -> contains`
- `name_isSimpleName -> assertFalse`
- `details_containsEnvironmentVariables -> getResults`
- `details_containsEnvironmentVariables -> assertTrue`
- `details_containsEnvironmentVariables -> contains`
- `details_containsEnvironmentVariables -> names`
- `details_containsEnvironmentVariables -> asObject`
- `details_containsEnvironmentVariables -> get`
- `details_containsBenchmarkNameAndTime -> getResults`
- `details_containsBenchmarkNameAndTime -> asString`
- `details_containsBenchmarkNameAndTime -> get`
- `details_containsBenchmarkNameAndTime -> asObject`
- `details_containsBenchmarkNameAndTime -> assertTrue`
- `details_containsBenchmarkNameAndTime -> contains`
- `measurements_structure -> getResults`
- `measurements_structure -> assertFalse`
- `measurements_structure -> isEmpty`
- `measurements_structure -> asArray`
- `measurements_structure -> get`
- `measurements_structure -> asObject`
- `measurements_structure -> assertEquals`
- `measurements_structure -> asList`
- `measurements_structure -> names`
- `measurements_structure -> assertTrue`
- `measurements_structure -> contains`
- `measurements_structure -> isNumber`

## Entry Points
> These functions are never called from anywhere in the project.

- `loadCaliperJson`
- `results_structure`
- `name_isSimpleName`
- `details_containsEnvironmentVariables`
- `details_containsBenchmarkNameAndTime`
- `measurements_structure`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `getResults` — called by 5 function(s)
- `assertTrue` — called by 5 function(s)
- `get` — called by 5 function(s)
- `asObject` — called by 4 function(s)
- `contains` — called by 4 function(s)

## Longest Execution Path
- `loadCaliperJson → asObject`

