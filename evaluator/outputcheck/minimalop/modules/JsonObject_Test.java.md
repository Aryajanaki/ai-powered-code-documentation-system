# JsonObject_Test.java

**Path:** `JsonObject_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static com.eclipsesource.json.TestUtil.serializeAndDeserialize;`
- `import static org.junit.Assert.assertEquals;`
- `import static org.junit.Assert.assertFalse;`
- `import static org.junit.Assert.assertNotEquals;`
- `import static org.junit.Assert.assertNull;`
- `import static org.junit.Assert.assertSame;`
- `import static org.junit.Assert.assertTrue;`
- `import static org.mockito.Mockito.inOrder;`
- `import static org.mockito.Mockito.mock;`
- `import java.io.IOException;`
- `import java.io.StringReader;`
- `import java.util.ConcurrentModificationException;`
- `import java.util.Iterator;`
- `import java.util.List;`
- `import java.util.NoSuchElementException;`
- `import org.junit.Before;`
- `import org.junit.Test;`
- `import org.mockito.InOrder;`
- `import com.eclipsesource.json.JsonObject.HashIndexTable;`
- `import com.eclipsesource.json.JsonObject.Member;`

## Member Variables

### JsonObject_Test
- **object** `JsonObject`

## Functions

### JsonObject_Test

#### setUp
- **Intent:** **Constructor**.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### copyConstructor_failsWithNull
- **Intent:** **add Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** **equals Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** get, add, remove, merge
- **Variables:** None

#### copyConstructor_hasSameValues
- **Intent:** **hashCode Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, names, assertSame, get
- **Variables:** copy

#### copyConstructor_worksOnSafeCopy
- **Intent:** **memberEquals Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertTrue, isEmpty
- **Variables:** copy

#### unmodifiableObject_hasSameValues
- **Intent:** **memberName Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, unmodifiableObject, assertEquals, names, assertSame, get
- **Variables:** unmodifiableObject

#### unmodifiableObject_reflectsChanges
- **Intent:** **memberSeparator Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** unmodifiableObject, add, assertEquals, names, assertSame, get
- **Variables:** unmodifiableObject

#### unmodifiableObject_preventsModification
- **Intent:** **serializeAndDeserialize Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** unmodifiableObject, add
- **Variables:** unmodifiableObject

#### readFrom_reader
- **Intent:** **asInt Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, readFrom, add
- **Variables:** None

#### readFrom_string
- **Intent:** **asLong Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, readFrom, add
- **Variables:** None

#### readFrom_illegalJson
- **Intent:** **asFloat Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** readFrom
- **Variables:** None

#### readFrom_wrongJsonType
- **Intent:** **asDouble Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** readFrom
- **Variables:** None

#### isEmpty_trueAfterCreation
- **Intent:** **asBoolean Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isEmpty
- **Variables:** None

#### isEmpty_falseAfterAdd
- **Intent:** **getValue Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertFalse, isEmpty
- **Variables:** None

#### size_zeroAfterCreation
- **Intent:** The size_zeroAfterCreation function in the JsonObject_Test class ensures that a newly created JSON object has zero elements. It asserts that the size of the created JSON object is equal to 0, demonstrating proper object initialization and maintaining correct structure.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, size
- **Variables:** None

#### size_oneAfterAdd
- **Intent:** The size_oneAfterAdd method in the JsonObject_Test class increases the size of a JSON object by one after an element is added to it. It uses the add, assertEquals, and size methods from other classes, demonstrating how these are utilized together to test the functionality of the object.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, size
- **Variables:** None

#### keyRepetition_allowsMultipleEntries
- **Intent:** The keyRepetition_allowsMultipleEntries function in the JsonObject_Test class is responsible for ensuring that a JSON object can contain multiple entries with the same key. It takes no parameters and does not return any value. The function calls methods like add, assertEquals, and size to validate the functionality of adding entries with duplicate keys.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, size
- **Variables:** None

#### keyRepetition_getsLastEntry
- **Intent:** The method keyRepetition_getsLastEntry in the JsonObject_Test class is designed to test whether a specific key is correctly added and retrieved from a JSON object. It calls the add, assertEquals, and getString methods internally to ensure that the key-value pair is accurately stored and retrieved by the JSON object.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, getString
- **Variables:** None

#### keyRepetition_equalityConsidersRepetitions
- **Intent:** The keyRepetition_equalityConsidersRepetitions method in the JsonObject_Test class is used to verify that an object's key repetition does not affect equality checks. It takes in two properties, onlyFirstProperty and bothProperties, and calls the add and assertNotEquals methods to ensure that these properties are added to a JSON object without causing any repetitions or affecting their equality when compared with other objects.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertNotEquals, assertEquals
- **Variables:** onlyFirstProperty, bothProperties

#### names_emptyAfterCreation
- **Intent:** The names_emptyAfterCreation method in the JsonObject_Test class verifies that a newly created JSON object is indeed empty after its initialization. This method uses assertions to check if the JSON object is empty, calling other helper methods like assertTrue, isEmpty, and names. The file size of this test case is large due to its numerous lines of code, indicating a complex test scenario involving several parts of the JSON structure and validation. The code style is poorly-documented, which can make it difficult for developers to understand the purpose and functionality of the method without additional context or documentation.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isEmpty, names
- **Variables:** None

#### names_containsNameAfterAdd
- **Intent:** The names_containsNameAfterAdd function in the JsonObject_Test class checks if a new name is added to the list of names and verifies that it exists after the addition. It calls various methods such as add, names, assertEquals, size, and get. The function's code style is poorly-documented, making it difficult for others to understand its purpose or functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, names, assertEquals, size, get
- **Variables:** names

#### names_reflectsChanges
- **Intent:** The names_reflectsChanges function within the JsonObject_Test class is designed to verify that the names stored in a JSON object are correctly reflected when it's modified and checked. It calls several other methods such as names, add, assertEquals, size, and get on the JSON object. The file size of this test case is large, indicating that it contains a significant amount of code. The function lacks proper documentation, which can make it difficult for others to understand its purpose or how to use it effectively.
- **Parameters:** None
- **Returns:** void
- **Calls:** names, add, assertEquals, size, get
- **Variables:** names

#### names_preventsModification
- **Intent:** The names_preventsModification function in the JsonObject_Test class is designed to prevent any modifications to the 'names' variable. It calls the names method and then proceeds to the add method to add new entries to the 'names' list. This function is significant as it ensures that once a set of names is initialized, they cannot be altered by any other operations within the class or outside of it.
- **Parameters:** None
- **Returns:** void
- **Calls:** names, add
- **Variables:** names

#### iterator_isEmptyAfterCreation
- **Intent:** The iterator_isEmptyAfterCreation function in the JsonObject_Test class takes a JSON object and checks if it is empty after creation by using its iterator.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, hasNext, iterator
- **Variables:** None

#### iterator_hasNextAfterAdd
- **Intent:** The iterator_hasNextAfterAdd function in the JsonObject_Test class is designed to test whether an iterator correctly indicates that there are more elements available after adding a new item to the object, ensuring proper handling of data structures like JSON objects.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, iterator, assertTrue, hasNext
- **Variables:** iterator

#### iterator_nextReturnsActualValue
- **Intent:** The iterator_nextReturnsActualValue method in the JsonObject_Test class is designed to test the behavior of the next method of the Java Iterator interface when used with a JsonObject object. Specifically, it ensures that the next method returns the actual value associated with the current entry in the iterator, rather than possibly returning null.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, iterator, assertEquals, next
- **Variables:** iterator

#### iterator_nextProgressesToNextValue
- **Intent:** The iterator_nextProgressesToNextValue function in the JsonObject_Test class moves through a JSON object, iterating over its properties to find and verify that certain values have been successfully incremented.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, iterator, next, assertTrue, hasNext, assertEquals
- **Variables:** iterator

#### iterator_nextFailsAtEnd
- **Intent:** The iterator_nextFailsAtEnd function in the JsonObject_Test class is designed to simulate a scenario where an iteration of a JSON object fails when attempting to access its last element. This function calls the iterator and next methods, which are responsible for navigating through the elements of a collection (in this case, a JSON object). By failing to properly terminate or navigate beyond the end of the collection, the function demonstrates how to handle unexpected conditions in iterative operations on data structures like JSON objects.
- **Parameters:** None
- **Returns:** void
- **Calls:** iterator, next
- **Variables:** iterator

#### iterator_doesNotAllowModification
- **Intent:** The iterator_doesNotAllowModification method in the JsonObject_Test class does not allow modification of the object while iterating through it.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, iterator, next, remove
- **Variables:** iterator

#### iterator_detectsConcurrentModification
- **Intent:** The iterator_detectsConcurrentModification function in the JsonObject_Test class is designed to detect concurrent modifications during the iteration process of a JSON object. It ensures that any attempts to modify or add elements while iterating over the JSON data do not result in unexpected behavior, such as exceptions or incorrect results from the next() method.
- **Parameters:** None
- **Returns:** void
- **Calls:** iterator, add, next
- **Variables:** iterator

