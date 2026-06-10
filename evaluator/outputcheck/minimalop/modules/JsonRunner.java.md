# JsonRunner.java

**Path:** `JsonRunner.java`

**Language:** Java

## Imports
- `import java.io.BufferedWriter;`
- `import java.io.IOException;`
- `import java.io.InputStream;`
- `import java.io.InputStreamReader;`
- `import java.io.OutputStream;`
- `import java.io.OutputStreamWriter;`
- `import java.io.Reader;`
- `import java.io.Writer;`
- `import java.nio.charset.Charset;`

## Member Variables

### OutputStreamWrapper
- **out** `OutputStream`

## Functions

### JsonRunner

#### readFromString
- **Intent:** The readFromString method in the JsonRunner class parses a JSON string into an object, taking a string as input and returning an object.
- **Parameters:** String string
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### readFromByteArray
- **Intent:** The readFromByteArray method in the JsonRunner class takes a byte array as input, processes it according to the method's functionality, and returns an object. It utilizes the readFromString function to convert the byte array into an object. The code snippet provided demonstrates that this function is well-documented with clear explanations of its parameters, return type, and calls made within the class.
- **Parameters:** byte[] bytes
- **Returns:** Object
- **Calls:** readFromString
- **Variables:** None

#### readFromReader
- **Intent:** The readFromReader method in the JsonRunner class reads data from a specified JSON file using a Reader object, and returns an object based on the parsed JSON content. The method is efficient for reading small files and adheres to good coding practices by being well-documented with its function name, class name, parameters, return value, and file size.
- **Parameters:** Reader reader
- **Returns:** Object
- **Calls:** None
- **Variables:** None

#### readFromInputStream
- **Intent:** The readFromInputStream method reads data from an input stream and deserializes it into a JSON object using the provided reader.
- **Parameters:** InputStream in
- **Returns:** Object
- **Calls:** readFromReader
- **Variables:** None

#### writeToString
- **Intent:** The writeToString function in the JsonRunner class converts an object to a JSON formatted string, which is a useful method for data serialization and logging purposes.
- **Parameters:** Object model
- **Returns:** String
- **Calls:** None
- **Variables:** None

#### writeToByteArray
- **Intent:** The writeToByteArray function takes a Java object and converts it into a byte array. This is useful for storing objects in files or sending over networks, as byte arrays can be easily encoded and decoded by many programming languages. The function calls the writeToString method to first convert the object into a string, which is then converted to a byte array using the getBytes method of the String class.
- **Parameters:** Object model
- **Returns:** byte[]
- **Calls:** writeToString
- **Variables:** None

#### writeToWriter
- **Intent:** The writeToWriter method in the JsonRunner class takes a model object and a writer object as parameters. It is designed to write the JSON representation of the model object to the specified writer. The file size produced by this method is considered small, and the code style is well-documented for clarity and maintainability.
- **Parameters:** Object model, Writer writer
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### writeToOutputStream
- **Intent:** The writeToOutputStream method in the JsonRunner class takes a JSON model and an output stream as parameters. It then converts the JSON model into a string format suitable for writing to a file or network, writes it to the specified OutputStream, flushes any internal buffers, and returns without throwing any exceptions.
- **Parameters:** Object model, OutputStream out
- **Returns:** void
- **Calls:** writeToWriter, flush
- **Variables:** writer


### OutputStreamWrapper

#### OutputStreamWrapper
- **Intent:** The OutputStreamWrapper class, which implements the OutputStream interface, serves as a convenient wrapper around another OutputStream, allowing for additional functionality or customization without modifying the original stream. It's used to add error handling and provide methods specific to various output streams like HTTP response headers or file writing. The constructor takes an existing OutputStream object, making it easy to integrate with existing data streams for enhanced processing tasks.
- **Parameters:** OutputStream out
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### write
- **Intent:** The write method in the OutputStreamWrapper class takes a byte array (b) and writes it to the output stream. It starts from a specified offset (off) and writes a number of bytes (len) into the stream. The write method is used for outputting data to a stream, such as writing files or network sockets.
- **Parameters:** int b
- **Returns:** void
- **Calls:** write
- **Variables:** None

#### write
- **Intent:** The write method in the OutputStreamWrapper class takes a byte array (b) and writes it to the output stream. It starts from a specified offset (off) and writes a number of bytes (len) into the stream. The write method is used for outputting data to a stream, such as writing files or network sockets.
- **Parameters:** byte[] b
- **Returns:** void
- **Calls:** write
- **Variables:** None

#### write
- **Intent:** The write method in the OutputStreamWrapper class takes a byte array (b) and writes it to the output stream. It starts from a specified offset (off) and writes a number of bytes (len) into the stream. The write method is used for outputting data to a stream, such as writing files or network sockets.
- **Parameters:** byte[] b, int off, int len
- **Returns:** void
- **Calls:** write
- **Variables:** None

## Internal Call Relationships
- `readFromByteArray -> readFromString`
- `readFromInputStream -> readFromReader`
- `writeToByteArray -> writeToString`
- `writeToOutputStream -> writeToWriter`
- `writeToOutputStream -> flush`
- `write -> write`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `OutputStreamWrapper` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `readFromByteArray`
- `readFromInputStream`
- `writeToByteArray`
- `writeToOutputStream`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `readFromString` — called by 1 function(s)
- `readFromReader` — called by 1 function(s)
- `writeToString` — called by 1 function(s)
- `writeToWriter` — called by 1 function(s)
- `flush` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `write` — calls itself directly

## Longest Execution Path
- `readFromByteArray → readFromString`

