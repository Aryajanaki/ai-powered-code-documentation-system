# JsonArray.java

**Path:** `JsonArray.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import java.io.Reader;`
- `import java.util.ArrayList;`
- `import java.util.Collections;`
- `import java.util.Iterator;`
- `import java.util.List;`

## Member Variables

### JsonArray
- **values** `List<JsonValue>`

## Functions

### JsonArray

#### JsonArray
- **Intent:** The JsonArray class is a type of list used to represent arrays in JSON format, allowing for easy manipulation and access to elements within the array. It is part of a larger data structure used to handle structured data in programming applications.
- **Parameters:** None
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### JsonArray
- **Intent:** The JsonArray class is a type of list used to represent arrays in JSON format, allowing for easy manipulation and access to elements within the array. It is part of a larger data structure used to handle structured data in programming applications.
- **Parameters:** JsonArray array
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### JsonArray
- **Intent:** The JsonArray class is a type of list used to represent arrays in JSON format, allowing for easy manipulation and access to elements within the array. It is part of a larger data structure used to handle structured data in programming applications.
- **Parameters:** JsonArray array, boolean unmodifiable
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### readFrom
- **Intent:** The readFrom method in the JsonArray class takes a string representation of JSON data and parses it into an array of objects. It utilizes the asArray and readFrom methods internally to recursively process nested JSON structures.
- **Parameters:** Reader reader
- **Returns:** JsonArray
- **Calls:** asArray, readFrom
- **Variables:** None

#### readFrom
- **Intent:** The readFrom method in the JsonArray class takes a string representation of JSON data and parses it into an array of objects. It utilizes the asArray and readFrom methods internally to recursively process nested JSON structures.
- **Parameters:** String string
- **Returns:** JsonArray
- **Calls:** asArray, readFrom
- **Variables:** None

#### unmodifiableArray
- **Intent:** The unmodifiableArray function in the JsonArray class takes a JsonArray as an input and returns a new JsonArray that is read-only. This means you cannot add, remove, or modify elements of the returned array after its creation. It's useful for scenarios where you need to ensure data integrity without allowing external modifications.
- **Parameters:** JsonArray array
- **Returns:** JsonArray
- **Calls:** None
- **Variables:** None

#### add
- **Intent:** The 'add' function in the JsonArray class adds a specified JsonValue object to the end of the array. It is called by other methods within the class and utilizes a recursive mechanism to handle nested arrays as well.
- **Parameters:** int value
- **Returns:** JsonArray
- **Calls:** add, value
- **Variables:** None

#### add
- **Intent:** The 'add' function in the JsonArray class adds a specified JsonValue object to the end of the array. It is called by other methods within the class and utilizes a recursive mechanism to handle nested arrays as well.
- **Parameters:** long value
- **Returns:** JsonArray
- **Calls:** add, value
- **Variables:** None

#### add
- **Intent:** The 'add' function in the JsonArray class adds a specified JsonValue object to the end of the array. It is called by other methods within the class and utilizes a recursive mechanism to handle nested arrays as well.
- **Parameters:** float value
- **Returns:** JsonArray
- **Calls:** add, value
- **Variables:** None

#### add
- **Intent:** The 'add' function in the JsonArray class adds a specified JsonValue object to the end of the array. It is called by other methods within the class and utilizes a recursive mechanism to handle nested arrays as well.
- **Parameters:** double value
- **Returns:** JsonArray
- **Calls:** add, value
- **Variables:** None

#### add
- **Intent:** The 'add' function in the JsonArray class adds a specified JsonValue object to the end of the array. It is called by other methods within the class and utilizes a recursive mechanism to handle nested arrays as well.
- **Parameters:** boolean value
- **Returns:** JsonArray
- **Calls:** add, value
- **Variables:** None

#### add
- **Intent:** The 'add' function in the JsonArray class adds a specified JsonValue object to the end of the array. It is called by other methods within the class and utilizes a recursive mechanism to handle nested arrays as well.
- **Parameters:** String value
- **Returns:** JsonArray
- **Calls:** add, value
- **Variables:** None