#### get_failsWithNullName
- **Intent:** The get_failsWithNullName function in the JsonObject_Test class is designed to test whether an exception is thrown when a JSON object with a null name is passed to a method that requires non-null names. It uses the assertException method to verify that the appropriate exception is thrown during this process, ensuring that the function behaves as expected when encountering invalid input.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** **equals Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** get, add, remove, merge
- **Variables:** None

#### get_returnsNullForNonExistingMember
- **Intent:** The get_returnsNullForNonExistingMember method in the JsonObject_Test class returns null for any non-existing member of a JSON object when tested with poor documentation and code style.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertNull, get
- **Variables:** None

#### get_returnsValueForName
- **Intent:** The get_returnsValueForName method in the JsonObject_Test class is designed to fetch a value by its name from a JSON object and return it. This method accepts a JSON object as input, retrieves a specific value using the provided name, and compares this retrieved value with an expected result. It then asserts that the retrieved value matches the expected value, ensuring that the method works correctly for various scenarios.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, get
- **Variables:** None

#### get_returnsLastValueForName
- **Intent:** The get_returnsLastValueForName function takes a string parameter, searches for the last occurrence of that string in a list of strings, and then retrieves the value associated with that last occurrence. It does this by calling the add, assertEquals, and get methods to manipulate a JSON object. The method has a large file size and is poorly-documented, making it difficult for other developers to understand its purpose and functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, get
- **Variables:** None

#### get_int_returnsValueFromMember
- **Intent:** The get_int_returnsValueFromMember function in the JsonObject_Test class does not return a value but modifies an integer through method calls such as add, assertEquals, and getInt.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, getInt
- **Variables:** None

#### get_int_returnsDefaultForMissingMember
- **Intent:** The get_int_returnsDefaultForMissingMember method in the JsonObject_Test class is designed to test that when a missing member is accessed in an JSON object using the getInt() method, it returns the default value for the integer type.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, getInt
- **Variables:** None

#### get_long_returnsValueFromMember
- **Intent:** The get_long_returnsValueFromMember function in the JsonObject_Test class is designed to set a long value using the add method and then verify that the returned value from the getLong method matches the expected value. It is an entry point for testing functionality related to long values within JSON objects.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, getLong
- **Variables:** None

#### get_long_returnsDefaultForMissingMember
- **Intent:** The get_long_returnsDefaultForMissingMember function in the JsonObject_Test class does not check if a long property exists before attempting to retrieve its value using getLong, which can lead to a runtime exception if the property is missing. This results in an empty string being returned instead of throwing an exception, indicating that the test should fail unless the property is properly defined in the JSON data.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, getLong
- **Variables:** None

#### get_float_returnsValueFromMember
- **Intent:** The get_float_returnsValueFromMember function in the JsonObject_Test class does not appear to have any documented functionality. It appears to be a placeholder or stub that needs to be implemented to properly test the behavior of the JsonObject class, but it does not return any value and makes calls to add, assertEquals, and getFloat.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, getFloat
- **Variables:** None

#### get_float_returnsDefaultForMissingMember
- **Intent:** The get_float_returnsDefaultForMissingMember function in the JsonObject_Test class is used to ensure that when a float value is requested from an object that does not contain it, the function returns a default value instead of throwing an exception. This method tests whether the function handles cases where the key 'floatKey' is missing from the JsonObject, and it checks if it returns zero as a default.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, getFloat
- **Variables:** None

#### get_double_returnsValueFromMember
- **Intent:** The get_double_returnsValueFromMember function is a method within the JsonObject_Test class that returns nothing. It accesses and compares values using methods like add, assertEquals, and getDouble. The function is part of a larger unit test to ensure accurate manipulation of JSON data objects.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, getDouble
- **Variables:** None

#### get_double_returnsDefaultForMissingMember
- **Intent:** The get_double_returnsDefaultForMissingMember function in the JsonObject_Test class takes no arguments and returns nothing. It calls the assertEquals method to verify that the result of the getDouble method on a JSON object is not null, which would be a typical way to handle missing members gracefully.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, getDouble
- **Variables:** None

#### get_boolean_returnsValueFromMember
- **Intent:** The get_boolean_returnsValueFromMember method in the JsonObject_Test class does not return any value directly, but it calls other methods on the same object (add, assertTrue, and getBoolean) to perform assertions related to the boolean state of a JSON object. This function serves as an entry point for verifying certain aspects of how the JSON handling functions within the tested class work, ensuring that the methods behave as expected.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertTrue, getBoolean
- **Variables:** None

#### get_boolean_returnsDefaultForMissingMember
- **Intent:** The get_boolean_returnsDefaultForMissingMember function in the JsonObject_Test class does not return a boolean value when a missing member is encountered. Instead, it uses assertFalse to verify that no such member exists.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, getBoolean
- **Variables:** None

#### get_string_returnsValueFromMember
- **Intent:** The get_string_returnsValueFromMember function in the JsonObject_Test class is responsible for adding a string to a JSON object using the add method and then verifying that the value is correct with an assertion. It also calls the getString method on the JSON object to retrieve the added string and asserts its value against expected data.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, getString
- **Variables:** None

#### get_string_returnsDefaultForMissingMember
- **Intent:** The get_string_returnsDefaultForMissingMember function in the JsonObject_Test class checks that when a string is retrieved from an object using the getString method, it returns a default value if the key is missing. The function uses assertions to verify this behavior, ensuring that the default value is correctly set and used when the key does not exist in the JSON object being tested.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, getString
- **Variables:** None

#### add_failsWithNullName
- **Intent:** The function add_failsWithNullName in the JsonObject_Test class is designed to verify that adding a JSON object with a null name fails, as per the specified requirements and expectations.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** **equals Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** get, add, remove, merge
- **Variables:** None

#### add_int
- **Intent:** The add_int function in the JsonObject_Test class takes an integer as a parameter and adds it to the internal state of the object being tested. It then compares the updated value with an expected result using the assertEquals method, and finally returns no value (void). The toString method is called on the object to return a string representation of its current state for logging or debugging purposes.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_int_enablesChaining
- **Intent:** The add_int_enablesChaining function in the JsonObject_Test class adds an integer to a JSON object and enables chaining, which means it can be called without using the return keyword.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, add
- **Variables:** None

#### add_long
- **Intent:** The add_long function in the JsonObject_Test class takes a long integer as an argument and adds it to a JSON object using the add method. It then asserts that the addition results in the expected value with the assertEquals method, formats the JSON object for verification with the toString method. The size of this function is large, requiring careful consideration due to its complexity.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_long_enablesChaining
- **Intent:** The add_long_enablesChaining method in the JsonObject_Test class sets up the system for testing long-lasting chainable operations with JsonObject, enabling chaining by returning this.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, add
- **Variables:** None

#### add_float
- **Intent:** The add_float method in the JsonObject_Test class adds a floating-point number to a JSON object and verifies that the addition operation is correctly performed. It calls other methods such as add, assertEquals, and toString to perform these operations. The method returns nothing (void) and requires a large file size due to its complexity, and it lacks proper documentation.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_float_enablesChaining
- **Intent:** The add_float_enablesChaining method in the JsonObject_Test class takes a float value as an argument and returns void. It calls the assertSame method to ensure that the input value is indeed a float. Additionally, it calls the add method to add the input value to a data structure. This function is part of a larger suite designed to test the functionality of objects in a JSON format, specifically focusing on how to handle and validate float values within the context of the testing environment.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, add
- **Variables:** None

#### add_double
- **Intent:** The add_double function in the JsonObject_Test class adds a double value to an object and ensures that the result is correctly compared with expected values. It calls other methods like add, assertEquals, and toString to manage data storage and comparison. The large file size and poorly-documented code style indicate that this method is complex, requiring careful documentation and maintenance.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_double_enablesChaining
- **Intent:** The add_double_enablesChaining function in the JsonObject_Test class is designed to enable chaining of method calls on an instance of the JsonObject class by returning this at various points within its implementation, allowing for a more readable and fluent interface when constructing JSON objects. This feature enhances code readability by enabling developers to continue building JSON structures in a more natural way, similar to string concatenation.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, add
- **Variables:** None

#### add_boolean
- **Intent:** The add_boolean function in the JsonObject_Test class is designed to add a boolean value to a JSON object. It takes no parameters and returns no value. The function makes calls to other methods such as add, assertEquals, and toString to ensure that the JSON object is correctly formatted and that the boolean value is added properly.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_boolean_enablesChaining
- **Intent:** The add_boolean_enablesChaining function in the JsonObject_Test class is used to enable chaining operations on a JSON object. This means that it modifies or adds properties to a JSON object directly from within a method call, allowing for a more readable and fluent API.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, add
- **Variables:** None

