# Resources.java

**Path:** `Resources.java`

**Language:** Java

## Imports
- `import java.io.BufferedReader;`
- `import java.io.IOException;`
- `import java.io.InputStream;`
- `import java.io.InputStreamReader;`

## Functions

### Resources

#### readResource
- **Intent:** The readResource function initializes a new Resources instance and reads the content of a specified resource file as a string. It returns the content as a string.
- **Parameters:** String name
- **Returns:** String
- **Calls:** getResourceAsStream, read, close, toString
- **Variables:** inputStream, stringBuilder, buffer, reader, read

#### getResourceAsStream
- **Intent:** The getResourceAsStream function retrieves an input stream for a resource file based on its name. It extends the functionality by utilizing the class loader to load resources. The function is essential for reading files, especially in situations where direct access to files is required.
- **Parameters:** String name
- **Returns:** InputStream
- **Calls:** getResourceAsStream
- **Variables:** None

## Internal Call Relationships
- `readResource -> getResourceAsStream`
- `readResource -> read`
- `readResource -> close`
- `readResource -> toString`
- `getResourceAsStream -> getResourceAsStream`

## Exported Functions
> Not called within this file but used by other files in the project.

- `readResource`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `getResourceAsStream` — called by 2 function(s)
- `read` — called by 1 function(s)
- `close` — called by 1 function(s)
- `toString` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `getResourceAsStream` — calls itself directly

## Longest Execution Path
- `readResource → getResourceAsStream`

