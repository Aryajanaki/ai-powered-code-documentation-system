# JsonNumber.java

**Path:** `JsonNumber.java`

**Language:** Java

## Imports
- `import java.io.IOException;`

## Member Variables

### JsonNumber
- **string** `String`

## Functions

### JsonNumber

#### JsonNumber
- **Intent:** EXACTLY constructor.
- **Parameters:** String string
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### toString
- **Intent:** EXACTLY toString.
- **Parameters:** None
- **Returns:** String
- **Calls:** None
- **Variables:** None

#### write
- **Intent:** EXACTLY write.
- **Parameters:** JsonWriter writer
- **Returns:** void
- **Calls:** writeNumber
- **Variables:** None

#### isNumber
- **Intent:** EXACTLY isNumber.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### asInt
- **Intent:** EXACTLY asInt.
- **Parameters:** None
- **Returns:** int
- **Calls:** None
- **Variables:** None

#### asLong
- **Intent:** EXACTLY asLong.
- **Parameters:** None
- **Returns:** long
- **Calls:** None
- **Variables:** None

#### asFloat
- **Intent:** EXACTLY asFloat.
- **Parameters:** None
- **Returns:** float
- **Calls:** None
- **Variables:** None

#### asDouble
- **Intent:** EXACTLY asDouble.
- **Parameters:** None
- **Returns:** double
- **Calls:** None
- **Variables:** None

#### hashCode
- **Intent:** EXACTLY hashCode.
- **Parameters:** None
- **Returns:** int
- **Calls:** hashCode
- **Variables:** None

#### equals
- **Intent:** EXACTLY equals.
- **Parameters:** Object object
- **Returns:** boolean
- **Calls:** equals
- **Variables:** other

## Internal Call Relationships
- `write -> writeNumber`
- `hashCode -> hashCode`
- `equals -> equals`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `JsonNumber` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `toString`
- `isNumber`
- `asInt`
- `asLong`
- `asFloat`
- `asDouble`
- `write`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `writeNumber` — called by 1 function(s)
- `hashCode` — called by 1 function(s)
- `equals` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `hashCode` — calls itself directly
- `equals` — calls itself directly

## Longest Execution Path
- `write → writeNumber`

