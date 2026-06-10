# Json.java

**Path:** `Json.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import java.io.Reader;`

## Member Variables

### DefaultHandler
- **value** `JsonValue`

## Functions

### Json

#### Json
- **Intent:** **Json Constructor**: Initializes a new JSON instance.
- **Parameters:** None
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### value
- **Intent:** **value(boolean value)**: Creates a JsonValue with a boolean value.
- **Parameters:** int value
- **Returns:** JsonValue
- **Calls:** toString, cutOffPointZero
- **Variables:** None

#### value
- **Intent:** **value(boolean value)**: Creates a JsonValue with a boolean value.
- **Parameters:** long value
- **Returns:** JsonValue
- **Calls:** toString, cutOffPointZero
- **Variables:** None

#### value
- **Intent:** **value(boolean value)**: Creates a JsonValue with a boolean value.
- **Parameters:** float value
- **Returns:** JsonValue
- **Calls:** toString, cutOffPointZero
- **Variables:** None

#### value
- **Intent:** **value(boolean value)**: Creates a JsonValue with a boolean value.
- **Parameters:** double value
- **Returns:** JsonValue
- **Calls:** toString, cutOffPointZero
- **Variables:** None

#### value
- **Intent:** **value(boolean value)**: Creates a JsonValue with a boolean value.
- **Parameters:** String string
- **Returns:** JsonValue
- **Calls:** toString, cutOffPointZero
- **Variables:** None

#### value
- **Intent:** **value(boolean value)**: Creates a JsonValue with a boolean value.
- **Parameters:** boolean value
- **Returns:** JsonValue
- **Calls:** toString, cutOffPointZero
- **Variables:** None

#### array
- **Intent:** **array(String... strings)**: Creates an array from a variable number of string values.
- **Parameters:** None
- **Returns:** JsonArray
- **Calls:** add
- **Variables:** None

#### array
- **Intent:** **array(String... strings)**: Creates an array from a variable number of string values.
- **Parameters:** int... values
- **Returns:** JsonArray
- **Calls:** add
- **Variables:** value

#### array
- **Intent:** **array(String... strings)**: Creates an array from a variable number of string values.
- **Parameters:** long... values
- **Returns:** JsonArray
- **Calls:** add
- **Variables:** value

#### array
- **Intent:** **array(String... strings)**: Creates an array from a variable number of string values.
- **Parameters:** float... values
- **Returns:** JsonArray
- **Calls:** add
- **Variables:** value

#### array
- **Intent:** **array(String... strings)**: Creates an array from a variable number of string values.
- **Parameters:** double... values
- **Returns:** JsonArray
- **Calls:** add
- **Variables:** value

#### array
- **Intent:** **array(String... strings)**: Creates an array from a variable number of string values.
- **Parameters:** boolean... values
- **Returns:** JsonArray
- **Calls:** add
- **Variables:** value

#### array
- **Intent:** **array(String... strings)**: Creates an array from a variable number of string values.
- **Parameters:** String... strings
- **Returns:** JsonArray
- **Calls:** add
- **Variables:** value

#### object
- **Intent:** **object()**: Returns a new JsonObject.
- **Parameters:** None
- **Returns:** JsonObject
- **Calls:** None
- **Variables:** None

#### parse
- **Intent:** **parse(Reader reader)**: Parses a JSON stream from a Reader into a JsonValue.
- **Parameters:** String string
- **Returns:** JsonValue
- **Calls:** parse, getValue
- **Variables:** handler

#### parse
- **Intent:** **parse(Reader reader)**: Parses a JSON stream from a Reader into a JsonValue.
- **Parameters:** Reader reader
- **Returns:** JsonValue
- **Calls:** parse, getValue
- **Variables:** handler

#### cutOffPointZero
- **Intent:** **cutOffPointZero(String string)**: Truncates the first occurrence of "0" at the end of the string.
- **Parameters:** String string
- **Returns:** String
- **Calls:** None
- **Variables:** None


### DefaultHandler

#### startArray
- **Intent:** **startArray()**: Starts an array in the default handler.
- **Parameters:** None
- **Returns:** JsonArray
- **Calls:** None
- **Variables:** None

#### startObject
- **Intent:** **startObject()**: Starts an object in the default handler.
- **Parameters:** None
- **Returns:** JsonObject
- **Calls:** None
- **Variables:** None

#### endNull
- **Intent:** **endNull(boolean bool)**: Ends a null value in the default handler with the boolean value.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### endBoolean
- **Intent:** **endBoolean(boolean bool)**: Ends a boolean value in the default handler.
- **Parameters:** boolean bool
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### endString
- **Intent:** **endString(String string)**: Ends a string value in the default handler.
- **Parameters:** String string
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### endNumber
- **Intent:** **endNumber(String string)**: Ends a number value in the default handler.
- **Parameters:** String string
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### endArray
- **Intent:** **endArray(JsonArray array)**: Ends an array value in the default handler with the given JsonArray.
- **Parameters:** JsonArray array
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### endObject
- **Intent:** **endObject(JsonObject object)**: Ends an object value in the default handler with the given JsonObject.
- **Parameters:** JsonObject object
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### endArrayValue
- **Intent:** **endArrayValue(JsonArray array)**: Adds a value to an array in the default handler.
- **Parameters:** JsonArray array
- **Returns:** void
- **Calls:** add
- **Variables:** None

#### endObjectValue
- **Intent:** **endObjectValue(JsonObject object, String name)**: Adds a value to an object in the default handler with the specified key.
- **Parameters:** JsonObject object, String name
- **Returns:** void
- **Calls:** add
- **Variables:** None

#### getValue
- **Intent:** **getValue()**: Returns the current JsonValue being processed by the default handler.
- **Parameters:** None
- **Returns:** JsonValue
- **Calls:** None
- **Variables:** None

## Internal Call Relationships
- `value -> toString`
- `value -> cutOffPointZero`
- `array -> add`
- `parse -> parse`
- `parse -> getValue`
- `endArrayValue -> add`
- `endObjectValue -> add`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `Json` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `object`
- `startArray`
- `startObject`
- `endNull`
- `endBoolean`
- `endString`
- `endNumber`
- `endArray`
- `endObject`
- `value`
- `array`
- `endArrayValue`
- `endObjectValue`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `add` — called by 3 function(s)
- `toString` — called by 1 function(s)
- `cutOffPointZero` — called by 1 function(s)
- `parse` — called by 1 function(s)
- `getValue` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `parse` — calls itself directly

## Longest Execution Path
- `value → toString`

