# JsonObject.java

**Path:** `JsonObject.java`

**Language:** Java

## Imports
- `import java.io.IOException;`
- `import java.io.ObjectInputStream;`
- `import java.io.Reader;`
- `import java.util.ArrayList;`
- `import java.util.Collections;`
- `import java.util.Iterator;`
- `import java.util.List;`
- `import com.eclipsesource.json.JsonObject.Member;`

## Member Variables

### JsonObject
- **names** `List<String>`
- **values** `List<JsonValue>`
- **table** `HashIndexTable`

### Member
- **name** `String`
- **value** `JsonValue`

## Functions

### JsonObject

#### JsonObject
- **Intent:** JsonObject constructor initializes a new JsonObject instance, making it unmodifiable if specified.
- **Parameters:** None
- **Returns:** constructor
- **Calls:** updateHashIndex
- **Variables:** None

#### JsonObject
- **Intent:** JsonObject constructor initializes a new JsonObject instance, making it unmodifiable if specified.
- **Parameters:** JsonObject object
- **Returns:** constructor
- **Calls:** updateHashIndex
- **Variables:** None

#### JsonObject
- **Intent:** JsonObject constructor initializes a new JsonObject instance, making it unmodifiable if specified.
- **Parameters:** JsonObject object, boolean unmodifiable
- **Returns:** constructor
- **Calls:** updateHashIndex
- **Variables:** None

#### readFrom
- **Intent:** readFrom reads a JsonObject from a string.
- **Parameters:** Reader reader
- **Returns:** JsonObject
- **Calls:** asObject, readFrom
- **Variables:** None

#### readFrom
- **Intent:** readFrom reads a JsonObject from a string.
- **Parameters:** String string
- **Returns:** JsonObject
- **Calls:** asObject, readFrom
- **Variables:** None

#### unmodifiableObject
- **Intent:** unmodifiableObject creates an unmodifiable copy of a JsonObject.
- **Parameters:** JsonObject object
- **Returns:** JsonObject
- **Calls:** None
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, int value
- **Returns:** JsonObject
- **Calls:** add, value, size, hashSlotFor
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, long value
- **Returns:** JsonObject
- **Calls:** add, value, size, hashSlotFor
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, float value
- **Returns:** JsonObject
- **Calls:** add, value, size, hashSlotFor
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, double value
- **Returns:** JsonObject
- **Calls:** add, value, size, hashSlotFor
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, boolean value
- **Returns:** JsonObject
- **Calls:** add, value, size, hashSlotFor
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, String value
- **Returns:** JsonObject
- **Calls:** add, value, size, hashSlotFor
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, JsonValue value
- **Returns:** JsonObject
- **Calls:** add, value, size, hashSlotFor
- **Variables:** None

#### set
- **Intent:** getDouble retrieves the double value of an existing member in the JsonObject.
- **Parameters:** String name, int value
- **Returns:** JsonObject
- **Calls:** set, value, indexOf, add, size
- **Variables:** None

#### set
- **Intent:** getDouble retrieves the double value of an existing member in the JsonObject.
- **Parameters:** String name, long value
- **Returns:** JsonObject
- **Calls:** set, value, indexOf, add, size
- **Variables:** None

#### set
- **Intent:** getDouble retrieves the double value of an existing member in the JsonObject.
- **Parameters:** String name, float value
- **Returns:** JsonObject
- **Calls:** set, value, indexOf, add, size
- **Variables:** None

#### set
- **Intent:** getDouble retrieves the double value of an existing member in the JsonObject.
- **Parameters:** String name, double value
- **Returns:** JsonObject
- **Calls:** set, value, indexOf, add, size
- **Variables:** None

#### set
- **Intent:** getDouble retrieves the double value of an existing member in the JsonObject.
- **Parameters:** String name, boolean value
- **Returns:** JsonObject
- **Calls:** set, value, indexOf, add, size
- **Variables:** None

#### set
- **Intent:** getDouble retrieves the double value of an existing member in the JsonObject.
- **Parameters:** String name, String value
- **Returns:** JsonObject
- **Calls:** set, value, indexOf, add, size
- **Variables:** None

#### set
- **Intent:** getDouble retrieves the double value of an existing member in the JsonObject.
- **Parameters:** String name, JsonValue value
- **Returns:** JsonObject
- **Calls:** set, value, indexOf, add, size
- **Variables:** index

#### remove
- **Intent:** updateHashIndex updates the hash index of all members in the JsonObject.
- **Parameters:** String name
- **Returns:** JsonObject
- **Calls:** indexOf, remove
- **Variables:** index

#### contains
- **Intent:** getString retrieves the string value of an existing member in the JsonObject.
- **Parameters:** String name
- **Returns:** boolean
- **Calls:** contains
- **Variables:** None

#### merge
- **Intent:** size returns the number of members in the JsonObject.
- **Parameters:** JsonObject object
- **Returns:** JsonObject
- **Calls:** set
- **Variables:** member

