# PrettyPrint.java

**Path:** `PrettyPrint.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import java.io.Writer;`
- `import java.util.Arrays;`

## Member Variables

### PrettyPrint
- **indentChars** `char[]`

### PrettyPrintWriter
- **indentChars** `char[]`
- **indent** `int`

## Functions

### PrettyPrint

#### PrettyPrint
- **Intent:** **Constructor:** Initializes a new PrettyPrint instance.
- **Parameters:** char[] indentChars
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### singleLine
- **Intent:** **singleLine:** Returns an instance of PrettyPrint.
- **Parameters:** None
- **Returns:** PrettyPrint
- **Calls:** None
- **Variables:** None

#### indentWithSpaces
- **Intent:** **indentWithSpaces:** Returns an instance of PrettyPrint with the specified number of spaces.
- **Parameters:** int number
- **Returns:** PrettyPrint
- **Calls:** None
- **Variables:** chars

#### indentWithTabs
- **Intent:** **indentWithTabs:** Returns an instance of PrettyPrint with the specified number of tabs.
- **Parameters:** None
- **Returns:** PrettyPrint
- **Calls:** None
- **Variables:** None

#### createWriter
- **Intent:** **createWriter:** Returns a new JsonWriter.
- **Parameters:** Writer writer
- **Returns:** JsonWriter
- **Calls:** None
- **Variables:** None


### PrettyPrintWriter

#### PrettyPrintWriter
- **Intent:** **PrettyPrintWriter:** Creates a PrettyPrintWriter object that inherits from PrettyPrint.
- **Parameters:** Writer writer, char[] indentChars
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### writeArrayOpen
- **Intent:** **writeArrayOpen:** Writes the start of an array, followed by a newline.
- **Parameters:** None
- **Returns:** void
- **Calls:** write, writeNewLine
- **Variables:** None

#### writeArrayClose
- **Intent:** **writeArrayClose:** Writes the end of an array, followed by a newline.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeNewLine, write
- **Variables:** None

#### writeArraySeparator
- **Intent:** **writeArraySeparator:** Writes a separator between elements in an array, followed by a newline.
- **Parameters:** None
- **Returns:** void
- **Calls:** write, writeNewLine
- **Variables:** None

#### writeObjectOpen
- **Intent:** **writeObjectOpen:** Writes the start of an object, followed by a newline.
- **Parameters:** None
- **Returns:** void
- **Calls:** write, writeNewLine
- **Variables:** None

#### writeObjectClose
- **Intent:** **writeObjectClose:** Writes the end of an object, followed by a newline.
- **Parameters:** None
- **Returns:** void
- **Calls:** writeNewLine, write
- **Variables:** None

#### writeMemberSeparator
- **Intent:** **writeMemberSeparator:** Writes a separator between members in an object, followed by a newline.
- **Parameters:** None
- **Returns:** void
- **Calls:** write
- **Variables:** None

#### writeObjectSeparator
- **Intent:** **writeObjectSeparator:** Writes a separator between objects, followed by a newline.
- **Parameters:** None
- **Returns:** void
- **Calls:** write, writeNewLine
- **Variables:** None

#### writeNewLine
- **Intent:** **writeNewLine:** Writes a newline and returns the result of writing.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** write
- **Variables:** i

## Internal Call Relationships
- `writeArrayOpen -> write`
- `writeArrayOpen -> writeNewLine`
- `writeArrayClose -> writeNewLine`
- `writeArrayClose -> write`
- `writeArraySeparator -> write`
- `writeArraySeparator -> writeNewLine`
- `writeObjectOpen -> write`
- `writeObjectOpen -> writeNewLine`
- `writeObjectClose -> writeNewLine`
- `writeObjectClose -> write`
- `writeMemberSeparator -> write`
- `writeObjectSeparator -> write`
- `writeObjectSeparator -> writeNewLine`
- `writeNewLine -> write`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `PrettyPrint` — never called
- `PrettyPrintWriter` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `singleLine`
- `indentWithSpaces`
- `indentWithTabs`
- `createWriter`
- `writeArrayOpen`
- `writeArrayClose`
- `writeArraySeparator`
- `writeObjectOpen`
- `writeObjectClose`
- `writeMemberSeparator`
- `writeObjectSeparator`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `write` — called by 8 function(s)
- `writeNewLine` — called by 6 function(s)

## Longest Execution Path
- `writeArrayOpen → write`

