# JsonLiteral_Test.java

**Path:** `JsonLiteral_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.Json.*;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- `import static org.junit.Assert.*;`
- `import static org.mockito.Mockito.*;`
- `import java.io.IOException;`
- `import org.junit.Test;`

## Functions

### JsonLiteral_Test

#### isNull
- **Intent:** The isNull method checks if the JSON literal is null.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isNull, assertFalse
- **Variables:** None

#### isTrue
- **Intent:** The assertTrue method confirms a condition is true.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isTrue, assertFalse
- **Variables:** None

#### isFalse
- **Intent:** The isFalse method ensures a condition is false.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isFalse, assertFalse
- **Variables:** None

#### isBoolean
- **Intent:** The isBoolean method determines whether a value is boolean or not.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isBoolean, assertFalse
- **Variables:** None

#### NULL_write
- **Intent:** The NULL_write method initializes a writer for testing with a null value.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, write, writeLiteral, verify
- **Variables:** writer

#### TRUE_write
- **Intent:** The TRUE_write method sets up a writer for testing with the true value.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, write, writeLiteral, verify
- **Variables:** writer

#### FALSE_write
- **Intent:** The FALSE_write method configures a writer for testing with the false value.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, write, writeLiteral, verify
- **Variables:** writer

#### NULL_toString
- **Intent:** The NULL_toString method converts a JSON literal to a string representation when it is null.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString
- **Variables:** None

#### TRUE_toString
- **Intent:** The TRUE_toString method produces a string version of the true literal.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString
- **Variables:** None

#### FALSE_toString
- **Intent:** The FALSE_toString function returns a string for the false literal.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString
- **Variables:** None

#### NULL_equals
- **Intent:** The NULL_equals checks if two JSON literals are equal when one is null.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals, assertFalse, value
- **Variables:** None

#### TRUE_equals
- **Intent:** The TRUE_equals validates equality between a true and non-null literal.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals, assertFalse, value
- **Variables:** None

#### FALSE_equals
- **Intent:** The FALSE_equals ensures that a false value does not match any other literal.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals, assertFalse, value
- **Variables:** None

#### NULL_isSerializable
- **Intent:** The NULL_isSerializable method tests serialization of a null literal.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, serializeAndDeserialize, assertTrue, isNull
- **Variables:** None

#### TRUE_isSerializable
- **Intent:** The TRUE_isSerializable verifies that a boolean literal with the true value can be serialized correctly.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, serializeAndDeserialize, assertTrue, isBoolean, isTrue
- **Variables:** None

#### FALSE_isSerializable
- **Intent:** The FALSE_isSerializable demonstrates that a boolean literal with the false value does not match any other value.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, serializeAndDeserialize, assertTrue, isBoolean, isFalse
- **Variables:** None

#### sameAfterDeserialization
- **Intent:** The sameAfterDeserialization method compares two deserialized JSON literals to ensure they are identical after being reconstructed from serialization.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, serializeAndDeserialize, get, assertSame
- **Variables:** array, deserialized

## Internal Call Relationships
- `isNull -> assertTrue`
- `isNull -> isNull`
- `isNull -> assertFalse`
- `isTrue -> assertTrue`
- `isTrue -> isTrue`
- `isTrue -> assertFalse`
- `isFalse -> assertTrue`
- `isFalse -> isFalse`
- `isFalse -> assertFalse`
- `isBoolean -> assertTrue`
- `isBoolean -> isBoolean`
- `isBoolean -> assertFalse`
- `NULL_write -> mock`
- `NULL_write -> write`
- `NULL_write -> writeLiteral`
- `NULL_write -> verify`
- `TRUE_write -> mock`
- `TRUE_write -> write`
- `TRUE_write -> writeLiteral`
- `TRUE_write -> verify`
- `FALSE_write -> mock`
- `FALSE_write -> write`
- `FALSE_write -> writeLiteral`
- `FALSE_write -> verify`
- `NULL_toString -> assertEquals`
- `NULL_toString -> toString`
- `TRUE_toString -> assertEquals`
- `TRUE_toString -> toString`
- `FALSE_toString -> assertEquals`
- `FALSE_toString -> toString`
- `NULL_equals -> assertTrue`
- `NULL_equals -> equals`
- `NULL_equals -> assertFalse`
- `NULL_equals -> value`
- `TRUE_equals -> assertTrue`
- `TRUE_equals -> equals`
- `TRUE_equals -> assertFalse`
- `TRUE_equals -> value`
- `FALSE_equals -> assertTrue`
- `FALSE_equals -> equals`
- `FALSE_equals -> assertFalse`
- `FALSE_equals -> value`
- `NULL_isSerializable -> assertEquals`
- `NULL_isSerializable -> serializeAndDeserialize`
- `NULL_isSerializable -> assertTrue`
- `NULL_isSerializable -> isNull`
- `TRUE_isSerializable -> assertEquals`
- `TRUE_isSerializable -> serializeAndDeserialize`
- `TRUE_isSerializable -> assertTrue`
- `TRUE_isSerializable -> isBoolean`
- `TRUE_isSerializable -> isTrue`
- `FALSE_isSerializable -> assertEquals`
- `FALSE_isSerializable -> serializeAndDeserialize`
- `FALSE_isSerializable -> assertTrue`
- `FALSE_isSerializable -> isBoolean`
- `FALSE_isSerializable -> isFalse`
- `sameAfterDeserialization -> add`
- `sameAfterDeserialization -> serializeAndDeserialize`
- `sameAfterDeserialization -> get`
- `sameAfterDeserialization -> assertSame`

## Entry Points
> These functions are never called from anywhere in the project.

- `NULL_write`
- `TRUE_write`
- `FALSE_write`
- `NULL_toString`
- `TRUE_toString`
- `FALSE_toString`
- `NULL_equals`
- `TRUE_equals`
- `FALSE_equals`
- `NULL_isSerializable`
- `TRUE_isSerializable`
- `FALSE_isSerializable`
- `sameAfterDeserialization`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `assertTrue` — called by 10 function(s)
- `assertFalse` — called by 7 function(s)
- `assertEquals` — called by 6 function(s)
- `serializeAndDeserialize` — called by 4 function(s)
- `isBoolean` — called by 3 function(s)

## Recursive Functions
> These functions call themselves directly.

- `isNull` — calls itself directly
- `isTrue` — calls itself directly
- `isFalse` — calls itself directly
- `isBoolean` — calls itself directly

## Longest Execution Path
- `NULL_isSerializable → isNull → assertFalse`