#### get
- **Intent:** isEmpty checks if the JsonObject is empty.
- **Parameters:** String name
- **Returns:** JsonValue
- **Calls:** indexOf, get, hashSlotFor
- **Variables:** index

#### getInt
- **Intent:** names returns a list of all member names in the JsonObject.
- **Parameters:** String name, int defaultValue
- **Returns:** int
- **Calls:** get, asInt
- **Variables:** value

#### getLong
- **Intent:** iterator iterates over the members in the JsonObject.
- **Parameters:** String name, long defaultValue
- **Returns:** long
- **Calls:** get, asLong
- **Variables:** value

#### getFloat
- **Intent:** hasNext checks if there are more members to iterate over.
- **Parameters:** String name, float defaultValue
- **Returns:** float
- **Calls:** get, asFloat
- **Variables:** value

#### getDouble
- **Intent:** next retrieves the next member from the iteration.
- **Parameters:** String name, double defaultValue
- **Returns:** double
- **Calls:** get, asDouble
- **Variables:** value

#### getBoolean
- **Intent:** remove removes the current member being iterated over.
- **Parameters:** String name, boolean defaultValue
- **Returns:** boolean
- **Calls:** get, asBoolean
- **Variables:** value

#### getString
- **Intent:** write writes the JsonObject to a JsonWriter.
- **Parameters:** String name, String defaultValue
- **Returns:** String
- **Calls:** get, asString
- **Variables:** value

#### size
- **Intent:** isObject checks if the object is an instance of JsonObject.
- **Parameters:** None
- **Returns:** int
- **Calls:** size
- **Variables:** None

#### isEmpty
- **Intent:** asObject converts the JsonObject to an Object.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** isEmpty
- **Variables:** None

#### names
- **Intent:** hashCode calculates a hash code for the JsonObject.
- **Parameters:** None
- **Returns:** List<String>
- **Calls:** None
- **Variables:** None

#### iterator
- **Intent:** equals compares two JsonObject instances for equality.
- **Parameters:** None
- **Returns:** Iterator<Member>
- **Calls:** iterator
- **Variables:** namesIterator, valuesIterator

#### hasNext
- **Intent:** indexOf searches for a member in the JsonObject by name.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** hasNext
- **Variables:** None

#### next
- **Intent:** readObject reads a JsonObject from an ObjectInputStream.
- **Parameters:** None
- **Returns:** Member
- **Calls:** next
- **Variables:** name, value

#### remove
- **Intent:** updateHashIndex updates the hash index of all members in the JsonObject.
- **Parameters:** None
- **Returns:** void
- **Calls:** indexOf, remove
- **Variables:** None

#### write
- **Intent:** Member is a constructor used to create individual JSON object members.
- **Parameters:** JsonWriter writer
- **Returns:** void
- **Calls:** writeObjectOpen, iterator, hasNext, writeMemberName, next, writeMemberSeparator, write, writeObjectSeparator, writeObjectClose
- **Variables:** namesIterator, valuesIterator

#### isObject
- **Intent:** getName retrieves the name of a Member.
- **Parameters:** None
- **Returns:** boolean
- **Calls:** None
- **Variables:** None

#### asObject
- **Intent:** getValue retrieves the value of a Member.
- **Parameters:** None
- **Returns:** JsonObject
- **Calls:** None
- **Variables:** None

#### hashCode
- **Intent:** hashCode calculates a hash code for a Member.
- **Parameters:** None
- **Returns:** int
- **Calls:** hashCode
- **Variables:** result

#### equals
- **Intent:** equals compares two Member instances for equality.
- **Parameters:** Object obj
- **Returns:** boolean
- **Calls:** equals
- **Variables:** other

#### indexOf
- **Intent:** HashIndexTable is a class that manages the index table for the JsonObject.
- **Parameters:** String name
- **Returns:** int
- **Calls:** get, equals
- **Variables:** index

#### readObject
- **Intent:** HashIndexTable constructor initializes a new HashIndexTable instance.
- **Parameters:** ObjectInputStream inputStream
- **Returns:** void
- **Calls:** updateHashIndex
- **Variables:** None

#### updateHashIndex
- **Intent:** add adds a new member to the HashIndexTable with the specified name and index.
- **Parameters:** None
- **Returns:** void
- **Calls:** size, add, get
- **Variables:** size, i


### Member

#### Member
- **Intent:** remove removes a member from the HashIndexTable by index.
- **Parameters:** String name, JsonValue value
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### getName
- **Intent:** get retrieves the value of an existing member in the HashIndexTable.
- **Parameters:** None
- **Returns:** String
- **Calls:** None
- **Variables:** None

#### getValue
- **Intent:** hashSlotFor calculates the hash slot for an object in the HashIndexTable.
- **Parameters:** None
- **Returns:** JsonValue
- **Calls:** None
- **Variables:** None