#### add
- **Intent:** The 'add' function in the JsonArray class adds a specified JsonValue object to the end of the array. It is called by other methods within the class and utilizes a recursive mechanism to handle nested arrays as well.
- **Parameters:** JsonValue value
- **Returns:** JsonArray
- **Calls:** add, value
- **Variables:** None

#### set
- **Intent:** The set method in the JsonArray class is used to change the value at a specific index within the array. It takes two parameters: an integer index and a JsonValue object representing the new value to be set at that index. The method returns the modified JsonArray.
- **Parameters:** int index, int value
- **Returns:** JsonArray
- **Calls:** set, value
- **Variables:** None

#### set
- **Intent:** The set method in the JsonArray class is used to change the value at a specific index within the array. It takes two parameters: an integer index and a JsonValue object representing the new value to be set at that index. The method returns the modified JsonArray.
- **Parameters:** int index, long value
- **Returns:** JsonArray
- **Calls:** set, value
- **Variables:** None

#### set
- **Intent:** The set method in the JsonArray class is used to change the value at a specific index within the array. It takes two parameters: an integer index and a JsonValue object representing the new value to be set at that index. The method returns the modified JsonArray.
- **Parameters:** int index, float value
- **Returns:** JsonArray
- **Calls:** set, value
- **Variables:** None

#### set
- **Intent:** The set method in the JsonArray class is used to change the value at a specific index within the array. It takes two parameters: an integer index and a JsonValue object representing the new value to be set at that index. The method returns the modified JsonArray.
- **Parameters:** int index, double value
- **Returns:** JsonArray
- **Calls:** set, value
- **Variables:** None

#### set
- **Intent:** The set method in the JsonArray class is used to change the value at a specific index within the array. It takes two parameters: an integer index and a JsonValue object representing the new value to be set at that index. The method returns the modified JsonArray.
- **Parameters:** int index, boolean value
- **Returns:** JsonArray
- **Calls:** set, value
- **Variables:** None

#### set
- **Intent:** The set method in the JsonArray class is used to change the value at a specific index within the array. It takes two parameters: an integer index and a JsonValue object representing the new value to be set at that index. The method returns the modified JsonArray.
- **Parameters:** int index, String value
- **Returns:** JsonArray
- **Calls:** set, value
- **Variables:** None

#### set
- **Intent:** The set method in the JsonArray class is used to change the value at a specific index within the array. It takes two parameters: an integer index and a JsonValue object representing the new value to be set at that index. The method returns the modified JsonArray.
- **Parameters:** int index, JsonValue value
- **Returns:** JsonArray
- **Calls:** set, value
- **Variables:** None

#### remove
- **Intent:** The remove method in the JsonArray class removes an element at a specified index from the array, updating the structure accordingly and potentially modifying other references to it.
- **Parameters:** int index
- **Returns:** JsonArray
- **Calls:** remove
- **Variables:** None

#### size
- **Intent:** The size method in the JsonArray class provides the total number of elements stored within the array, which is important for determining the amount of memory it occupies and how many iterations are required to process its contents.
- **Parameters:** None
- **Returns:** int
- **Calls:** size
- **Variables:** None

#### isEmpty
- **Intent:** The isEmpty method in the JsonArray class checks whether the JSON array is empty. It returns a boolean value indicating true if the array contains zero elements, and false otherwise. The method calls itself to handle recursive cases where the array may contain nested arrays or objects. This method is useful for validating or ensuring that data structures are as expected before proceeding with further processing.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** isEmpty
- **Variables:** None

#### get
- **Intent:** The get method retrieves the value at a specified index in an array.
- **Parameters:** int index
- **Returns:** JsonValue
- **Calls:** get
- **Variables:** None

#### values
- **Intent:** The values method in the JsonArray class returns a read-only list of all JSON values contained within the array. It is essential for working with JSON data where you need to access multiple elements without modifying the original array structure.
- **Parameters:** None
- **Returns:** List<JsonValue>
- **Calls:** None
- **Variables:** None