#### add_string
- **Intent:** The add_string method in the JsonObject_Test class adds a string to the JSON object being tested.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_string_toleratesNull
- **Intent:** The add_string_toleratesNull function in the JsonObject_Test class adds a string property to the JSON object while gracefully handling null values. It uses the add method to set the property, ensuring that if provided with null, it will not raise an error but simply be ignored. The test ensures that this functionality works as expected with various inputs including null and non-null strings.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_string_enablesChaining
- **Intent:** The add_string_enablesChaining function in the JsonObject_Test class is designed to enable chaining operations when adding strings to a JSON object. This method takes a string as input and adds it to the JSON object being tested, allowing for more readable and concise code. The return value of this function is void, meaning it doesn't produce any output.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, add
- **Variables:** None

#### add_jsonNull
- **Intent:** The add_jsonNull method in the JsonObject_Test class is designed to accept an object or value as a parameter and append it to the JSON string representation of a specific object. This method takes no returns, which means it modifies the original object but does not return anything. It interacts with other methods like add to add elements to the JSON structure and uses assertions from assertEquals to validate the correctness of the addition operation. The code is quite large, which suggests it might be used in a complex test scenario involving various JSON manipulations.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_jsonArray
- **Intent:** The add_jsonArray function in the JsonObject_Test class adds a JSON array to a specified key in a JSON object. It takes no parameters and does not return any value, but it depends on the methods provided by the JsonHelper class for handling JSON operations.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_jsonObject
- **Intent:** The add_jsonObject method in the JsonObject_Test class adds a JSON object to the test data and ensures that it is correctly serialized and compared.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** None

#### add_json_enablesChaining
- **Intent:** The add_json_enablesChaining function in the JsonObject_Test class is designed to enable chaining when adding JSON data to an object. This enhancement improves readability and maintainability of code that manipulates JSON objects, allowing developers to chain method calls for better code structure and organization.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, add
- **Variables:** None

#### add_json_failsWithNull
- **Intent:** The add_json_failsWithNull method in the JsonObject_Test class is designed to verify that calling the add method with a null key or value fails, indicating that it does not accept null values as parameters.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** **equals Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** get, add, remove, merge
- **Variables:** None

#### add_json_nestedArray
- **Intent:** The add_json_nestedArray method in the JsonObject_Test class is responsible for adding a nested JSON array to an object and performing assertions on the resulting JSON string. It calls other methods such as add and assertEquals, which are used for adding key-value pairs and verifying the equality of JSON strings, respectively.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** innerArray

#### add_json_nestedArray_modifiedAfterAdd
- **Intent:** The add_json_nestedArray_modifiedAfterAdd function in the JsonObject_Test class takes a nested array as input and modifies it by adding an additional element to one of its sub-arrays. It returns nothing, calls several helper functions including add, assertEquals, and toString, and uses several variables such as innerArray. The file size of this function is large, and the code style is poorly documented, which makes it difficult for other developers to understand its functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** innerArray

#### add_json_nestedObject
- **Intent:** The add_json_nestedObject function in the JsonObject_Test class takes a JSON object and adds another nested object as one of its properties. The function is designed to be used as an entry point, meaning it's the first step in handling JSON data within this test suite.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** innerObject

#### add_json_nestedObject_modifiedAfterAdd
- **Intent:** The add_json_nestedObject_modifiedAfterAdd method in the JsonObject_Test class takes a nested JSON object as input and modifies it. It then uses the assertEquals method to verify that the modified JSON object matches the expected output. The method is primarily used for testing purposes, ensuring that the JSON data structure is correctly managed and updated throughout the system.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, toString
- **Variables:** innerObject

#### set_int
- **Intent:** The set_int method in the JsonObject_Test class is responsible for setting an integer value to a JSON object. It takes two parameters: the key of the JSON object and the integer value to be set. The method does not return any value, instead it modifies the JSON object directly. The method calls other helper methods such as set, assertEquals, and toString to ensure that the JSON object is correctly updated before returning from the method.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_int_enablesChaining
- **Intent:** The set_int_enablesChaining function in the JsonObject_Test class takes no arguments and sets an internal flag for enabling chaining operations on JSON objects, which is a common practice in programming to simplify method calls.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, set
- **Variables:** None

#### set_long
- **Intent:** The set_long function in the JsonObject_Test class sets a long integer value to a JSON object.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_long_enablesChaining
- **Intent:** The set_long_enablesChaining function in the JsonObject_Test class sets a long setting and enables chaining operations within the object.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, set
- **Variables:** None

#### set_float
- **Intent:** The set_float function sets a floating-point number in the JsonObject_Test class. It takes no arguments and returns void. The function calls other methods such as set, assertEquals, and toString.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_float_enablesChaining
- **Intent:** The set_float_enablesChaining method in the JsonObject_Test class changes the state of a float value by setting whether chaining is enabled or disabled. It returns void and uses assertions to ensure that the method behaves correctly with various inputs. The code style is poorly documented, making it difficult for other developers to understand how the method operates.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, set
- **Variables:** None

#### set_double
- **Intent:** The set_double function in the JsonObject_Test class is used to update a double value stored in an object with a specified key. It takes the key and the new double value as arguments and modifies the associated double in the JSON object. The function does not return any value, but it calls other functions such as set, assertEquals, and toString to ensure the changes are made correctly and to verify the state of the object.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_double_enablesChaining
- **Intent:** The set_double_enablesChaining method in the JsonObject_Test class sets whether to enable chaining operations for double values, returning void. It calls other methods like assertSame and set, but lacks proper documentation. The file size is large and its code style is poorly-documented, making it challenging to understand the functionality without additional context.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, set
- **Variables:** None

#### set_boolean
- **Intent:** The set_boolean method in the JsonObject_Test class is used to set a boolean value in the JSON object.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_boolean_enablesChaining
- **Intent:** The set_boolean_enablesChaining method in the JsonObject_Test class is used to enable or disable chaining for JSON objects. It returns void, meaning it does not return any value. This method calls assertSame to ensure that an object is set to a specific value before proceeding with further operations related to JSON manipulation, and it also calls set to actually set the boolean value for chaining purposes. The method size is large, which suggests it may contain complex logic or be responsible for managing multiple settings simultaneously. The code style is poorly-documented, indicating that the method could benefit from more comments or documentation to clarify its purpose and functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, set
- **Variables:** None

#### set_string
- **Intent:** The set_string method sets a string value in an object test.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_string_enablesChaining
- **Intent:** set_string_enablesChaining is a method in the JsonObject_Test class that sets a string property called "enableChaining" and uses it to perform an assertion. The method takes no parameters and returns void. It calls other methods such as assertSame to check if the property's value meets certain criteria, and then calls set to set the property on a JSON object being tested.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, set
- **Variables:** None

#### set_jsonNull
- **Intent:** The setJsonNull method in the JsonObject_Test class sets a specific key-value pair in the JSON object to null, effectively clearing or resetting that value without removing the entire object. It uses the set and assertEquals methods from the JsonTestUtils class, which are essential for verifying the correctness of data manipulation within JSON objects during testing.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_jsonArray
- **Intent:** The set_jsonArray method in the JsonObject_Test class sets a JSON array to an object.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_jsonObject
- **Intent:** The set_jsonObject method in the JsonObject_Test class is used to set the JSON object that will be tested. It returns void and calls other methods such as set, assertEquals, and toString. The file size of this code is large, indicating it may contain many lines of code and complex logic. The coding style is poorly documented, which makes it difficult for other developers to understand how the method works or why certain decisions were made.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_json_enablesChaining
- **Intent:** The set_json_enablesChaining method in the JsonObject_Test class is designed to enable chaining functionality for JSON objects.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, set
- **Variables:** None

#### set_addsElementIfMissing
- **Intent:** The set_addsElementIfMissing function in the JsonObject_Test class sets an element in a JSON object if it does not already exist. It takes a key-value pair as input and adds the key-value pair to the JSON object if the key is not already present. The function uses methods like set, assertEquals, and toString to interact with the JSON object and verify its contents.
- **Parameters:** None
- **Returns:** void
- **Calls:** set, assertEquals, toString
- **Variables:** None

#### set_modifiesElementIfExisting
- **Intent:** The set_modifiesElementIfExisting function in the JsonObject_Test class modifies an element if it already exists in the JSON object. It calls the add, set, and assertEquals methods to perform these operations and returns void without any value. The file size is large, indicating a high complexity, and the code style is poorly-documented, suggesting that there are missing comments or explanations for certain parts of the function.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, set, assertEquals, toString
- **Variables:** None

#### set_modifiesLastElementIfMultipleExisting
- **Intent:** The set_modifiesLastElementIfMultipleExisting function in the JsonObject_Test class modifies the last element of a JSON object if multiple elements are present.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, set, assertEquals, toString
- **Variables:** None

#### remove_failsWithNullName
- **Intent:** The remove_failsWithNullName function in the JsonObject_Test class is designed to test that an exception is thrown when attempting to remove a key from a JSON object with a null name. The function utilizes the assertException method, which checks for an assertion error during the execution of the code within it, indicating that the scenario where trying to remove a key with a null name results in an exception is being correctly handled by the remove_failsWithNullName method.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** **equals Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** get, add, remove, merge
- **Variables:** None