#### hashCode
- **Intent:** hashCode calculates a hash code for a Member.
- **Parameters:** None
- **Returns:** int
- **Calls:** hashCode
- **Variables:** result

#### equals
- **Intent:** equals compares two Member instances for equality.
- **Parameters:** Object object
- **Returns:** boolean
- **Calls:** equals
- **Variables:** other


### HashIndexTable

#### HashIndexTable
- **Intent:** The HashIndexTable class is a custom data structure used for managing indexing in Java, particularly useful for applications that require fast lookups based on keys. It utilizes hashing algorithms to efficiently store and retrieve elements, making it an essential tool for applications such as databases, caching systems, and more.
- **Parameters:** None
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### HashIndexTable
- **Intent:** The HashIndexTable class is a custom data structure used for managing indexing in Java, particularly useful for applications that require fast lookups based on keys. It utilizes hashing algorithms to efficiently store and retrieve elements, making it an essential tool for applications such as databases, caching systems, and more.
- **Parameters:** HashIndexTable original
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### add
- **Intent:** remove removes a member from the JsonObject with the specified name.
- **Parameters:** String name, int index
- **Returns:** void
- **Calls:** add, value, size, hashSlotFor
- **Variables:** slot

#### remove
- **Intent:** updateHashIndex updates the hash index of all members in the JsonObject.
- **Parameters:** int index
- **Returns:** void
- **Calls:** indexOf, remove
- **Variables:** i

#### get
- **Intent:** isEmpty checks if the JsonObject is empty.
- **Parameters:** Object name
- **Returns:** int
- **Calls:** indexOf, get, hashSlotFor
- **Variables:** slot

#### hashSlotFor
- **Intent:** The hashSlotFor function takes an object as input and returns the index of the slot in a hash table where that object should be stored based on its unique hash code.
- **Parameters:** Object element
- **Returns:** int
- **Calls:** hashCode
- **Variables:** None

## Internal Call Relationships
- `JsonObject -> updateHashIndex`
- `readFrom -> asObject`
- `readFrom -> readFrom`
- `add -> add`
- `add -> value`
- `add -> size`
- `add -> hashSlotFor`
- `set -> set`
- `set -> value`
- `set -> indexOf`
- `set -> add`
- `set -> size`
- `remove -> indexOf`
- `remove -> remove`
- `contains -> contains`
- `merge -> set`
- `get -> indexOf`
- `get -> get`
- `get -> hashSlotFor`
- `getInt -> get`
- `getInt -> asInt`
- `getLong -> get`
- `getLong -> asLong`
- `getFloat -> get`
- `getFloat -> asFloat`
- `getDouble -> get`
- `getDouble -> asDouble`
- `getBoolean -> get`
- `getBoolean -> asBoolean`
- `getString -> get`
- `getString -> asString`
- `size -> size`
- `isEmpty -> isEmpty`
- `iterator -> iterator`
- `hasNext -> hasNext`
- `next -> next`
- `write -> writeObjectOpen`
- `write -> iterator`
- `write -> hasNext`
- `write -> writeMemberName`
- `write -> next`
- `write -> writeMemberSeparator`
- `write -> write`
- `write -> writeObjectSeparator`
- `write -> writeObjectClose`
- `hashCode -> hashCode`
- `equals -> equals`
- `indexOf -> get`
- `indexOf -> equals`
- `readObject -> updateHashIndex`
- `updateHashIndex -> size`
- `updateHashIndex -> add`
- `updateHashIndex -> get`
- `hashSlotFor -> hashCode`

## Entry Points
> These functions are never called from anywhere in the project.

- `JsonObject`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `Member` — never called
- `HashIndexTable` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `unmodifiableObject`
- `names`
- `isObject`
- `getName`
- `getValue`
- `merge`
- `getInt`
- `getLong`
- `getFloat`
- `getDouble`
- `getBoolean`
- `getString`
- `readObject`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `get` — called by 9 function(s)
- `size` — called by 4 function(s)
- `add` — called by 3 function(s)
- `indexOf` — called by 3 function(s)
- `updateHashIndex` — called by 2 function(s)

## Recursive Functions
> These functions call themselves directly.

- `readFrom` — calls itself directly
- `add` — calls itself directly
- `size` — calls itself directly
- `set` — calls itself directly
- `remove` — calls itself directly
- `contains` — calls itself directly
- `get` — calls itself directly
- `isEmpty` — calls itself directly
- `iterator` — calls itself directly
- `hasNext` — calls itself directly
- `next` — calls itself directly
- `write` — calls itself directly
- `hashCode` — calls itself directly
- `equals` — calls itself directly

## Circular Call Warnings
> These functions form mutual or chain circular call chains.

- `indexOf → get`

## Longest Execution Path
- `JsonObject → updateHashIndex → add → hashSlotFor → hashCode`

