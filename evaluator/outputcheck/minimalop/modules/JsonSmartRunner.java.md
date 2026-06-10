# JsonSmartRunner.java

**Path:** `JsonSmartRunner.java`

**Language:** Java

## Imports
- `import java.io.InputStream;`
- `import java.io.Reader;`
- `import java.io.Writer;`
- `import net.minidev.json.JSONAware;`
- `import net.minidev.json.JSONStreamAware;`
- `import net.minidev.json.JSONValue;`

## Functions

### JsonSmartRunner

#### readFromString
- **Intent:** EXACTLY readFromString initializes a new JsonSmartRunner instance.
- **Parameters:** String string
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### readFromByteArray
- **Intent:** EXACTLY readFromByteArray initializes a new JsonSmartRunner instance.
- **Parameters:** byte[] bytes
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### readFromReader
- **Intent:** EXACTLY readFromReader initializes a new JsonSmartRunner instance.
- **Parameters:** Reader reader
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### readFromInputStream
- **Intent:** EXACTLY readFromInputStream initializes a new JsonSmartRunner instance.
- **Parameters:** InputStream in
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### writeToString
- **Intent:** EXACTLY writeToString exports a JSON representation of an Object to a String.
- **Parameters:** Object model
- **Returns:** String
- **Calls:** None
- **Variables:** None

#### writeToWriter
- **Intent:** EXACTLY writeToWriter exports a JSON representation of an Object to a Writer.
- **Parameters:** Object model, Writer writer
- **Returns:** void
- **Calls:** None
- **Variables:** None

## Internal Call Relationships
- `readFromString -> parse`
- `readFromByteArray -> parse`
- `readFromReader -> parse`
- `readFromInputStream -> parse`

## Exported Functions
> Not called within this file but used by other files in the project.

- `writeToString`
- `writeToWriter`
- `readFromString`
- `readFromByteArray`
- `readFromReader`
- `readFromInputStream`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `parse` — called by 4 function(s)

## Longest Execution Path
- `readFromString → parse`