#### remove_removesMatchingMember
- **Intent:** The remove_removesMatchingMember function in the JsonObject_Test class is designed to remove a matching member from a JSON object and then verify that the removal was successful by calling the add, remove, assertEquals, and toString methods. This function is crucial for ensuring that the JSON objects in the tests are free of unwanted elements, which can lead to incorrect results if not handled properly.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, toString
- **Variables:** None

#### remove_removesOnlyMatchingMember
- **Intent:** The remove_removesOnlyMatchingMember function in the JsonObject_Test class is responsible for removing a specific member from the JSON object while ensuring that only the matching member is removed, not all members that match the specified key. This method uses the add and remove functions to manage the removal process and includes assertions to check if the correct member was removed.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, toString
- **Variables:** None

#### remove_removesOnlyLastMatchingMember
- **Intent:** The remove_removesOnlyLastMatchingMember function in the JsonObject_Test class removes the last matching member from a JSON object.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, toString
- **Variables:** None

#### remove_removesOnlyLastMatchingMember_afterRemove
- **Intent:** The remove_removesOnlyLastMatchingMember_afterRemove function in the JsonObject_Test class is designed to test that when a member with a specified key is removed from a JSON object, the last matching member is indeed removed without affecting other members. This functionality is crucial for maintaining the integrity and consistency of the JSON object during operations such as updates or manipulations.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, toString
- **Variables:** None

#### remove_doesNotModifyObjectWithoutMatchingMember
- **Intent:** The remove_doesNotModifyObjectWithoutMatchingMember method in the JsonObject_Test class is designed to ensure that removing a key-value pair from an object does not modify the original object or its internal structure. This function is part of a suite of unit tests, and it checks whether calling remove on a JSON object with a key that does not exist results in no changes being made to the original object.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, toString
- **Variables:** None

#### contains_findsAddedMembers
- **Intent:** The contains_findsAddedMembers method in the JsonObject_Test class is a utility method used to verify that the JSON object contains added members after performing certain operations. It takes no parameters and does not return any value. The method interacts with various methods within the same class, including add, assertTrue, and contains. The code style is considered poorly-documented, which may make it challenging for other developers to understand its functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertTrue, contains
- **Variables:** None

#### contains_doesNotFindAbsentMembers
- **Intent:** The contains_doesNotFindAbsentMembers function in the JsonObject_Test class is designed to verify that a JSON object does not contain any member with the specified name. This test method uses the assertFalse and contains methods from various packages such as org.json, com.fasterxml.jackson.databind, or io.jsonwebtoken. It asserts that when it tries to look up an absent member in a JSON object, both assertFalse and contains return false, confirming that no member with the given name exists within the JSON structure.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, contains
- **Variables:** None

#### contains_doesNotFindDeletedMembers
- **Intent:** The contains_doesNotFindDeletedMembers function in the JsonObject_Test class is designed to verify that a given JSON object does not contain any deleted members after certain operations such as adding and removing. It ensures that only active or valid members are considered when checking the presence of keys in the JSON structure.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertFalse, contains
- **Variables:** None

#### merge_failsWithNull
- **Intent:** The merge_failsWithNull method tests that attempting to merge a null value into a JSON object fails with the appropriate exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** **equals Method**.
- **Parameters:** None
- **Returns:** void
- **Calls:** get, add, remove, merge
- **Variables:** None

#### merge_appendsMembers
- **Intent:** The merge_appendsMembers function in the JsonObject_Test class merges two JSON objects and appends the result to a list if it exists. It is a part of the testing framework designed for unit testing JSON handling methods.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, merge, object, assertEquals
- **Variables:** None

#### merge_replacesMembers
- **Intent:** The merge_replacesMembers function in the JsonObject_Test class replaces the contents of one JSON object with another. It calls several other methods such as add, merge, and object. The code is large but poorly documented, making it difficult to understand its purpose and functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, merge, object, assertEquals
- **Variables:** None

#### write_empty
- **Intent:** The write_empty method in the JsonObject_Test class is used to empty an object by calling the mock, write, inOrder, writeObjectOpen, and verify methods on a writer instance, followed by writeObjectClose and verifyNoMoreInteractions.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, write, inOrder, writeObjectOpen, verify, writeObjectClose
- **Variables:** writer, inOrder

#### write_withSingleValue
- **Intent:** The write_withSingleValue function in the JsonObject_Test class is used to write a single value to a JSON object.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, add, write, inOrder, writeObjectOpen, verify, writeMemberName, writeMemberSeparator, writeNumber, writeObjectClose
- **Variables:** writer, inOrder

#### write_withMultipleValues
- **Intent:** The write_withMultipleValues function is a part of the JsonObject_Test class and does not return any value. It calls several methods such as mock, add, write, inOrder, writeObjectOpen, verify, writeMemberName, writeMemberSeparator, writeNumber, writeObjectSeparator, writeString, writeLiteral, and writeObjectClose to manipulate and verify the content of a JSON object.
- **Parameters:** None
- **Returns:** void
- **Calls:** mock, add, write, inOrder, writeObjectOpen, verify, writeMemberName, writeMemberSeparator, writeNumber, writeObjectSeparator, writeString, writeLiteral, writeObjectClose
- **Variables:** writer, inOrder

#### isObject
- **Intent:** The isObject method in the JsonObject_Test class tests whether a given object is an instance of the Jsonb.Value class. It leverages recursive calls to confirm the type and structure of the provided object, making use of predefined assertions to validate the correctness of the result.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isObject
- **Variables:** None

#### asObject
- **Intent:** The asObject method in the JsonObject_Test class is designed to convert a JSON object into an instance of another class. It is part of a test suite for handling JSON data in Java, and it takes no parameters. The return type is void, meaning it does not produce any output. The method calls assertSame to verify that the conversion was successful and also calls asObject recursively to ensure all nested objects are properly handled.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, asObject
- **Variables:** None

#### equals_trueForSameInstance
- **Intent:** The equals_trueForSameInstance function in the JsonObject_Test class compares an object with itself using the assertEquals method from JUnit. It is part of a test suite designed to verify the behavior of the JsonParser class, specifically its equals method which should return true when comparing a JSON object instance with itself.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals
- **Variables:** None

#### equals_trueForEqualObjects
- **Intent:** The equals_trueForEqualObjects function in the JsonObject_Test class checks if two JSON objects are equal when compared using the equals method. It asserts that the equality check returns true for two identical objects, demonstrating proper testing of the equals method in this context.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals, object
- **Variables:** None

#### equals_falseForDifferentObjects
- **Intent:** The equals_falseForDifferentObjects function in the JsonObject_Test class checks if the JsonObject objects are equal when they are not identical. It asserts that the two JSON objects are not considered equivalent based on their content or structure, demonstrating a misunderstanding of how to properly compare JSON structures for equality.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals, object
- **Variables:** None

#### equals_falseForNull
- **Intent:** The equals_falseForNull function in the JsonObject_Test class checks that the equals method returns false for a null object when comparing it to another JSON object. This is done by using the assertFalse and assertEquals methods from Java's Assert class, respectively. The function is part of a test suite designed to verify the functionality of the JsonObject class in handling null values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** None

#### equals_falseForSubclass
- **Intent:** The equals_falseForSubclass method in the JsonObject_Test class is designed to test the equality behavior of JSON objects. It calls the assertFalse method to verify that two JSON objects are not equal when compared using the equals method, even if they have different types or values. This method is a crucial part of testing JSON processing libraries and ensures accurate data validation in applications using JSON.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** jsonObject

#### hashCode_equalsForEqualObjects
- **Intent:** The hashCode_equalsForEqualObjects method in the JsonObject_Test class is designed to verify that two JsonObject instances are equal based on their hash codes. It calls the assertTrue function to ensure that if two JsonObject instances are equal, their hash codes should also be equal. This method is crucial for maintaining the integrity of the equals contract and ensuring that objects can be properly compared with each other in data structures or collections.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, hashCode, object
- **Variables:** None

#### hashCode_differsForDifferentObjects
- **Intent:** The hashCode_differsForDifferentObjects method in the JsonObject_Test class takes two JsonObject objects as input and asserts that their hash codes are different.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, hashCode, object
- **Variables:** None

#### indexOf_returnsNoIndexIfEmpty
- **Intent:** The indexOf_returnsNoIndexIfEmpty method is a part of the JsonObject_Test class in Java. It takes an integer parameter and returns an integer value. This method tests whether the input index is less than zero, indicating that the provided JSON object does not contain the specified key at the given position.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, indexOf
- **Variables:** None

#### indexOf_returnsIndexOfMember
- **Intent:** The indexOf_returnsIndexOfMember method in the JsonObject_Test class adds an element to a JSON object and asserts that the index of the added member is consistent with its order. The code is quite large, suggesting it might be part of a larger system for testing JSON data manipulation or serialization.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, indexOf
- **Variables:** None

