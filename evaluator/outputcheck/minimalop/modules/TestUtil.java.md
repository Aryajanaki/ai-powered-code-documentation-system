# TestUtil.java

**Path:** `TestUtil.java`

**Language:** Java

## Imports
- `import static org.junit.Assert.assertEquals;`
- `import static org.junit.Assert.assertNotNull;`
- `import java.io.ByteArrayInputStream;`
- `import java.io.ByteArrayOutputStream;`
- `import java.io.IOException;`
- `import java.io.ObjectInputStream;`
- `import java.io.ObjectOutputStream;`

## Functions

### TestUtil

#### assertException
- **Intent:** The assertException function in the TestUtil class is used to verify that a specific exception of type T is thrown when a given runnable executes. It sets up the necessary conditions, calls an adapted version of the runnable, and then checks if an exception of the specified type was thrown. The function uses recursion to adapt the runnable's output into a suitable format for comparison with the expected exception.
- **Parameters:** Class<T> type, String message, Runnable runnable
- **Returns:** T
- **Calls:** assertException, adapt, assertEquals, catchException, assertNotNull, getName
- **Variables:** None

#### assertException
- **Intent:** The assertException function in the TestUtil class is used to verify that a specific exception of type T is thrown when a given runnable executes. It sets up the necessary conditions, calls an adapted version of the runnable, and then checks if an exception of the specified type was thrown. The function uses recursion to adapt the runnable's output into a suitable format for comparison with the expected exception.
- **Parameters:** Class<T> type, String message, RunnableEx runnable
- **Returns:** T
- **Calls:** assertException, adapt, assertEquals, catchException, assertNotNull, getName
- **Variables:** exception

#### assertException
- **Intent:** The assertException function in the TestUtil class is used to verify that a specific exception of type T is thrown when a given runnable executes. It sets up the necessary conditions, calls an adapted version of the runnable, and then checks if an exception of the specified type was thrown. The function uses recursion to adapt the runnable's output into a suitable format for comparison with the expected exception.
- **Parameters:** Class<T> type, Runnable runnable
- **Returns:** T
- **Calls:** assertException, adapt, assertEquals, catchException, assertNotNull, getName
- **Variables:** None

#### assertException
- **Intent:** The assertException function in the TestUtil class is used to verify that a specific exception of type T is thrown when a given runnable executes. It sets up the necessary conditions, calls an adapted version of the runnable, and then checks if an exception of the specified type was thrown. The function uses recursion to adapt the runnable's output into a suitable format for comparison with the expected exception.
- **Parameters:** Class<T> type, RunnableEx runnable
- **Returns:** T
- **Calls:** assertException, adapt, assertEquals, catchException, assertNotNull, getName
- **Variables:** exception

#### catchException
- **Intent:** The catchException function in the TestUtil class attempts to execute a given RunnableEx and handle any exceptions that occur during its execution. It catches the caught exception and provides an optional T type as the return value based on whether the exception's type is assignable from the provided type.
- **Parameters:** RunnableEx runnable, Class<T> type
- **Returns:** T
- **Calls:** run
- **Variables:** message

#### serializeAndDeserialize
- **Intent:** The serializeAndDeserialize method in the TestUtil class takes an instance of any object of type T, converts it to a serialized byte array using the serialize method, and then deserializes that byte array back into the original object using the deserialize method. It is used for testing purposes to ensure that serialization and deserialization processes work correctly.
- **Parameters:** T instance
- **Returns:** T
- **Calls:** deserialize, serialize
- **Variables:** None

#### serialize
- **Intent:** The serialize method in the TestUtil class converts an input object into a byte array using serialization techniques.
- **Parameters:** Object object
- **Returns:** byte[]
- **Calls:** None
- **Variables:** outputStream

#### deserialize
- **Intent:** The deserialize method in the TestUtil class takes a byte array as input and returns an object. It uses the readObject method to reconstruct the original object from the serialized data in the byte array. The code style of this method is partially documented, which can make it harder for other developers to understand how to use it.
- **Parameters:** byte[] bytes
- **Returns:** Object
- **Calls:** readObject
- **Variables:** inputStream

#### adapt
- **Intent:** The adapt method in the TestUtil class accepts a final Runnable and returns an instance of RunnableEx. It modifies the behavior or functionality of the input Runnable to meet specific test requirements or use cases, often in scenarios where traditional methods do not suffice.
- **Parameters:** final Runnable runnable
- **Returns:** RunnableEx
- **Calls:** None
- **Variables:** None

#### run
- **Intent:** The run method in the RunnableEx class, a subclass of Runnable, is responsible for executing the code defined within it. It takes no parameters and returns void, meaning it does not return any value. The method calls itself directly, which means it performs recursive execution. This structure allows the method to call itself multiple times, potentially leading to infinite recursion if not handled properly.
- **Parameters:** None
- **Returns:** void
- **Calls:** run
- **Variables:** None


### RunnableEx

#### run
- **Intent:** The run method in the RunnableEx class, a subclass of Runnable, is responsible for executing the code defined within it. It takes no parameters and returns void, meaning it does not return any value. The method calls itself directly, which means it performs recursive execution. This structure allows the method to call itself multiple times, potentially leading to infinite recursion if not handled properly.
- **Parameters:** None
- **Returns:** void
- **Calls:** run
- **Variables:** None

## Internal Call Relationships
- `assertException -> assertException`
- `assertException -> adapt`
- `assertException -> assertEquals`
- `assertException -> catchException`
- `assertException -> assertNotNull`
- `assertException -> getName`
- `catchException -> run`
- `serializeAndDeserialize -> deserialize`
- `serializeAndDeserialize -> serialize`
- `deserialize -> readObject`
- `run -> run`

## Exported Functions
> Not called within this file but used by other files in the project.

- `serializeAndDeserialize`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `run` — called by 2 function(s)
- `assertException` — called by 1 function(s)
- `adapt` — called by 1 function(s)
- `assertEquals` — called by 1 function(s)
- `catchException` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `assertException` — calls itself directly
- `run` — calls itself directly

## Longest Execution Path
- `serializeAndDeserialize → deserialize → readObject`

