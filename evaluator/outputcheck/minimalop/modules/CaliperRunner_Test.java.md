# CaliperRunner_Test.java

**Path:** `CaliperRunner_Test.java`

**Language:** Java

## Imports
- `import static java.util.Arrays.asList;`
- `import static org.junit.Assert.assertEquals;`
- `import java.io.File;`
- `import java.util.List;`
- `import org.junit.Test;`
- `import com.google.caliper.SimpleBenchmark;`

## Functions

### CaliperRunner_Test

#### caliperArguments
- **Intent:** The caliperArguments function initializes a new instance of the CaliperRunner_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** adjustArgs, asList, getName, assertEquals
- **Variables:** runner, options, expected

#### caliperArguments_withParameters
- **Intent:** The caliperArguments_withParameters function initializes a new instance of the CaliperRunner_Test class with specified parameters.
- **Parameters:** None
- **Returns:** void
- **Calls:** addParameterDefault, adjustArgs, asList, getName, assertEquals
- **Variables:** runner, options, expected

#### caliperArguments_withOverriddenParameter
- **Intent:** The caliperArguments_withOverriddenParameter function initializes a new instance of the CaliperRunner_Test class with overridden parameters.
- **Parameters:** None
- **Returns:** void
- **Calls:** addParameterDefault, adjustArgs, asList, getName, assertEquals
- **Variables:** runner, options, expected

## Internal Call Relationships
- `caliperArguments -> adjustArgs`
- `caliperArguments -> asList`
- `caliperArguments -> getName`
- `caliperArguments -> assertEquals`
- `caliperArguments_withParameters -> addParameterDefault`
- `caliperArguments_withParameters -> adjustArgs`
- `caliperArguments_withParameters -> asList`
- `caliperArguments_withParameters -> getName`
- `caliperArguments_withParameters -> assertEquals`
- `caliperArguments_withOverriddenParameter -> addParameterDefault`
- `caliperArguments_withOverriddenParameter -> adjustArgs`
- `caliperArguments_withOverriddenParameter -> asList`
- `caliperArguments_withOverriddenParameter -> getName`
- `caliperArguments_withOverriddenParameter -> assertEquals`

## Entry Points
> These functions are never called from anywhere in the project.

- `caliperArguments`
- `caliperArguments_withParameters`
- `caliperArguments_withOverriddenParameter`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `adjustArgs` — called by 3 function(s)
- `asList` — called by 3 function(s)
- `getName` — called by 3 function(s)
- `assertEquals` — called by 3 function(s)
- `addParameterDefault` — called by 2 function(s)

## Longest Execution Path
- `caliperArguments → adjustArgs`

