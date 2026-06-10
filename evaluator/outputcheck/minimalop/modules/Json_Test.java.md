# Json_Test.java

**Path:** `Json_Test.java`

**Language:** Java

## Imports
- `import static com.eclipsesource.json.TestUtil.assertException;`
- `import static org.junit.Assert.*;`
- `import java.io.IOException;`
- `import java.io.Reader;`
- `import java.io.StringReader;`
- `import org.junit.Test;`
- `import com.eclipsesource.json.TestUtil.RunnableEx;`

## Functions

### Json_Test

#### literalConstants
- **Intent:** literalConstants initializes a new object in the Json_Test class, which includes constants for various types of literals (integers, longs, floats, doubles, booleans, strings).
- **Parameters:** None
- **Returns:** void
- **Calls:** assertTrue, isNull, isTrue, isFalse
- **Variables:** None

#### value_int
- **Intent:** value_int sets an integer value using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, value
- **Variables:** None

#### value_long
- **Intent:** value_long sets a long value using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, value
- **Variables:** None

#### value_float
- **Intent:** value_float sets a float value with one decimal place using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, value
- **Variables:** None

#### value_float_cutsOffPointZero
- **Intent:** value_float_cutsOffPointZero sets a float value without any decimal places using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, value
- **Variables:** None

#### value_float_failsWithInfinity
- **Intent:** value_float_failsWithInfinity sets a float value that fails because it exceeds the maximum finite float value, causing an exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** message

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### value_float_failsWithNaN
- **Intent:** value_float_failsWithNaN sets a float value that fails because it is not a valid finite number, causing an exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** message

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### value_double
- **Intent:** The value_double sets a double value with one decimal place using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, value
- **Variables:** None

#### value_double_cutsOffPointZero
- **Intent:** value_double_cutsOffPointZero sets a double value without any decimal places using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, toString, value
- **Variables:** None

#### value_double_failsWithInfinity
- **Intent:** value_double_failsWithInfinity sets a double value that fails because it exceeds the maximum finite double value, causing an exception.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** message

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### value_double_failsWithNaN
- **Intent:** The value_double_failsWithNaN sets a double value that fails because it is not a valid finite number, causing an exception again.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** message

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### value_boolean
- **Intent:** The value_boolean sets a boolean value using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, value
- **Variables:** None

#### value_string
- **Intent:** value_string sets a string value using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, asString, value
- **Variables:** None

#### value_string_toleratesNull
- **Intent:** value_string_toleratesNull sets a null value to a string field in the Json_Test class, and it ensures that the value is correctly handled even when the field is set to null.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertSame, value
- **Variables:** None

#### array
- **Intent:** The array method adds values to an array using the Json_Test class, ensuring that the values are added correctly.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, array
- **Variables:** None

#### array_int
- **Intent:** The array_int method adds integer values to an integer array using the Json_Test class, and it ensures that the values are added correctly without any nulls.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, add, array
- **Variables:** None

#### array_int_failsWithNull
- **Intent:** The array_int_failsWithNull method attempts to add a null value to an integer array using the Json_Test class, which should fail because arrays do not allow null values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### array_long
- **Intent:** The array_long method adds long values to a long array using the Json_Test class, and it ensures that the values are added correctly without any nulls.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, add, array
- **Variables:** None

#### array_long_failsWithNull
- **Intent:** The array_long_failsWithNull method attempts to add a null value to a long array using the Json_Test class, which should fail because arrays do not allow null values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### array_float
- **Intent:** The array_float method adds float values to a float array using the Json_Test class, and it ensures that the values are added correctly without any nulls.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, add, array
- **Variables:** None

#### array_float_failsWithNull
- **Intent:** The array_float_failsWithNull method attempts to add a null value to a float array using the Json_Test class, which should fail because arrays do not allow null values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### array_double
- **Intent:** The array_double method adds double values to a double array using the Json_Test class, and it ensures that the values are added correctly without any nulls.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, add, array
- **Variables:** None

#### array_double_failsWithNull
- **Intent:** The array_double_failsWithNull method attempts to add a null value to a double array using the Json_Test class, which should fail because arrays do not allow null values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### array_boolean
- **Intent:** The array_boolean method adds boolean values to a boolean array using the Json_Test class, and it ensures that the values are added correctly without any nulls.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, add, array
- **Variables:** None

#### array_boolean_failsWithNull
- **Intent:** The array_boolean_failsWithNull method attempts to add a null value to a boolean array using the Json_Test class, which should fail because arrays do not allow null values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### array_string
- **Intent:** The array_string method adds string values to a string array using the Json_Test class, and it ensures that the values are added correctly without any nulls.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, add, array
- **Variables:** None

#### array_string_failsWithNull
- **Intent:** The array_string_failsWithNull method attempts to add a null value to a string array using the Json_Test class, which should fail because arrays do not allow null values.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### object
- **Intent:** The object method creates an object using the Json_Test class, ensuring that the object is properly constructed.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, object
- **Variables:** None

