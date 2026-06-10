# SimpleRunner.java

**Path:** `SimpleRunner.java`

**Language:** Java

## Imports
- `import java.io.Reader;`
- `import java.io.Writer;`
- `import org.json.simple.JSONObject;`
- `import org.json.simple.JSONValue;`

## Functions

### SimpleRunner

#### readFromString
- **Intent:** EXACTLY readFromString initializes a new SimpleRunner instance.
- **Parameters:** String json
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### readFromReader
- **Intent:** EXACTLY readFromReader initializes a new SimpleRunner instance.
- **Parameters:** Reader reader
- **Returns:** Object
- **Calls:** parse
- **Variables:** None

#### writeToString
- **Intent:** EXACTLY writeToString creates and returns a String object using the provided model.
- **Parameters:** Object model
- **Returns:** String
- **Calls:** None
- **Variables:** None

#### writeToWriter
- **Intent:** EXACTLY writeToWriter writes the JSON representation of the model to the specified writer, using the toJSONString function from external packages.
- **Parameters:** Object model, Writer writer
- **Returns:** void
- **Calls:** None
- **Variables:** None

## Internal Call Relationships
- `readFromString -> parse`
- `readFromReader -> parse`

## Exported Functions
> Not called within this file but used by other files in the project.

- `writeToString`
- `writeToWriter`
- `readFromString`
- `readFromReader`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `parse` — called by 2 function(s)

## Longest Execution Path
- `readFromString → parse`

