# ParseException.java

**Path:** `ParseException.java`

**Language:** Java

## Member Variables

### ParseException
- **location** `Location`

## Functions

### ParseException

#### ParseException
- **Intent:** Constructor: ParseException is a special exception class in Java that is thrown when a parsing error occurs.
- **Parameters:** String message, Location location
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### getLocation
- **Intent:** getLocation: This function returns the location (line and column) where the parsing error occurred. It is exported for use by other files in the system.
- **Parameters:** None
- **Returns:** Location
- **Calls:** None
- **Variables:** None

#### getOffset
- **Intent:** getOffset: This function returns the offset from the start of the input string where the parsing error occurred. It is exported for use by other files in the system.
- **Parameters:** None
- **Returns:** int
- **Calls:** None
- **Variables:** None

#### getLine
- **Intent:** getLine: This function returns the line number where the parsing error occurred. It is exported for use by other files in the system.
- **Parameters:** None
- **Returns:** int
- **Calls:** None
- **Variables:** None

#### getColumn
- **Intent:** getColumn: This function returns the column number where the parsing error occurred. It is exported for use by other files in the system.
- **Parameters:** None
- **Returns:** int
- **Calls:** None
- **Variables:** None


## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `ParseException` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `getLocation`
- `getOffset`
- `getLine`
- `getColumn`

## Most Critical Functions
> Ranked by how many other functions depend on them.