#### parse_string
- **Intent:** The parse_string method parses a JSON string into a value using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, value, parse
- **Variables:** None

#### parse_string_failsWithNull
- **Intent:** The parse_string_failsWithNull method attempts to parse a null JSON string into a value using the Json_Test class, which should fail because parsing null strings is not allowed.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

#### parse_reader
- **Intent:** The parse_reader method parses a JSON reader into a value using the Json_Test class.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertEquals, value, parse
- **Variables:** reader

#### parse_reader_failsWithNull
- **Intent:** The parse_reader_failsWithNull method attempts to parse a null JSON reader into a value using the Json_Test class, which should fail because parsing null readers is not allowed.
- **Parameters:** None
- **Returns:** void
- **Calls:** assertException
- **Variables:** None

#### run
- **Intent:** The run method tests various types of values (integers, longs, floats, doubles, booleans, strings) and their behavior with objects in the Json_Test class yet again.
- **Parameters:** None
- **Returns:** void
- **Calls:** value, array, parse
- **Variables:** None

## Internal Call Relationships
- `literalConstants -> assertTrue`
- `literalConstants -> isNull`
- `literalConstants -> isTrue`
- `literalConstants -> isFalse`
- `value_int -> assertEquals`
- `value_int -> toString`
- `value_int -> value`
- `value_long -> assertEquals`
- `value_long -> toString`
- `value_long -> value`
- `value_float -> assertEquals`
- `value_float -> toString`
- `value_float -> value`
- `value_float_cutsOffPointZero -> assertEquals`
- `value_float_cutsOffPointZero -> toString`
- `value_float_cutsOffPointZero -> value`
- `value_float_failsWithInfinity -> assertException`
- `run -> value`
- `run -> array`
- `run -> parse`
- `value_float_failsWithNaN -> assertException`
- `value_double -> assertEquals`
- `value_double -> toString`
- `value_double -> value`
- `value_double_cutsOffPointZero -> assertEquals`
- `value_double_cutsOffPointZero -> toString`
- `value_double_cutsOffPointZero -> value`
- `value_double_failsWithInfinity -> assertException`
- `value_double_failsWithNaN -> assertException`
- `value_boolean -> assertSame`
- `value_boolean -> value`
- `value_string -> assertEquals`
- `value_string -> asString`
- `value_string -> value`
- `value_string_toleratesNull -> assertSame`
- `value_string_toleratesNull -> value`
- `array -> assertEquals`
- `array -> array`
- `array_int -> assertEquals`
- `array_int -> add`
- `array_int -> array`
- `array_int_failsWithNull -> assertException`
- `array_long -> assertEquals`
- `array_long -> add`
- `array_long -> array`
- `array_long_failsWithNull -> assertException`
- `array_float -> assertEquals`
- `array_float -> add`
- `array_float -> array`
- `array_float_failsWithNull -> assertException`
- `array_double -> assertEquals`
- `array_double -> add`
- `array_double -> array`
- `array_double_failsWithNull -> assertException`
- `array_boolean -> assertEquals`
- `array_boolean -> add`
- `array_boolean -> array`
- `array_boolean_failsWithNull -> assertException`
- `array_string -> assertEquals`
- `array_string -> add`
- `array_string -> array`
- `array_string_failsWithNull -> assertException`
- `object -> assertEquals`
- `object -> object`
- `parse_string -> assertEquals`
- `parse_string -> value`
- `parse_string -> parse`
- `parse_string_failsWithNull -> assertException`
- `parse_reader -> assertEquals`
- `parse_reader -> value`
- `parse_reader -> parse`
- `parse_reader_failsWithNull -> assertException`

## Entry Points
> These functions are never called from anywhere in the project.

- `literalConstants`
- `value_int`
- `value_long`
- `value_float`
- `value_float_cutsOffPointZero`
- `value_float_failsWithInfinity`
- `value_float_failsWithNaN`
- `value_double`
- `value_double_cutsOffPointZero`
- `value_double_failsWithInfinity`
- `value_double_failsWithNaN`
- `value_boolean`
- `value_string`
- `value_string_toleratesNull`
- `array_int`
- `array_int_failsWithNull`
- `array_long`
- `array_long_failsWithNull`
- `array_float`
- `array_float_failsWithNull`
- `array_double`
- `array_double_failsWithNull`
- `array_boolean`
- `array_boolean_failsWithNull`
- `array_string`
- `array_string_failsWithNull`
- `parse_string`
- `parse_string_failsWithNull`
- `parse_reader`
- `parse_reader_failsWithNull`

## Exported Functions
> Not called within this file but used by other files in the project.

- `run`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `assertEquals` — called by 17 function(s)
- `value` — called by 12 function(s)
- `assertException` — called by 12 function(s)
- `array` — called by 8 function(s)
- `toString` — called by 6 function(s)

## Recursive Functions
> These functions call themselves directly.

- `array` — calls itself directly
- `object` — calls itself directly

## Longest Execution Path
- `run → array → assertEquals`