#### indexOf_returnsIndexOfLastMember
- **Intent:** The indexOf_returnsIndexOfLastMember function in the JsonObject_Test class returns the index of the last member of a JSON object. It accomplishes this by calling the add, assertEquals, and indexOf methods on a test object. The add method adds elements to the test object, the assertEquals method checks for equality between expected and actual outputs, and the indexOf method locates the last occurrence of a specific value in the JSON object.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, indexOf
- **Variables:** None

#### indexOf_returnsIndexOfLastMember_afterRemove
- **Intent:** The indexOf_returnsIndexOfLastMember_afterRemove function in the JsonObject_Test class takes a JsonObject as input and removes a specified member from the object. It then checks if the removed member's index is equal to its last known index, which indicates that the member was removed successfully. The function performs this operation by calling several other methods within the same class, including add, remove, assertEquals, and indexOf.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, indexOf
- **Variables:** None

#### indexOf_returnsUpdatedIndexAfterRemove
- **Intent:** indexOf_returnsUpdatedIndexAfterRemove is a method in the JsonObject_Test class that takes no parameters and does not return any value. It calls other methods like add, remove, assertEquals, and indexOf. The file size is large, and the code style is poorly-documented.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, indexOf
- **Variables:** None

#### indexOf_returnsIndexOfLastMember_forBigObject
- **Intent:** The 'indexOf_returnsIndexOfLastMember_forBigObject' function in the JsonObject_Test class takes a JsonObject object as input and returns its last member index using the indexOf method. It iterates through theJsonObject to find the last member, which is then compared with the expected value. The function handles large objects efficiently by avoiding unnecessary comparisons.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, indexOf
- **Variables:** i

#### hashIndexTable_copyConstructor
- **Intent:** The hashIndexTable_copyConstructor method in the JsonObject_Test class is responsible for creating a deep copy of an existing JsonObject instance and performing some assertions to verify that the copied object contains the same values as the original. It also utilizes methods such as add, assertEquals, and get from the JsonObject class to ensure that the copied object is correctly populated with data.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, get
- **Variables:** original, copy

#### hashIndexTable_add
- **Intent:** The hashIndexTable_add function is a part of the JsonObject_Test class in Java. It accepts an integer parameter and returns void. The function uses the add method to add the integer to a data structure called indexTable. It also calls assertEquals and get methods to validate the addition process.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, get
- **Variables:** indexTable

#### hashIndexTable_add_overwritesPreviousValue
- **Intent:** The hashIndexTable_add_overwritesPreviousValue function in the JsonObject_Test class takes an integer indexTable, where each element can hold a string value. It also takes a string key and a string value. The function adds a new key-value pair to the indexTable if no previous entry exists for the key, or it overwrites the existing value for the key with the new value provided.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, get
- **Variables:** indexTable

#### hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff
- **Intent:** The method hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff in the JsonObject_Test class is designed to handle an index addition operation. If the specified index exceeds the limit of 255 (0xff), it will clear the existing value at that index and add a new entry, ensuring the table's integrity even with large indices.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, get
- **Variables:** indexTable

#### hashIndexTable_remove_deletesMapping
- **Intent:** hashIndexTable_remove_deletesMapping is a method in the JsonObject_Test class that performs operations on an index table called indexTable. The method removes items from the index table and deletes any associated mappings. It does this by iterating over the items in the index table, removing those that match certain criteria, and then calling other methods to update the state of the index table accordingly. This method is crucial for managing and maintaining the data structures used by the application.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, get
- **Variables:** indexTable

#### hashIndexTable_remove_deletesMapping_withIndexAbove127
- **Intent:** hashIndexTable_remove_deletesMapping_withIndexAbove127 is a method in the JsonObject_Test class that removes mappings from an index table where the key is greater than 127, sets the index to null after removal, and asserts that the expected mapping count remains unchanged.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, get
- **Variables:** indexTable

#### hashIndexTable_remove_updatesSubsequentElements
- **Intent:** The method hashIndexTable_remove_updatesSubsequentElements in the JsonObject_Test class is designed to remove elements from an index table and then update the subsequent elements to maintain a consistent structure. It interacts with other methods like add, remove, assertEquals, and get to manipulate the data, ensuring that the test's expectations are met after modifications.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, get
- **Variables:** indexTable

#### hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127
- **Intent:** The hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 method in the JsonObject_Test class is designed to remove elements from an index table, specifically those that have indices greater than 127. This method modifies the indexTable, making sure that only indices within a certain range are retained. It does this by iterating through the indexTable, removing entries where the index exceeds 127, and then updating subsequent entries accordingly. The method ensures that the code is well-documented but also poorly-styled with large file sizes.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, get
- **Variables:** indexTable

#### hashIndexTable_remove_doesNotChangePrecedingElements
- **Intent:** The method hashIndexTable_remove_doesNotChangePrecedingElements does not alter the existing elements in the indexTable. It focuses on removing a specific element without disrupting any preceding ones.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, remove, assertEquals, get
- **Variables:** indexTable

#### canBeSerializedAndDeserialized
- **Intent:** The canBeSerializedAndDeserialized method in the JsonObject_Test class is designed to test whether a JSON object can be serialized and deserialized correctly. It utilizes various methods within this class, including add, assertEquals, and serializeAndDeserialize, to ensure that the JSON object remains intact after serialization and subsequent restoration.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, assertEquals, serializeAndDeserialize
- **Variables:** None

#### deserializedObjectCanBeAccessed
- **Intent:** The 'deserializedObjectCanBeAccessed' function in the JsonObject_Test class is designed to test whether a deserialized object can be accessed and used within the context of the tests, especially when dealing with large files and poor code quality. This method ensures that the object can be properly deserialized from a serialized format and then accessed for further processing or assertions, thus validating its integrity during the testing phase.
- **Parameters:** None
- **Returns:** void
- **Calls:** add, serializeAndDeserialize, assertEquals, asInt, get
- **Variables:** deserializedObject

#### member_returnsNameAndValue
- **Intent:** The member_returnsNameAndValue function in the JsonObject_Test class is designed to test the functionality of retrieving and verifying the name and value of a specific object within a JSON data structure. It calls other methods such as assertEquals to ensure the retrieved values match expected results, and it utilizes the getName and getValue methods provided by the JSON object to perform these checks.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, getName, getValue
- **Variables:** member

#### member_equals_trueForSameInstance
- **Intent:** The member_equals_trueForSameInstance method in the JsonObject_Test class checks if an object's member equals itself. It uses assertTrue to verify this condition and compares the object with its own value using equals. The method is marked as large, poorly-documented, and serves as the entry point for testing the member comparison functionality.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals
- **Variables:** member

#### member_equals_trueForEqualObjects
- **Intent:** The member_equals_trueForEqualObjects method in the JsonObject_Test class is used to verify that an instance of JsonObject has a proper equals implementation. This ensures that when two JsonObject instances are compared, they are considered equal if and only if their content matches exactly.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, equals
- **Variables:** member

#### member_equals_falseForDifferingObjects
- **Intent:** The method member_equals_falseForDifferingObjects in the JsonObject_Test class is designed to verify that comparing a JsonObject with another object of different types results in false. It tests various configurations including null and different types of objects to ensure the functionality of equals methods for JsonObject instances.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** member

#### member_equals_falseForNull
- **Intent:** The member_equals_falseForNull function in the JsonObject_Test class checks that the equals method returns false when comparing a JSON object with a null value for its member field, according to its code style guidelines and file size. This is an important test case to ensure the proper behavior of the equality logic in the JsonObject class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** member

#### member_equals_falseForSubclass
- **Intent:** The 'member_equals_falseForSubclass' function within the JsonObject_Test class is designed to test that when comparing two JSON objects of the same type (JsonObject), if a specific member named member is not present in one of the objects, it returns false even though both objects are instances of the same class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, equals
- **Variables:** member

#### member_hashCode_equalsForEqualObjects
- **Intent:** The member_hashCode_equalsForEqualObjects method is a test case within the JsonObject_Test class that verifies that the hashCode method returns the same value for objects created with the same values for member attributes, demonstrating equality between instances of the class. This is crucial for the object's proper functioning in hash-based collections and other data structures.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, hashCode
- **Variables:** member

#### member_hashCode_differsForDifferingobjects
- **Intent:** The member_hashCode_differsForDifferingObjects function in the JsonObject_Test class is responsible for testing that the hashCode() method returns a different value for different JsonObject objects, demonstrating that each object has its own unique hash code. This ensures that when comparing JsonObject instances using equals(), they are considered unequal despite having identical content.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertFalse, hashCode
- **Variables:** member

#### object
- **Intent:** The object function in the JsonObject_Test class takes a variable number of string arguments representing key-value pairs and returns a JSON object. It uses an integer variable named i to iterate over these arguments, calling the add method to populate the JSON object with the provided key-value pairs. The file size of this code is large, and the code style is poorly-documented, making it difficult for others to understand its purpose and functionality.
- **Parameters:** String... namesAndValues
- **Returns:** JsonObject
- **Calls:** add
- **Variables:** i

