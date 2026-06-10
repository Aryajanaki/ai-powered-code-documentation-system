# JsonOrgRunner.java

**Path:** `JsonOrgRunner.java`

**Language:** Java

## Imports
- `import java.io.Reader;`
- `import java.io.Writer;`
- `import org.json.JSONException;`
- `import org.json.JSONObject;`
- `import org.json.JSONTokener;`

## Functions

### JsonOrgRunner

#### readFromString
- **Intent:** EXACTLY readFromString initializes a new JsonOrgRunner instance that reads from a string.
- **Parameters:** String string
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### readFromReader
- **Intent:** EXACTLY readFromReader initializes a new JsonOrgRunner instance that reads from a reader.
- **Parameters:** Reader reader
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### writeToString
- **Intent:** EXACTLY writeToString initializes a new JsonOrgRunner instance that writes the provided model to a string.
- **Parameters:** Object model
- **Returns:** String
- **Calls:** toString
- **Variables:** None

#### writeToWriter
- **Intent:** EXACTLY writeToWriter initializes a new JsonOrgRunner instance that writes the provided model to a writer.
- **Parameters:** Object model, Writer writer
- **Returns:** void
- **Calls:** write
- **Variables:** None

## Internal Call Relationships
- `writeToString -> toString`
- `writeToWriter -> write`

## Exported Functions
> Not called within this file but used by other files in the project.

- `readFromString`
- `readFromReader`
- `writeToString`
- `writeToWriter`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `toString` — called by 1 function(s)
- `write` — called by 1 function(s)

## Longest Execution Path
- `writeToString → toString`

