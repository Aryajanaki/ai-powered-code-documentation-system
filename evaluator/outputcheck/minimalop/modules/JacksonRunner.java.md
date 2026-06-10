# JacksonRunner.java

**Path:** `JacksonRunner.java`

**Language:** Java

## Imports
- `import java.io.InputStream;`
- `import java.io.OutputStream;`
- `import java.io.Reader;`
- `import java.io.Writer;`
- `import com.fasterxml.jackson.core.JsonGenerator;`
- `import com.fasterxml.jackson.core.JsonParser;`
- `import com.fasterxml.jackson.databind.ObjectMapper;`

## Member Variables

### JacksonRunner
- **mapper** `ObjectMapper`

## Functions

### JacksonRunner

#### JacksonRunner
- **Intent:** EXACTLY JacksonRunner class constructor initializes a new instance of the JacksonRunner class.
- **Parameters:** None
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### readFromString
- **Intent:** EXACTLY readFromString method reads an object from a string input and returns it.
- **Parameters:** String string
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### readFromByteArray
- **Intent:** EXACTLY readFromByteArray method reads an object from a byte array input and returns it.
- **Parameters:** byte[] bytes
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### readFromReader
- **Intent:** EXACTLY readFromReader method reads an object from a Reader input and returns it.
- **Parameters:** Reader reader
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### readFromInputStream
- **Intent:** EXACTLY readFromInputStream method reads an object from an InputStream input and returns it.
- **Parameters:** InputStream in
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### writeToString
- **Intent:** EXACTLY writeToString method converts an object to a string representation and returns it.
- **Parameters:** Object model
- **Returns:** String
- **Calls:** None
- **Variables:** None

#### writeToByteArray
- **Intent:** EXACTLY writeToByteArray method converts an object to a byte array representation and returns it.
- **Parameters:** Object model
- **Returns:** byte[]
- **Calls:** None
- **Variables:** None

#### writeToWriter
- **Intent:** EXACTLY writeToWriter method writes an object to a Writer in JSON format.
- **Parameters:** Object model, Writer writer
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### writeToOutputStream
- **Intent:** EXACTLY writeToOutputStream method writes an object to an OutputStream in JSON format.
- **Parameters:** Object model, OutputStream out
- **Returns:** void
- **Calls:** None
- **Variables:** None


## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `JacksonRunner` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `readFromString`
- `readFromByteArray`
- `readFromReader`
- `readFromInputStream`
- `writeToString`
- `writeToByteArray`
- `writeToWriter`
- `writeToOutputStream`

## Most Critical Functions
> Ranked by how many other functions depend on them.


