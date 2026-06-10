# PrettyPrint_Test.java

**Path:** `PrettyPrint_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.PrettyPrint.*;`
- `import static java.util.Locale.US;`
- `import static org.junit.Assert.*;`
- `import static org.mockito.Mockito.mock;`
- `import java.io.IOException;`
- `import java.io.StringWriter;`
- `import java.io.Writer;`
- `import org.junit.Before;`
- `import org.junit.Test;`

## Member Variables

### PrettyPrint_Test
- **output** `StringWriter`

## Functions

### PrettyPrint_Test

#### setUp
- **Intent:** **setUp**.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### testIndentWithSpaces_emptyArray
- **Intent:** **testIndentWithSpaces_emptyArray**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_emptyObject
- **Intent:** **testIndentWithSpaces_emptyObject**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_array
- **Intent:** **testIndentWithSpaces_array**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_nestedArray
- **Intent:** **testIndentWithSpaces_nestedArray**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_object
- **Intent:** **testIndentWithSpaces_object**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_nestedObject
- **Intent:** **testIndentWithSpaces_nestedObject**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_zero
- **Intent:** **testIndentWithSpaces_zero**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_one
- **Intent:** **testIndentWithSpaces_one**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, indentWithSpaces, assertEquals, toString
- **Variables:** None

#### testIndentWithSpaces_failsWithNegativeValues
- **Intent:** **testIndentWithSpaces_failsWithNegativeValues**.
- **Parameters:** None
- **Returns:** void
- **Calls:** indentWithSpaces, assertTrue, contains
- **Variables:** None

#### testIndentWithSpaces_createsIndependentInstances
- **Intent:** **testIndentWithSpaces_createsIndependentInstances**.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, indentWithSpaces, createWriter
- **Variables:** writer, config, instance1, instance2

#### testIndentWithTabs
- **Intent:** **testIndentWithTabs**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, indentWithTabs, assertEquals, toString
- **Variables:** None

#### testIndentWithTabs_createsIndependentInstances
- **Intent:** **testIndentWithTabs_createsIndependentInstances**.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, indentWithTabs, createWriter
- **Variables:** writer, config, instance1, instance2

#### testSingleLine_nestedArray
- **Intent:** **testSingleLine_nestedArray**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, singleLine, assertEquals, toString
- **Variables:** None

#### testSingleLine_nestedObject
- **Intent:** **testSingleLine_nestedObject**.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeTo, add, singleLine, assertEquals, toString
- **Variables:** None

#### testSingleLine_createsIndependentInstances
- **Intent:** **testSingleLine_createsIndependentInstances**.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, singleLine, createWriter
- **Variables:** writer, config, instance1, instance2