#### iterator
- **Intent:** An iterator is a tool used to traverse through collections such as arrays in Java, allowing you to access each element sequentially without changing the collection's structure.
- **Parameters:** None
- **Returns:** Iterator<JsonValue>
- **Calls:** iterator
- **Variables:** None

#### hasNext
- **Intent:** The hasNext method checks if there are any more elements in the JSON array. It returns true if there is an element available and false otherwise. The hasNext method is called by other methods in the JsonArray class to determine whether it can proceed with iterating through the array.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** hasNext
- **Variables:** None

#### next
- **Intent:** The next function in the JsonArray class returns the next element of a JSON array, which is a primitive data type that represents values such as numbers or strings. The function is called directly and can be used to traverse through the elements of a JSON array recursively.
- **Parameters:** None
- **Returns:** JsonValue
- **Calls:** next
- **Variables:** None

#### remove
- **Intent:** The remove method in the JsonArray class removes an element at a specified index from the array, updating the structure accordingly and potentially modifying other references to it.
- **Parameters:** None
- **Returns:** void
- **Calls:** remove
- **Variables:** None

#### write
- **Intent:** The write method in the JsonArray class of Java is used to serialize an array as JSON data. It takes a JsonWriter object and writes the array's elements to the specified output stream. The method is recursive, meaning it calls itself to handle nested arrays or objects within the array.
- **Parameters:** JsonWriter writer
- **Returns:** void
- **Calls:** writeArrayOpen, iterator, hasNext, write, next, writeArraySeparator, writeArrayClose
- **Variables:** iterator

#### isArray
- **Intent:** The isArray method is a function in the JsonArray class that returns a boolean indicating whether the given object is an array, allowing for easy checks in JSON data processing.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### asArray
- **Intent:** The asArray function returns a JSON array from the input object, which is useful for extracting multiple pieces of information in a structured format.
- **Parameters:** None
- **Returns:** JsonArray
- **Calls:** None
- **Variables:** None

#### hashCode
- **Intent:** The hashCode method in the JsonArray class returns an integer value that is used to uniquely identify objects of this type. It uses a recursive mechanism where it calls itself on each element of the array, ensuring that the hash code reflects the structure and content of the JSON array.
- **Parameters:** None
- **Returns:** int
- **Calls:** hashCode
- **Variables:** None

#### equals
- **Intent:** The equals method in the JsonArray class checks if two arrays are equal by comparing their contents recursively.
- **Parameters:** Object object
- **Returns:** boolean
- **Calls:** equals
- **Variables:** other

## Internal Call Relationships
- `readFrom -> asArray`
- `readFrom -> readFrom`
- `add -> add`
- `add -> value`
- `set -> set`
- `set -> value`
- `remove -> remove`
- `size -> size`
- `isEmpty -> isEmpty`
- `get -> get`
- `iterator -> iterator`
- `hasNext -> hasNext`
- `next -> next`
- `write -> writeArrayOpen`
- `write -> iterator`
- `write -> hasNext`
- `write -> write`
- `write -> next`
- `write -> writeArraySeparator`
- `write -> writeArrayClose`
- `hashCode -> hashCode`
- `equals -> equals`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `JsonArray` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `unmodifiableArray`
- `values`
- `isArray`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `value` — called by 2 function(s)
- `iterator` — called by 2 function(s)
- `hasNext` — called by 2 function(s)
- `next` — called by 2 function(s)
- `readFrom` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `readFrom` — calls itself directly
- `add` — calls itself directly
- `set` — calls itself directly
- `remove` — calls itself directly
- `size` — calls itself directly
- `isEmpty` — calls itself directly
- `get` — calls itself directly
- `iterator` — calls itself directly
- `hasNext` — calls itself directly
- `next` — calls itself directly
- `write` — calls itself directly
- `hashCode` — calls itself directly
- `equals` — calls itself directly