## Internal Call Relationships
- `copyConstructor_failsWithNull -> assertException`
- `run -> get`
- `run -> add`
- `run -> remove`
- `run -> merge`
- `copyConstructor_hasSameValues -> add`
- `copyConstructor_hasSameValues -> assertEquals`
- `copyConstructor_hasSameValues -> names`
- `copyConstructor_hasSameValues -> assertSame`
- `copyConstructor_hasSameValues -> get`
- `copyConstructor_worksOnSafeCopy -> add`
- `copyConstructor_worksOnSafeCopy -> assertTrue`
- `copyConstructor_worksOnSafeCopy -> isEmpty`
- `unmodifiableObject_hasSameValues -> add`
- `unmodifiableObject_hasSameValues -> unmodifiableObject`
- `unmodifiableObject_hasSameValues -> assertEquals`
- `unmodifiableObject_hasSameValues -> names`
- `unmodifiableObject_hasSameValues -> assertSame`
- `unmodifiableObject_hasSameValues -> get`
- `unmodifiableObject_reflectsChanges -> unmodifiableObject`
- `unmodifiableObject_reflectsChanges -> add`
- `unmodifiableObject_reflectsChanges -> assertEquals`
- `unmodifiableObject_reflectsChanges -> names`
- `unmodifiableObject_reflectsChanges -> assertSame`
- `unmodifiableObject_reflectsChanges -> get`
- `unmodifiableObject_preventsModification -> unmodifiableObject`
- `unmodifiableObject_preventsModification -> add`
- `readFrom_reader -> assertEquals`
- `readFrom_reader -> readFrom`
- `readFrom_reader -> add`
- `readFrom_string -> assertEquals`
- `readFrom_string -> readFrom`
- `readFrom_string -> add`
- `readFrom_illegalJson -> readFrom`
- `readFrom_wrongJsonType -> readFrom`
- `isEmpty_trueAfterCreation -> assertTrue`
- `isEmpty_trueAfterCreation -> isEmpty`
- `isEmpty_falseAfterAdd -> add`
- `isEmpty_falseAfterAdd -> assertFalse`
- `isEmpty_falseAfterAdd -> isEmpty`
- `size_zeroAfterCreation -> assertEquals`
- `size_zeroAfterCreation -> size`
- `size_oneAfterAdd -> add`
- `size_oneAfterAdd -> assertEquals`
- `size_oneAfterAdd -> size`
- `keyRepetition_allowsMultipleEntries -> add`
- `keyRepetition_allowsMultipleEntries -> assertEquals`
- `keyRepetition_allowsMultipleEntries -> size`
- `keyRepetition_getsLastEntry -> add`
- `keyRepetition_getsLastEntry -> assertEquals`
- `keyRepetition_getsLastEntry -> getString`
- `keyRepetition_equalityConsidersRepetitions -> add`
- `keyRepetition_equalityConsidersRepetitions -> assertNotEquals`
- `keyRepetition_equalityConsidersRepetitions -> assertEquals`
- `names_emptyAfterCreation -> assertTrue`
- `names_emptyAfterCreation -> isEmpty`
- `names_emptyAfterCreation -> names`
- `names_containsNameAfterAdd -> add`
- `names_containsNameAfterAdd -> names`
- `names_containsNameAfterAdd -> assertEquals`
- `names_containsNameAfterAdd -> size`
- `names_containsNameAfterAdd -> get`
- `names_reflectsChanges -> names`
- `names_reflectsChanges -> add`
- `names_reflectsChanges -> assertEquals`
- `names_reflectsChanges -> size`
- `names_reflectsChanges -> get`
- `names_preventsModification -> names`
- `names_preventsModification -> add`
- `iterator_isEmptyAfterCreation -> assertFalse`
- `iterator_isEmptyAfterCreation -> hasNext`
- `iterator_isEmptyAfterCreation -> iterator`
- `iterator_hasNextAfterAdd -> add`
- `iterator_hasNextAfterAdd -> iterator`
- `iterator_hasNextAfterAdd -> assertTrue`
- `iterator_hasNextAfterAdd -> hasNext`
- `iterator_nextReturnsActualValue -> add`
- `iterator_nextReturnsActualValue -> iterator`
- `iterator_nextReturnsActualValue -> assertEquals`
- `iterator_nextReturnsActualValue -> next`
- `iterator_nextProgressesToNextValue -> add`
- `iterator_nextProgressesToNextValue -> iterator`
- `iterator_nextProgressesToNextValue -> next`
- `iterator_nextProgressesToNextValue -> assertTrue`
- `iterator_nextProgressesToNextValue -> hasNext`
- `iterator_nextProgressesToNextValue -> assertEquals`
- `iterator_nextFailsAtEnd -> iterator`
- `iterator_nextFailsAtEnd -> next`
- `iterator_doesNotAllowModification -> add`
- `iterator_doesNotAllowModification -> iterator`
- `iterator_doesNotAllowModification -> next`
- `iterator_doesNotAllowModification -> remove`
- `iterator_detectsConcurrentModification -> iterator`
- `iterator_detectsConcurrentModification -> add`
- `iterator_detectsConcurrentModification -> next`
- `get_failsWithNullName -> assertException`
- `get_returnsNullForNonExistingMember -> assertNull`
- `get_returnsNullForNonExistingMember -> get`
- `get_returnsValueForName -> add`
- `get_returnsValueForName -> assertEquals`
- `get_returnsValueForName -> get`
- `get_returnsLastValueForName -> add`
- `get_returnsLastValueForName -> assertEquals`
- `get_returnsLastValueForName -> get`
- `get_int_returnsValueFromMember -> add`
- `get_int_returnsValueFromMember -> assertEquals`
- `get_int_returnsValueFromMember -> getInt`
- `get_int_returnsDefaultForMissingMember -> assertEquals`
- `get_int_returnsDefaultForMissingMember -> getInt`
- `get_long_returnsValueFromMember -> add`
- `get_long_returnsValueFromMember -> assertEquals`
- `get_long_returnsValueFromMember -> getLong`
- `get_long_returnsDefaultForMissingMember -> assertEquals`
- `get_long_returnsDefaultForMissingMember -> getLong`
- `get_float_returnsValueFromMember -> add`
- `get_float_returnsValueFromMember -> assertEquals`
- `get_float_returnsValueFromMember -> getFloat`
- `get_float_returnsDefaultForMissingMember -> assertEquals`
- `get_float_returnsDefaultForMissingMember -> getFloat`
- `get_double_returnsValueFromMember -> add`
- `get_double_returnsValueFromMember -> assertEquals`
- `get_double_returnsValueFromMember -> getDouble`
- `get_double_returnsDefaultForMissingMember -> assertEquals`
- `get_double_returnsDefaultForMissingMember -> getDouble`
- `get_boolean_returnsValueFromMember -> add`
- `get_boolean_returnsValueFromMember -> assertTrue`
- `get_boolean_returnsValueFromMember -> getBoolean`
- `get_boolean_returnsDefaultForMissingMember -> assertFalse`
- `get_boolean_returnsDefaultForMissingMember -> getBoolean`
- `get_string_returnsValueFromMember -> add`
- `get_string_returnsValueFromMember -> assertEquals`
- `get_string_returnsValueFromMember -> getString`
- `get_string_returnsDefaultForMissingMember -> assertEquals`
- `get_string_returnsDefaultForMissingMember -> getString`
- `add_failsWithNullName -> assertException`
- `add_int -> add`
- `add_int -> assertEquals`
- `add_int -> toString`
- `add_int_enablesChaining -> assertSame`
- `add_int_enablesChaining -> add`
- `add_long -> add`
- `add_long -> assertEquals`
- `add_long -> toString`
- `add_long_enablesChaining -> assertSame`
- `add_long_enablesChaining -> add`
- `add_float -> add`
- `add_float -> assertEquals`
- `add_float -> toString`
- `add_float_enablesChaining -> assertSame`
- `add_float_enablesChaining -> add`
- `add_double -> add`
- `add_double -> assertEquals`
- `add_double -> toString`
- `add_double_enablesChaining -> assertSame`
- `add_double_enablesChaining -> add`
- `add_boolean -> add`
- `add_boolean -> assertEquals`
- `add_boolean -> toString`
- `add_boolean_enablesChaining -> assertSame`
- `add_boolean_enablesChaining -> add`
- `add_string -> add`
- `add_string -> assertEquals`
- `add_string -> toString`
- `add_string_toleratesNull -> add`
- `add_string_toleratesNull -> assertEquals`
- `add_string_toleratesNull -> toString`
- `add_string_enablesChaining -> assertSame`
- `add_string_enablesChaining -> add`
- `add_jsonNull -> add`
- `add_jsonNull -> assertEquals`
- `add_jsonNull -> toString`
- `add_jsonArray -> add`
- `add_jsonArray -> assertEquals`
- `add_jsonArray -> toString`
- `add_jsonObject -> add`
- `add_jsonObject -> assertEquals`
- `add_jsonObject -> toString`
- `add_json_enablesChaining -> assertSame`
- `add_json_enablesChaining -> add`
- `add_json_failsWithNull -> assertException`
- `add_json_nestedArray -> add`
- `add_json_nestedArray -> assertEquals`
- `add_json_nestedArray -> toString`
- `add_json_nestedArray_modifiedAfterAdd -> add`
- `add_json_nestedArray_modifiedAfterAdd -> assertEquals`
- `add_json_nestedArray_modifiedAfterAdd -> toString`
- `add_json_nestedObject -> add`
- `add_json_nestedObject -> assertEquals`
- `add_json_nestedObject -> toString`
- `add_json_nestedObject_modifiedAfterAdd -> add`
- `add_json_nestedObject_modifiedAfterAdd -> assertEquals`
- `add_json_nestedObject_modifiedAfterAdd -> toString`
- `set_int -> set`
- `set_int -> assertEquals`
- `set_int -> toString`
- `set_int_enablesChaining -> assertSame`
- `set_int_enablesChaining -> set`
- `set_long -> set`
- `set_long -> assertEquals`
- `set_long -> toString`
- `set_long_enablesChaining -> assertSame`
- `set_long_enablesChaining -> set`
- `set_float -> set`
- `set_float -> assertEquals`
- `set_float -> toString`
- `set_float_enablesChaining -> assertSame`
- `set_float_enablesChaining -> set`
- `set_double -> set`
- `set_double -> assertEquals`
- `set_double -> toString`
- `set_double_enablesChaining -> assertSame`
- `set_double_enablesChaining -> set`
- `set_boolean -> set`
- `set_boolean -> assertEquals`
- `set_boolean -> toString`
- `set_boolean_enablesChaining -> assertSame`
- `set_boolean_enablesChaining -> set`
- `set_string -> set`
- `set_string -> assertEquals`
- `set_string -> toString`
- `set_string_enablesChaining -> assertSame`
- `set_string_enablesChaining -> set`
- `set_jsonNull -> set`
- `set_jsonNull -> assertEquals`
- `set_jsonNull -> toString`
- `set_jsonArray -> set`
- `set_jsonArray -> assertEquals`
- `set_jsonArray -> toString`
- `set_jsonObject -> set`
- `set_jsonObject -> assertEquals`
- `set_jsonObject -> toString`
- `set_json_enablesChaining -> assertSame`
- `set_json_enablesChaining -> set`
- `set_addsElementIfMissing -> set`
- `set_addsElementIfMissing -> assertEquals`
- `set_addsElementIfMissing -> toString`
- `set_modifiesElementIfExisting -> add`
- `set_modifiesElementIfExisting -> set`
- `set_modifiesElementIfExisting -> assertEquals`
- `set_modifiesElementIfExisting -> toString`
- `set_modifiesLastElementIfMultipleExisting -> add`
- `set_modifiesLastElementIfMultipleExisting -> set`
- `set_modifiesLastElementIfMultipleExisting -> assertEquals`
- `set_modifiesLastElementIfMultipleExisting -> toString`
- `remove_failsWithNullName -> assertException`
- `remove_removesMatchingMember -> add`
- `remove_removesMatchingMember -> remove`
- `remove_removesMatchingMember -> assertEquals`
- `remove_removesMatchingMember -> toString`
- `remove_removesOnlyMatchingMember -> add`
- `remove_removesOnlyMatchingMember -> remove`
- `remove_removesOnlyMatchingMember -> assertEquals`
- `remove_removesOnlyMatchingMember -> toString`
- `remove_removesOnlyLastMatchingMember -> add`
- `remove_removesOnlyLastMatchingMember -> remove`
- `remove_removesOnlyLastMatchingMember -> assertEquals`
- `remove_removesOnlyLastMatchingMember -> toString`
- `remove_removesOnlyLastMatchingMember_afterRemove -> add`
- `remove_removesOnlyLastMatchingMember_afterRemove -> remove`
- `remove_removesOnlyLastMatchingMember_afterRemove -> assertEquals`
- `remove_removesOnlyLastMatchingMember_afterRemove -> toString`
- `remove_doesNotModifyObjectWithoutMatchingMember -> add`
- `remove_doesNotModifyObjectWithoutMatchingMember -> remove`
- `remove_doesNotModifyObjectWithoutMatchingMember -> assertEquals`
- `remove_doesNotModifyObjectWithoutMatchingMember -> toString`
- `contains_findsAddedMembers -> add`
- `contains_findsAddedMembers -> assertTrue`
- `contains_findsAddedMembers -> contains`
- `contains_doesNotFindAbsentMembers -> assertFalse`
- `contains_doesNotFindAbsentMembers -> contains`
- `contains_doesNotFindDeletedMembers -> add`
- `contains_doesNotFindDeletedMembers -> remove`
- `contains_doesNotFindDeletedMembers -> assertFalse`
- `contains_doesNotFindDeletedMembers -> contains`
- `merge_failsWithNull -> assertException`
- `merge_appendsMembers -> add`
- `merge_appendsMembers -> merge`
- `merge_appendsMembers -> object`
- `merge_appendsMembers -> assertEquals`
- `merge_replacesMembers -> add`
- `merge_replacesMembers -> merge`
- `merge_replacesMembers -> object`
- `merge_replacesMembers -> assertEquals`
- `write_empty -> mock`
- `write_empty -> write`
- `write_empty -> inOrder`
- `write_empty -> writeObjectOpen`
- `write_empty -> verify`
- `write_empty -> writeObjectClose`
- `write_withSingleValue -> mock`
- `write_withSingleValue -> add`
- `write_withSingleValue -> write`
- `write_withSingleValue -> inOrder`
- `write_withSingleValue -> writeObjectOpen`
- `write_withSingleValue -> verify`
- `write_withSingleValue -> writeMemberName`
- `write_withSingleValue -> writeMemberSeparator`
- `write_withSingleValue -> writeNumber`
- `write_withSingleValue -> writeObjectClose`
- `write_withMultipleValues -> mock`
- `write_withMultipleValues -> add`
- `write_withMultipleValues -> write`
- `write_withMultipleValues -> inOrder`
- `write_withMultipleValues -> writeObjectOpen`
- `write_withMultipleValues -> verify`
- `write_withMultipleValues -> writeMemberName`
- `write_withMultipleValues -> writeMemberSeparator`
- `write_withMultipleValues -> writeNumber`
- `write_withMultipleValues -> writeObjectSeparator`
- `write_withMultipleValues -> writeString`
- `write_withMultipleValues -> writeLiteral`
- `write_withMultipleValues -> writeObjectClose`
- `isObject -> assertTrue`
- `isObject -> isObject`
- `asObject -> assertSame`
- `asObject -> asObject`
- `equals_trueForSameInstance -> assertTrue`
- `equals_trueForSameInstance -> equals`
- `equals_trueForEqualObjects -> assertTrue`
- `equals_trueForEqualObjects -> equals`
- `equals_trueForEqualObjects -> object`
- `equals_falseForDifferentObjects -> assertFalse`
- `equals_falseForDifferentObjects -> equals`
- `equals_falseForDifferentObjects -> object`
- `equals_falseForNull -> assertFalse`
- `equals_falseForNull -> equals`
- `equals_falseForSubclass -> assertFalse`
- `equals_falseForSubclass -> equals`
- `hashCode_equalsForEqualObjects -> assertTrue`
- `hashCode_equalsForEqualObjects -> hashCode`
- `hashCode_equalsForEqualObjects -> object`
- `hashCode_differsForDifferentObjects -> assertFalse`
- `hashCode_differsForDifferentObjects -> hashCode`
- `hashCode_differsForDifferentObjects -> object`
- `indexOf_returnsNoIndexIfEmpty -> assertEquals`
- `indexOf_returnsNoIndexIfEmpty -> indexOf`
- `indexOf_returnsIndexOfMember -> add`
- `indexOf_returnsIndexOfMember -> assertEquals`
- `indexOf_returnsIndexOfMember -> indexOf`
- `indexOf_returnsIndexOfLastMember -> add`
- `indexOf_returnsIndexOfLastMember -> assertEquals`
- `indexOf_returnsIndexOfLastMember -> indexOf`
- `indexOf_returnsIndexOfLastMember_afterRemove -> add`
- `indexOf_returnsIndexOfLastMember_afterRemove -> remove`
- `indexOf_returnsIndexOfLastMember_afterRemove -> assertEquals`
- `indexOf_returnsIndexOfLastMember_afterRemove -> indexOf`
- `indexOf_returnsUpdatedIndexAfterRemove -> add`
- `indexOf_returnsUpdatedIndexAfterRemove -> remove`
- `indexOf_returnsUpdatedIndexAfterRemove -> assertEquals`
- `indexOf_returnsUpdatedIndexAfterRemove -> indexOf`
- `indexOf_returnsIndexOfLastMember_forBigObject -> add`
- `indexOf_returnsIndexOfLastMember_forBigObject -> assertEquals`
- `indexOf_returnsIndexOfLastMember_forBigObject -> indexOf`
- `hashIndexTable_copyConstructor -> add`
- `hashIndexTable_copyConstructor -> assertEquals`
- `hashIndexTable_copyConstructor -> get`
- `hashIndexTable_add -> add`
- `hashIndexTable_add -> assertEquals`
- `hashIndexTable_add -> get`
- `hashIndexTable_add_overwritesPreviousValue -> add`
- `hashIndexTable_add_overwritesPreviousValue -> assertEquals`
- `hashIndexTable_add_overwritesPreviousValue -> get`
- `hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff -> add`
- `hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff -> assertEquals`
- `hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff -> get`
- `hashIndexTable_remove_deletesMapping -> add`
- `hashIndexTable_remove_deletesMapping -> remove`
- `hashIndexTable_remove_deletesMapping -> assertEquals`
- `hashIndexTable_remove_deletesMapping -> get`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127 -> add`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127 -> remove`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127 -> assertEquals`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127 -> get`
- `hashIndexTable_remove_updatesSubsequentElements -> add`
- `hashIndexTable_remove_updatesSubsequentElements -> remove`
- `hashIndexTable_remove_updatesSubsequentElements -> assertEquals`
- `hashIndexTable_remove_updatesSubsequentElements -> get`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 -> add`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 -> remove`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 -> assertEquals`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127 -> get`
- `hashIndexTable_remove_doesNotChangePrecedingElements -> add`
- `hashIndexTable_remove_doesNotChangePrecedingElements -> remove`
- `hashIndexTable_remove_doesNotChangePrecedingElements -> assertEquals`
- `hashIndexTable_remove_doesNotChangePrecedingElements -> get`
- `canBeSerializedAndDeserialized -> add`
- `canBeSerializedAndDeserialized -> assertEquals`
- `canBeSerializedAndDeserialized -> serializeAndDeserialize`
- `deserializedObjectCanBeAccessed -> add`
- `deserializedObjectCanBeAccessed -> serializeAndDeserialize`
- `deserializedObjectCanBeAccessed -> assertEquals`
- `deserializedObjectCanBeAccessed -> asInt`
- `deserializedObjectCanBeAccessed -> get`
- `member_returnsNameAndValue -> assertEquals`
- `member_returnsNameAndValue -> getName`
- `member_returnsNameAndValue -> getValue`
- `member_equals_trueForSameInstance -> assertTrue`
- `member_equals_trueForSameInstance -> equals`
- `member_equals_trueForEqualObjects -> assertTrue`
- `member_equals_trueForEqualObjects -> equals`
- `member_equals_falseForDifferingObjects -> assertFalse`
- `member_equals_falseForDifferingObjects -> equals`
- `member_equals_falseForNull -> assertFalse`
- `member_equals_falseForNull -> equals`
- `member_equals_falseForSubclass -> assertFalse`
- `member_equals_falseForSubclass -> equals`
- `member_hashCode_equalsForEqualObjects -> assertTrue`
- `member_hashCode_equalsForEqualObjects -> hashCode`
- `member_hashCode_differsForDifferingobjects -> assertFalse`
- `member_hashCode_differsForDifferingobjects -> hashCode`
- `object -> add`

