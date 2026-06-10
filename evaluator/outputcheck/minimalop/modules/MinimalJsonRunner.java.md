# MinimalJsonRunner.java

**Path:** `MinimalJsonRunner.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import java.io.Reader;`
- `import java.io.Writer;`
- `import com.eclipsesource.json.Json;`
- `import com.eclipsesource.json.JsonValue;`

## Functions

### MinimalJsonRunner

#### readFromString
- **Intent:** EXACTLY readFromString initializes a new MinimalJsonRunner instance that reads JSON data from a string.
- **Parameters:** String string
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### readFromReader
- **Intent:** EXACTLY readFromReader initializes a new MinimalJsonRunner instance that reads JSON data from a reader.
- **Parameters:** Reader reader
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### writeToString
- **Intent:** EXACTLY writeToString initializes a new MinimalJsonRunner instance that converts an object to JSON and writes it as a string.
- **Parameters:** Object model
- **Returns:** String
- **Calls:** toString
- **Variables:** None

#### writeToWriter
- **Intent:** EXACTLY writeToWriter initializes a new MinimalJsonRunner instance that converts an object to JSON and writes it to a writer.
- **Parameters:** Object model, Writer writer
- **Returns:** void
- **Calls:** writeTo
- **Variables:** None

## Internal Call Relationships
- `readFromString -> parse`
- `readFromReader -> parse`
- `writeToString -> toString`
- `writeToWriter -> writeTo`

## Exported Functions
> Not called within this file but used by other files in the project.

- `readFromString`
- `readFromReader`
- `writeToString`
- `writeToWriter`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `parse` — called by 2 function(s)
- `toString` — called by 1 function(s)
- `writeTo` — called by 1 function(s)

## Longest Execution Path
- `readFromString → parse`

