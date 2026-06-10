# JsonLiteral.java

**Path:** `JsonLiteral.java`

**Language:** Java

## Imports
- `import java.io.IOException;`

## Member Variables

### JsonLiteral
- **value** `String`
- **isNull** `boolean`
- **isTrue** `boolean`
- **isFalse** `boolean`

## Functions

### JsonLiteral

#### JsonLiteral
- **Intent:** Constructor: JsonLiteral(String value) initializes a new JsonLiteral instance with the provided string value.
- **Parameters:** String value
- **Returns:** constructor
- **Calls:** equals
- **Variables:** None

#### write
- **Intent:** write: void write(JsonWriter writer) writes the JSON literal to the specified JsonWriter.
- **Parameters:** JsonWriter writer
- **Returns:** void
- **Calls:** writeLiteral
- **Variables:** None

#### toString
- **Intent:** toString: String toString() returns the string representation of the JsonLiteral, suitable for display or logging.
- **Parameters:** None
- **Returns:** String
- **Calls:** None
- **Variables:** None

#### hashCode
- **Intent:** hashCode: int hashCode() provides a hash code based on the internal state of the JsonLiteral instance.
- **Parameters:** None
- **Returns:** int
- **Calls:** hashCode
- **Variables:** None

#### isNull
- **Intent:** isNull: boolean isNull() checks if the JsonLiteral is null.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### isTrue
- **Intent:** isTrue: boolean isTrue() checks if the JsonLiteral is true.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### isFalse
- **Intent:** isFalse: boolean isFalse() checks if the JsonLiteral is false.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### isBoolean
- **Intent:** isBoolean: boolean isBoolean() checks if the JsonLiteral is a boolean value.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### asBoolean
- **Intent:** asBoolean: boolean asBoolean() returns the boolean value of the JsonLiteral, using direct recursion for nested structures.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** asBoolean
- **Variables:** None

#### equals
- **Intent:** equals: boolean equals(Object object) compares this JsonLiteral with another object, considering equality based on the internal state and type.
- **Parameters:** Object object
- **Returns:** boolean
- **Calls:** equals
- **Variables:** other

## Internal Call Relationships
- `JsonLiteral -> equals`
- `write -> writeLiteral`
- `hashCode -> hashCode`
- `asBoolean -> asBoolean`
- `equals -> equals`

## Entry Points
> These functions are never called from anywhere in the project.

- `JsonLiteral`

## Exported Functions
> Not called within this file but used by other files in the project.

- `toString`
- `isNull`
- `isTrue`
- `isFalse`
- `isBoolean`
- `write`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `equals` — called by 2 function(s)
- `writeLiteral` — called by 1 function(s)
- `hashCode` — called by 1 function(s)
- `asBoolean` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `equals` — calls itself directly
- `hashCode` — calls itself directly
- `asBoolean` — calls itself directly

## Longest Execution Path
- `JsonLiteral → equals`