## Entry Points
> These functions are never called from anywhere in the project.

- `copyConstructor_failsWithNull`
- `copyConstructor_hasSameValues`
- `copyConstructor_worksOnSafeCopy`
- `unmodifiableObject_hasSameValues`
- `unmodifiableObject_reflectsChanges`
- `unmodifiableObject_preventsModification`
- `readFrom_reader`
- `readFrom_string`
- `readFrom_illegalJson`
- `readFrom_wrongJsonType`
- `isEmpty_trueAfterCreation`
- `isEmpty_falseAfterAdd`
- `size_zeroAfterCreation`
- `size_oneAfterAdd`
- `keyRepetition_allowsMultipleEntries`
- `keyRepetition_getsLastEntry`
- `keyRepetition_equalityConsidersRepetitions`
- `names_emptyAfterCreation`
- `names_containsNameAfterAdd`
- `names_reflectsChanges`
- `names_preventsModification`
- `iterator_isEmptyAfterCreation`
- `iterator_hasNextAfterAdd`
- `iterator_nextReturnsActualValue`
- `iterator_nextProgressesToNextValue`
- `iterator_nextFailsAtEnd`
- `iterator_doesNotAllowModification`
- `iterator_detectsConcurrentModification`
- `get_failsWithNullName`
- `get_returnsNullForNonExistingMember`
- `get_returnsValueForName`
- `get_returnsLastValueForName`
- `get_int_returnsValueFromMember`
- `get_int_returnsDefaultForMissingMember`
- `get_long_returnsValueFromMember`
- `get_long_returnsDefaultForMissingMember`
- `get_float_returnsValueFromMember`
- `get_float_returnsDefaultForMissingMember`
- `get_double_returnsValueFromMember`
- `get_double_returnsDefaultForMissingMember`
- `get_boolean_returnsValueFromMember`
- `get_boolean_returnsDefaultForMissingMember`
- `get_string_returnsValueFromMember`
- `get_string_returnsDefaultForMissingMember`
- `add_failsWithNullName`
- `add_int`
- `add_int_enablesChaining`
- `add_long`
- `add_long_enablesChaining`
- `add_float`
- `add_float_enablesChaining`
- `add_double`
- `add_double_enablesChaining`
- `add_boolean`
- `add_boolean_enablesChaining`
- `add_string`
- `add_string_toleratesNull`
- `add_string_enablesChaining`
- `add_jsonNull`
- `add_jsonArray`
- `add_jsonObject`
- `add_json_enablesChaining`
- `add_json_failsWithNull`
- `add_json_nestedArray`
- `add_json_nestedArray_modifiedAfterAdd`
- `add_json_nestedObject`
- `add_json_nestedObject_modifiedAfterAdd`
- `set_int`
- `set_int_enablesChaining`
- `set_long`
- `set_long_enablesChaining`
- `set_float`
- `set_float_enablesChaining`
- `set_double`
- `set_double_enablesChaining`
- `set_boolean`
- `set_boolean_enablesChaining`
- `set_string`
- `set_string_enablesChaining`
- `set_jsonNull`
- `set_jsonArray`
- `set_jsonObject`
- `set_json_enablesChaining`
- `set_addsElementIfMissing`
- `set_modifiesElementIfExisting`
- `set_modifiesLastElementIfMultipleExisting`
- `remove_failsWithNullName`
- `remove_removesMatchingMember`
- `remove_removesOnlyMatchingMember`
- `remove_removesOnlyLastMatchingMember`
- `remove_removesOnlyLastMatchingMember_afterRemove`
- `remove_doesNotModifyObjectWithoutMatchingMember`
- `contains_findsAddedMembers`
- `contains_doesNotFindAbsentMembers`
- `contains_doesNotFindDeletedMembers`
- `merge_failsWithNull`
- `merge_appendsMembers`
- `merge_replacesMembers`
- `write_empty`
- `write_withSingleValue`
- `write_withMultipleValues`
- `equals_trueForSameInstance`
- `equals_trueForEqualObjects`
- `equals_falseForDifferentObjects`
- `equals_falseForNull`
- `equals_falseForSubclass`
- `hashCode_equalsForEqualObjects`
- `hashCode_differsForDifferentObjects`
- `indexOf_returnsNoIndexIfEmpty`
- `indexOf_returnsIndexOfMember`
- `indexOf_returnsIndexOfLastMember`
- `indexOf_returnsIndexOfLastMember_afterRemove`
- `indexOf_returnsUpdatedIndexAfterRemove`
- `indexOf_returnsIndexOfLastMember_forBigObject`
- `hashIndexTable_copyConstructor`
- `hashIndexTable_add`
- `hashIndexTable_add_overwritesPreviousValue`
- `hashIndexTable_add_clearsPreviousValueIfIndexExceeds0xff`
- `hashIndexTable_remove_deletesMapping`
- `hashIndexTable_remove_deletesMapping_withIndexAbove127`
- `hashIndexTable_remove_updatesSubsequentElements`
- `hashIndexTable_remove_updatesSubsequentElements_withIndexAbove127`
- `hashIndexTable_remove_doesNotChangePrecedingElements`
- `canBeSerializedAndDeserialized`
- `deserializedObjectCanBeAccessed`
- `member_returnsNameAndValue`
- `member_equals_trueForSameInstance`
- `member_equals_trueForEqualObjects`
- `member_equals_falseForDifferingObjects`
- `member_equals_falseForNull`
- `member_equals_falseForSubclass`
- `member_hashCode_equalsForEqualObjects`
- `member_hashCode_differsForDifferingobjects`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `setUp` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `run`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `add` — called by 80 function(s)
- `assertEquals` — called by 77 function(s)
- `toString` — called by 31 function(s)
- `get` — called by 19 function(s)
- `set` — called by 19 function(s)

## Recursive Functions
> These functions call themselves directly.

- `isObject` — calls itself directly
- `asObject` — calls itself directly

## Longest Execution Path
- `equals_trueForEqualObjects → object → add`