## Internal Call Relationships
- `testIndentWithSpaces_emptyArray -> writeTo`
- `testIndentWithSpaces_emptyArray -> indentWithSpaces`
- `testIndentWithSpaces_emptyArray -> assertEquals`
- `testIndentWithSpaces_emptyArray -> toString`
- `testIndentWithSpaces_emptyObject -> writeTo`
- `testIndentWithSpaces_emptyObject -> indentWithSpaces`
- `testIndentWithSpaces_emptyObject -> assertEquals`
- `testIndentWithSpaces_emptyObject -> toString`
- `testIndentWithSpaces_array -> writeTo`
- `testIndentWithSpaces_array -> add`
- `testIndentWithSpaces_array -> indentWithSpaces`
- `testIndentWithSpaces_array -> assertEquals`
- `testIndentWithSpaces_array -> toString`
- `testIndentWithSpaces_nestedArray -> writeTo`
- `testIndentWithSpaces_nestedArray -> add`
- `testIndentWithSpaces_nestedArray -> indentWithSpaces`
- `testIndentWithSpaces_nestedArray -> assertEquals`
- `testIndentWithSpaces_nestedArray -> toString`
- `testIndentWithSpaces_object -> writeTo`
- `testIndentWithSpaces_object -> add`
- `testIndentWithSpaces_object -> indentWithSpaces`
- `testIndentWithSpaces_object -> assertEquals`
- `testIndentWithSpaces_object -> toString`
- `testIndentWithSpaces_nestedObject -> writeTo`
- `testIndentWithSpaces_nestedObject -> add`
- `testIndentWithSpaces_nestedObject -> indentWithSpaces`
- `testIndentWithSpaces_nestedObject -> assertEquals`
- `testIndentWithSpaces_nestedObject -> toString`
- `testIndentWithSpaces_zero -> writeTo`
- `testIndentWithSpaces_zero -> add`
- `testIndentWithSpaces_zero -> indentWithSpaces`
- `testIndentWithSpaces_zero -> assertEquals`
- `testIndentWithSpaces_zero -> toString`
- `testIndentWithSpaces_one -> writeTo`
- `testIndentWithSpaces_one -> add`
- `testIndentWithSpaces_one -> indentWithSpaces`
- `testIndentWithSpaces_one -> assertEquals`
- `testIndentWithSpaces_one -> toString`
- `testIndentWithSpaces_failsWithNegativeValues -> indentWithSpaces`
- `testIndentWithSpaces_failsWithNegativeValues -> assertTrue`
- `testIndentWithSpaces_failsWithNegativeValues -> contains`
- `testIndentWithSpaces_createsIndependentInstances -> mock`
- `testIndentWithSpaces_createsIndependentInstances -> indentWithSpaces`
- `testIndentWithSpaces_createsIndependentInstances -> createWriter`
- `testIndentWithTabs -> writeTo`
- `testIndentWithTabs -> add`
- `testIndentWithTabs -> indentWithTabs`
- `testIndentWithTabs -> assertEquals`
- `testIndentWithTabs -> toString`
- `testIndentWithTabs_createsIndependentInstances -> mock`
- `testIndentWithTabs_createsIndependentInstances -> indentWithTabs`
- `testIndentWithTabs_createsIndependentInstances -> createWriter`
- `testSingleLine_nestedArray -> writeTo`
- `testSingleLine_nestedArray -> add`
- `testSingleLine_nestedArray -> singleLine`
- `testSingleLine_nestedArray -> assertEquals`
- `testSingleLine_nestedArray -> toString`
- `testSingleLine_nestedObject -> writeTo`
- `testSingleLine_nestedObject -> add`
- `testSingleLine_nestedObject -> singleLine`
- `testSingleLine_nestedObject -> assertEquals`
- `testSingleLine_nestedObject -> toString`
- `testSingleLine_createsIndependentInstances -> mock`
- `testSingleLine_createsIndependentInstances -> singleLine`
- `testSingleLine_createsIndependentInstances -> createWriter`

## Entry Points
> These functions are never called from anywhere in the project.

- `testIndentWithSpaces_emptyArray`
- `testIndentWithSpaces_emptyObject`
- `testIndentWithSpaces_array`
- `testIndentWithSpaces_nestedArray`
- `testIndentWithSpaces_object`
- `testIndentWithSpaces_nestedObject`
- `testIndentWithSpaces_zero`
- `testIndentWithSpaces_one`
- `testIndentWithSpaces_failsWithNegativeValues`
- `testIndentWithSpaces_createsIndependentInstances`
- `testIndentWithTabs`
- `testIndentWithTabs_createsIndependentInstances`
- `testSingleLine_nestedArray`
- `testSingleLine_nestedObject`
- `testSingleLine_createsIndependentInstances`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `setUp` — never called

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `writeTo` — called by 11 function(s)
- `assertEquals` — called by 11 function(s)
- `toString` — called by 11 function(s)
- `indentWithSpaces` — called by 10 function(s)
- `add` — called by 9 function(s)

## Longest Execution Path
- `testIndentWithSpaces_emptyArray → writeTo`

