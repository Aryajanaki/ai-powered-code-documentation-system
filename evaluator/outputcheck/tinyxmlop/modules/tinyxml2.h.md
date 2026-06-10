# tinyxml2.h

**Path:** `tinyxml2.h`

**Language:** C

## Imports
- `#   include <ctype.h>`
- `#   include <limits.h>`
- `#   include <stdio.h>`
- `#   include <stdlib.h>`
- `#   include <string.h>`
- `#		include <stddef.h>`
- `#   include <cctype>`
- `#   include <climits>`
- `#   include <cstdio>`
- `#   include <cstdlib>`
- `#   include <cstring>`
- `#include <stdint.h>`
- `#       include <android/log.h>`
- `#       include <assert.h>`

## Functions

### Module-level Functions

#### tinyxml2
- **Intent:** **XML Parsing and Generation**:.
- **Parameters:** None
- **Returns:** namespace
- **Calls:** PreviousSiblingElement
- **Variables:** XMLDocument, XMLElement, XMLAttribute, XMLComment, XMLText, XMLDeclaration, XMLUnknown, XMLPrinter, PreviousSiblingElement, name

#### TINYXML2_LIB
- **Intent:** **Error Handling**:.
- **Parameters:** None
- **Returns:** class
- **Calls:** StrPair, CollapseWhitespace, LastChildElement, GetDocument, FirstChildElement, _node
- **Variables:** GetStr, SetStr, str, ParseText, in, endTag, curLineNumPtr, ParseName, TransferTo, other, Reset, _flags, _start, _end, operator, _mem, _pool, _allocated, _size, LastChildElement, name

#### Set
- **Intent:** **Node Types**:.
- **Parameters:** char* start, char* end, int flags
- **Returns:** void
- **Calls:** Reset
- **Variables:** None

#### Empty
- **Intent:** **Memory Management**:.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### SetInternedStr
- **Intent:** **Outputting to Files**:.
- **Parameters:** const char* str
- **Returns:** void
- **Calls:** Reset
- **Variables:** None

#### Clear
- **Intent:** **Node Manipulation**:.
- **Parameters:** None
- **Returns:** void
- **Calls:** Empty, Pop
- **Variables:** None

#### Push
- **Intent:** **Module and Utilities**:.
- **Parameters:** T t
- **Returns:** void
- **Calls:** EnsureCapacity
- **Variables:** None

#### PushArr
- **Intent:** **Constants and Configurations**:.
- **Parameters:** size_t count
- **Returns:** T*
- **Calls:** EnsureCapacity
- **Variables:** ret

#### Pop
- **Intent:** The function 'Pop' is used to remove the last item from a stack, returning it. It's a crucial part of managing data structures in C programming.
- **Parameters:** None
- **Returns:** T
- **Calls:** None
- **Variables:** None

#### PopArr
- **Intent:** The PopArr function takes an unsigned integer count as a parameter and deletes up to the first count elements from a dynamically allocated array of type T. It also makes assertions using the TIXMLASSERT function to ensure that the array pointer is not null and the count does not exceed the array's length. The file size of PopArr is large, and its code style is partially-documented.
- **Parameters:** size_t count
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### Empty
- **Intent:** **Memory Management**:.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### const
- **Intent:** The const keyword in C is used to declare that a variable or function cannot be modified after its declaration. This prevents unintentional modifications, which can lead to bugs and unexpected behavior in programs.
- **Parameters:** None
- **Returns:** T
- **Calls:** None
- **Variables:** None

#### PeekTop
- **Intent:** The function PeekTop is designed to retrieve the top item from a stack, but it does so in a manner that can be unsafe if not handled properly. It returns a value of type T, which is expected to be the last element pushed onto the stack. The function includes assertions to ensure that the stack is not empty before attempting to access the top element. The size of the code for PeekTop is relatively large, suggesting it could handle more complex data structures or scenarios than simpler functions. The code style appears to lack proper documentation, making it difficult for other developers to understand how to use the function effectively. It is classified as an exported function used by other files in the system.
- **Parameters:** None
- **Returns:** T
- **Calls:** None
- **Variables:** None

#### Size
- **Intent:** The Size function returns the file size of the specified file, but it may be large and requires careful handling due to its partially-documented code style.
- **Parameters:** None
- **Returns:** size_t
- **Calls:** None
- **Variables:** None

#### Capacity
- **Intent:** The 'Capacity' function in the XML library is used to specify the maximum number of elements that can be stored in a document object. It returns the current capacity and has no direct impact on how many elements are actually allocated or used by the document. The function is documented partially but has no role in the functioning of the XML parser.
- **Parameters:** None
- **Returns:** size_t
- **Calls:** None
- **Variables:** None

#### SwapRemove
- **Intent:** The SwapRemove function takes an integer i as a parameter and swaps the element at index i with the last element in the array. It then removes the last element from the array, effectively shortening it by one element. This function is particularly useful for managing arrays where removing elements requires maintaining their order or functionality.
- **Parameters:** size_t i
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### Mem
- **Intent:** The Mem function is a crucial utility for allocating and managing memory in your C program. It ensures that you have enough space to store data efficiently, handling cases where the requested memory might not be available due to constraints or resource limitations.
- **Parameters:** None
- **Returns:** T*
- **Calls:** None
- **Variables:** None

#### Mem
- **Intent:** The Mem function is a crucial utility for allocating and managing memory in your C program. It ensures that you have enough space to store data efficiently, handling cases where the requested memory might not be available due to constraints or resource limitations.
- **Parameters:** None
- **Returns:** T*
- **Calls:** None
- **Variables:** None

#### EnsureCapacity
- **Intent:** The 'EnsureCapacity' function in C ensures that the storage allocated for an array or list is sufficient to hold at least 'cap' elements. It does this by checking if the current allocation is sufficient and if not, it reallocates memory to accommodate more space.
- **Parameters:** size_t cap
- **Returns:** void
- **Calls:** None
- **Variables:** cap, newAllocated, new, newMem

#### MemPool
- **Intent:** MemPool is a data structure used for managing memory in large applications by providing a pool of reusable memory blocks. It supports direct recursion to optimize memory usage and improve performance.
- **Parameters:** None
- **Returns:** class
- **Calls:** MemPool, Clear
- **Variables:** operator, _root, _currentAllocs, _nAllocs, _maxAllocs, _nUntracked

#### MemPool
- **Intent:** MemPool is a data structure used for managing memory in large applications by providing a pool of reusable memory blocks. It supports direct recursion to optimize memory usage and improve performance.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** MemPool, Clear
- **Variables:** None

#### ItemSize
- **Intent:** The ItemSize function returns the file size in bytes for a virtual item, which may be quite large compared to regular files.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### Clear
- **Intent:** **Node Manipulation**:.
- **Parameters:** None
- **Returns:** void
- **Calls:** Empty, Pop
- **Variables:** lastBlock

#### ItemSize
- **Intent:** The ItemSize function returns the file size in bytes for a virtual item, which may be quite large compared to regular files.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### CurrentAllocs
- **Intent:** CurrentAllocs is a function that returns the total number of memory allocations currently in use within your program. This is useful for monitoring and debugging purposes to ensure there are no leaks or excessive resource usage.
- **Parameters:** None
- **Returns:** size_t
- **Calls:** None
- **Variables:** None

#### Alloc
- **Intent:** The 'Alloc' function in the context of your documentation refers to a memory allocation function that is part of a larger system responsible for managing dynamic memory. It returns a virtual pointer to the newly allocated memory block. The function takes no arguments and is typically used by other functions in the system as part of their implementation. The Push call indicates that this function might push some context onto the call stack, which could be necessary for proper resource management or logging. The _root variable likely refers to the root element of an XML tree being constructed, while _result is a pointer to the allocated memory block that contains the result of some operation. The TIXMLASSERT function appears to be used for assertion checks during the execution of the code, which might indicate that there are problems with the memory allocation process or incorrect usage.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** Push
- **Variables:** Block, block, blockItems, i, _root, result

#### override
- **Intent:** The override keyword in C is used to indicate that a function declaration overrides a virtual function from a base class. It helps ensure that the function call matches the one expected by the base class, preventing compile-time errors related to method signatures mismatching.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** item

#### Trace
- **Intent:** The Trace function, which is a C function that takes the name of a variable as an argument and prints its value to the console using printf. It also calls other functions like Size to retrieve information about the size of the variable and Ext_calls: printf to display external calls made by the function. The file size of the code is large, and it uses partially-documented programming practices.
- **Parameters:** const char* name
- **Returns:** void
- **Calls:** Size
- **Variables:** None

#### SetTracked
- **Intent:** The function SetTracked is used to mark a resource as being tracked, which allows it to be monitored and managed more effectively.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### Untracked
- **Intent:** The Untracked function returns the size of a file that has not yet been committed to source control. It is considered part of the exported code base and can be used by other files in the project to check the size of large files that have not been updated yet.
- **Parameters:** None
- **Returns:** size_t
- **Calls:** None
- **Variables:** None

#### TINYXML2_LIB
- **Intent:** **Error Handling**:.
- **Parameters:** None
- **Returns:** class
- **Calls:** StrPair, CollapseWhitespace, LastChildElement, GetDocument, FirstChildElement, _node
- **Variables:** None

#### VisitEnter
- **Intent:** VisitEnter is a function that takes a pointer to an XML element and its attributes as parameters. It performs some action based on the type of XML element passed, such as initializing variables or handling specific XML structures.
- **Parameters:** const XMLDocument, &, /*doc*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### VisitExit
- **Intent:** The function VisitExit is a part of the system designed to traverse and process XML elements. It requires an element pointer as input and returns a virtual type that likely signifies some form of processing or examination of the element. The function's file size is relatively large, which may indicate it contains significant logic for handling XML structures. Its code style is partially documented, suggesting that while the function itself might be well-structured, there are more details about its functionality and implementation that are not fully described in the provided information. Finally, VisitExit is marked as an exported function, indicating that it can be used by other parts of the system.
- **Parameters:** const XMLDocument, &, /*doc*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### VisitEnter
- **Intent:** VisitEnter is a function that takes a pointer to an XML element and its attributes as parameters. It performs some action based on the type of XML element passed, such as initializing variables or handling specific XML structures.
- **Parameters:** const XMLElement, &, /*element*/, const XMLAttribute*, /*firstAttribute*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### VisitExit
- **Intent:** The function VisitExit is a part of the system designed to traverse and process XML elements. It requires an element pointer as input and returns a virtual type that likely signifies some form of processing or examination of the element. The function's file size is relatively large, which may indicate it contains significant logic for handling XML structures. Its code style is partially documented, suggesting that while the function itself might be well-structured, there are more details about its functionality and implementation that are not fully described in the provided information. Finally, VisitExit is marked as an exported function, indicating that it can be used by other parts of the system.
- **Parameters:** const XMLElement, &, /*element*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### Visit
- **Intent:** The Visit function is a crucial method in the XML parsing process provided by some libraries, allowing developers to iterate over all the nodes of an XML document. It takes an object of type XMLUnknown and an unknown parameter (/*unknown*/). The function returns a virtual value, indicating the success or failure of its execution.
- **Parameters:** const XMLDeclaration, &, /*declaration*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### Visit
- **Intent:** The Visit function is a crucial method in the XML parsing process provided by some libraries, allowing developers to iterate over all the nodes of an XML document. It takes an object of type XMLUnknown and an unknown parameter (/*unknown*/). The function returns a virtual value, indicating the success or failure of its execution.
- **Parameters:** const XMLText, &, /*text*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### Visit
- **Intent:** The Visit function is a crucial method in the XML parsing process provided by some libraries, allowing developers to iterate over all the nodes of an XML document. It takes an object of type XMLUnknown and an unknown parameter (/*unknown*/). The function returns a virtual value, indicating the success or failure of its execution.
- **Parameters:** const XMLComment, &, /*comment*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### Visit
- **Intent:** The Visit function is a crucial method in the XML parsing process provided by some libraries, allowing developers to iterate over all the nodes of an XML document. It takes an object of type XMLUnknown and an unknown parameter (/*unknown*/). The function returns a virtual value, indicating the success or failure of its execution.
- **Parameters:** const XMLUnknown, &, /*unknown*/
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### TINYXML2_LIB
- **Intent:** **Error Handling**:.
- **Parameters:** None
- **Returns:** class
- **Calls:** StrPair, CollapseWhitespace, LastChildElement, GetDocument, FirstChildElement, _node
- **Variables:** ReadBOM, p, hasBOM, GetCharacterRef, value, length, ConvertUTF32ToUTF8, output, ToStr, buffer, ToInt, str, ToUnsigned, ToBool, ToFloat, ToDouble, ToInt64, ToUnsigned64, SetBoolSerialization, writeTrue, writeFalse, writeBoolTrue, writeBoolFalse

#### SkipWhiteSpace
- **Intent:** The 'SkipWhiteSpace' function takes a pointer to a character array p and an integer pointer curLineNumPtr. It skips any whitespace characters at the beginning of the string. This is done by calling helper functions such as IsWhiteSpace and SkipWhiteSpace, which perform recursive calls until a non-whitespace character is encountered or the end of the string is reached. The function modifies the input pointers to keep track of the current position in the string and line number, respectively.
- **Parameters:** const char* p, int* curLineNumPtr
- **Returns:** char*
- **Calls:** IsWhiteSpace, SkipWhiteSpace
- **Variables:** None

#### SkipWhiteSpace
- **Intent:** The 'SkipWhiteSpace' function takes a pointer to a character array p and an integer pointer curLineNumPtr. It skips any whitespace characters at the beginning of the string. This is done by calling helper functions such as IsWhiteSpace and SkipWhiteSpace, which perform recursive calls until a non-whitespace character is encountered or the end of the string is reached. The function modifies the input pointers to keep track of the current position in the string and line number, respectively.
- **Parameters:** char* const p, int* curLineNumPtr
- **Returns:** char*
- **Calls:** IsWhiteSpace, SkipWhiteSpace
- **Variables:** None

#### IsWhiteSpace
- **Intent:** The IsWhiteSpace function checks if a character is considered white space in the context of Unicode text. It returns true if the character is one of the standard whitespace characters (like spaces, tabs, and newlines) or if it falls within a range where UTF-8 continuation bytes are allowed for valid Unicode sequences.
- **Parameters:** char p
- **Returns:** bool
- **Calls:** IsUTF8Continuation
- **Variables:** None

#### IsNameStartChar
- **Intent:** The function IsNameStartChar checks if the given character ch can be used as the first character of a name in a programming language, ensuring it adheres to certain rules for naming conventions. It does so by utilizing the standard C library function isalpha, which determines whether the character is an alphabet letter (either lowercase or uppercase). The function returns true if the character meets these criteria and false otherwise.
- **Parameters:** unsigned char ch
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### IsNameChar
- **Intent:** The function IsNameChar checks if a given character is part of the ASCII range used for names in C. It is designed to be used in contexts where strings are expected to start with letters, numbers, or underscores. The function returns true if the character is allowed according to C naming rules, and false otherwise.
- **Parameters:** unsigned char ch
- **Returns:** bool
- **Calls:** IsNameStartChar
- **Variables:** None

#### IsPrefixHex
- **Intent:** The function IsPrefixHex checks if a given string is a valid hexadecimal prefix. It returns true if the input string starts with '0x' (case-insensitive) and represents a valid hexadecimal number, otherwise it returns false.
- **Parameters:** const char* p
- **Returns:** bool
- **Calls:** SkipWhiteSpace
- **Variables:** None

#### StringEqual
- **Intent:** The StringEqual function compares up to nChar characters of two strings (p and q) for equality. If the strings match within the first nChar characters, it returns true; otherwise, it returns false. The function does not modify the input strings and uses standard C library functions like strncmp under the hood.
- **Parameters:** const char* p, const char* q, int nChar=INT_MAX
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### IsUTF8Continuation
- **Intent:** IsUTF8Continuation checks if a byte in a UTF-8 sequence is a continuation byte, allowing it to determine the length of the complete character it represents.
- **Parameters:** const char p
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### TINYXML2_LIB
- **Intent:** **Error Handling**:.
- **Parameters:** None
- **Returns:** class
- **Calls:** StrPair, CollapseWhitespace, LastChildElement, GetDocument, FirstChildElement, _node
- **Variables:** XMLDocument, XMLElement, ChildElementCount, value, Value, SetValue, val, FirstChildElement, name

#### GetDocument
- **Intent:** The GetDocument function in C retrieves an XML document based on a specified path. It returns a pointer to an XMLDocument object containing the parsed data, which must be freed by the caller after its use. This function uses TIXMLASSERT for error checking and is suitable for handling large XML files efficiently.
- **Parameters:** None
- **Returns:** XMLDocument*
- **Calls:** None
- **Variables:** None

#### ToElement
- **Intent:** The ToElement function converts a given XML tree into an equivalent C++ representation using the XML::LibXML library. It returns a pointer to the new element, which is created by recursively traversing through the original XML tree structure and converting each node into its corresponding C++ element. The function is designed to handle complex XML structures and convert them into a form that can be easily manipulated or analyzed in C++.
- **Parameters:** None
- **Returns:** virtual*
- **Calls:** ToElement
- **Variables:** None

#### ToText
- **Intent:** The ToText function converts a data structure into an XML text representation. It is part of a larger system for handling and transforming structured data into a format suitable for electronic exchange or storage. The function returns a pointer to the generated XML text string, which can be used further in applications that require specific XML structures.
- **Parameters:** None
- **Returns:** virtual*
- **Calls:** ToText
- **Variables:** None

#### ToComment
- **Intent:** The ToComment function is used to comment on large and complex codebases by providing detailed explanations of the code's functionality. It takes in a piece of code as input and generates comments that break down the code into its individual components, explaining each step and variable used. The comments are then added to the codebase to make it easier for other developers to understand and maintain the system.
- **Parameters:** None
- **Returns:** virtual*
- **Calls:** None
- **Variables:** None

#### ToDocument
- **Intent:** ToDocument is a function in the C programming language that returns a virtual value. It is part of the library used for parsing XML documents and includes assertions to ensure data integrity. The file size is substantial, indicating a complex implementation. The code style is partly documented, which means there are some comments or documentation available but not complete or uniform throughout the file. ToDocument plays an essential role in the library's functionality by being exported and utilized by other modules.
- **Parameters:** None
- **Returns:** virtual*
- **Calls:** None
- **Variables:** None

#### ToDeclaration
- **Intent:** The ToDeclaration function is used to create an XML declaration structure, which includes version and encoding information, required by XML documents. It returns a pointer to this structure and requires knowledge of the internal workings of the XML parser it uses. This function is part of a larger XML handling library and involves direct recursion due to its recursive nature in creating nested elements and attributes.
- **Parameters:** None
- **Returns:** virtual*
- **Calls:** ToDeclaration
- **Variables:** None

#### ToUnknown
- **Intent:** The ToUnknown function returns a pointer to an XML unknown object. It is called from other functions and has a large file size, partially documented code style, and uses direct recursion.
- **Parameters:** None
- **Returns:** virtual*
- **Calls:** ToUnknown
- **Variables:** None

#### ToElement
- **Intent:** The ToElement function converts a given XML tree into an equivalent C++ representation using the XML::LibXML library. It returns a pointer to the new element, which is created by recursively traversing through the original XML tree structure and converting each node into its corresponding C++ element. The function is designed to handle complex XML structures and convert them into a form that can be easily manipulated or analyzed in C++.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToElement
- **Variables:** None

#### ToText
- **Intent:** The ToText function converts a data structure into an XML text representation. It is part of a larger system for handling and transforming structured data into a format suitable for electronic exchange or storage. The function returns a pointer to the generated XML text string, which can be used further in applications that require specific XML structures.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToText
- **Variables:** None

#### ToComment
- **Intent:** The ToComment function is used to comment on large and complex codebases by providing detailed explanations of the code's functionality. It takes in a piece of code as input and generates comments that break down the code into its individual components, explaining each step and variable used. The comments are then added to the codebase to make it easier for other developers to understand and maintain the system.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### ToDocument
- **Intent:** ToDocument is a function in the C programming language that returns a virtual value. It is part of the library used for parsing XML documents and includes assertions to ensure data integrity. The file size is substantial, indicating a complex implementation. The code style is partly documented, which means there are some comments or documentation available but not complete or uniform throughout the file. ToDocument plays an essential role in the library's functionality by being exported and utilized by other modules.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### ToDeclaration
- **Intent:** The ToDeclaration function is used to create an XML declaration structure, which includes version and encoding information, required by XML documents. It returns a pointer to this structure and requires knowledge of the internal workings of the XML parser it uses. This function is part of a larger XML handling library and involves direct recursion due to its recursive nature in creating nested elements and attributes.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToDeclaration
- **Variables:** None

#### ToUnknown
- **Intent:** The ToUnknown function returns a pointer to an XML unknown object. It is called from other functions and has a large file size, partially documented code style, and uses direct recursion.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToUnknown
- **Variables:** None

#### GetLineNum
- **Intent:** The GetLineNum function returns an integer representing the line number where a specified section of code begins in a large file, which is typically used by other files for reference or analysis.
- **Parameters:** None
- **Returns:** int
- **Calls:** None
- **Variables:** None

#### Parent
- **Intent:** The 'Parent' function in this code is responsible for creating an XML node and returns it to be used by other parts of the application. It is a complex operation with a high file size, requiring detailed documentation to understand its usage effectively. The code style, particularly with partially-documented functions, indicates that maintaining quality standards for coding may be challenging for the current team.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** None
- **Variables:** None

#### Parent
- **Intent:** The 'Parent' function in this code is responsible for creating an XML node and returns it to be used by other parts of the application. It is a complex operation with a high file size, requiring detailed documentation to understand its usage effectively. The code style, particularly with partially-documented functions, indicates that maintaining quality standards for coding may be challenging for the current team.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** None
- **Variables:** None

#### NoChildren
- **Intent:** The NoChildren function, which is part of the C codebase, returns a boolean value indicating whether a particular node in the tree structure does not have any children. It's important to note that this functionality is primarily found in large and complex projects where managing node relationships efficiently is crucial for maintaining data integrity and performance.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### FirstChild
- **Intent:** The FirstChild function returns a handle to the first child of an XML element. It traverses the XML tree in a depth-first manner and provides access to the immediate children of the current node. This function is particularly useful for processing XML data by iterating over all elements within a given parent node.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** FirstChild, XMLConstHandle
- **Variables:** None

#### FirstChild
- **Intent:** The FirstChild function returns a handle to the first child of an XML element. It traverses the XML tree in a depth-first manner and provides access to the immediate children of the current node. This function is particularly useful for processing XML data by iterating over all elements within a given parent node.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** FirstChild, XMLConstHandle
- **Variables:** None

#### LastChild
- **Intent:** The LastChild function returns a handle to the last child element of an XML node in C.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** LastChild, XMLConstHandle
- **Variables:** None

#### LastChild
- **Intent:** The LastChild function returns a handle to the last child element of an XML node in C.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** LastChild, XMLConstHandle
- **Variables:** None

#### PreviousSibling
- **Intent:** The PreviousSibling function in C returns a handle to the previous sibling of the current element within an XML tree structure, which is defined by its type. This handle can then be used to navigate through the XML nodes to access or manipulate them as needed.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** PreviousSibling, XMLConstHandle
- **Variables:** None

#### PreviousSibling
- **Intent:** The PreviousSibling function in C returns a handle to the previous sibling of the current element within an XML tree structure, which is defined by its type. This handle can then be used to navigate through the XML nodes to access or manipulate them as needed.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** PreviousSibling, XMLConstHandle
- **Variables:** None

#### NextSibling
- **Intent:** The NextSibling function returns the next sibling of an XML node, allowing you to traverse the document structure in a depth-first manner.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** NextSibling, XMLConstHandle
- **Variables:** None

#### NextSibling
- **Intent:** The NextSibling function returns the next sibling of an XML node, allowing you to traverse the document structure in a depth-first manner.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** NextSibling, XMLConstHandle
- **Variables:** None

#### LinkEndChild
- **Intent:** The LinkEndChild function is used to append an XML node as the last child of a given parent node in an XML document. This involves adding the specified XMLNode* object to the end of the list of children under the parent, and then updating any necessary references or attributes if the addition changes the structure of the XML document.
- **Parameters:** XMLNode* addThis
- **Returns:** XMLNode*
- **Calls:** InsertEndChild
- **Variables:** None

#### SetUserData
- **Intent:** The SetUserData function, part of a C library, assigns a pointer to any data structure to an object. This allows the programmer to pass additional information or data that can be accessed throughout the lifetime of the object without needing to modify the object itself. The userData parameter is passed as a void pointer, which means it can point to virtually any type of data.
- **Parameters:** void* userData
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### GetUserData
- **Intent:** The GetUserData function retrieves user data stored in memory for a specified key, returning a pointer to the data. It is documented with a large file size and follows partial-documented code practices, making it an exported function primarily utilized by other files within the system.
- **Parameters:** None
- **Returns:** void*
- **Calls:** None
- **Variables:** None

#### ToText
- **Intent:** The ToText function converts a data structure into an XML text representation. It is part of a larger system for handling and transforming structured data into a format suitable for electronic exchange or storage. The function returns a pointer to the generated XML text string, which can be used further in applications that require specific XML structures.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToText
- **Variables:** None

#### ToText
- **Intent:** The ToText function converts a data structure into an XML text representation. It is part of a larger system for handling and transforming structured data into a format suitable for electronic exchange or storage. The function returns a pointer to the generated XML text string, which can be used further in applications that require specific XML structures.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToText
- **Variables:** None

#### SetCData
- **Intent:** The SetCData function in the provided code sets whether a data structure should be treated as character data (CDATA) or not, typically for XML processing.
- **Parameters:** bool isCData
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### CData
- **Intent:** The CData function returns a boolean value and has a large file size, but it is partly documented. It is an exported function that is used by other files in the software project.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### XMLText
- **Intent:** The XMLText function is used to extract text from an XML document. It returns a virtual object that can be iterated over to access each node's text content, which is useful for data processing or analysis in applications that handle XML files. The function is designed to be efficient and flexible, capable of handling large volumes of text content without requiring excessive memory.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### ToComment
- **Intent:** The ToComment function is used to comment on large and complex codebases by providing detailed explanations of the code's functionality. It takes in a piece of code as input and generates comments that break down the code into its individual components, explaining each step and variable used. The comments are then added to the codebase to make it easier for other developers to understand and maintain the system.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### ToDeclaration
- **Intent:** The ToDeclaration function is used to create an XML declaration structure, which includes version and encoding information, required by XML documents. It returns a pointer to this structure and requires knowledge of the internal workings of the XML parser it uses. This function is part of a larger XML handling library and involves direct recursion due to its recursive nature in creating nested elements and attributes.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToDeclaration
- **Variables:** None

#### ToUnknown
- **Intent:** The ToUnknown function returns a pointer to an XML unknown object. It is called from other functions and has a large file size, partially documented code style, and uses direct recursion.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToUnknown
- **Variables:** None

#### XMLAttribute
- **Intent:** The XMLAttribute function in C is designed to handle attributes within an XML structure. It returns a pointer to a virtual object representing an attribute of the current element being parsed. The function also calls several other methods such as Name, XMLAttribute, Value, SetValue, ParseDeep, and XMLElement. The file size of this function is large, indicating it may be complex or resource-intensive. The code style is partially documented, meaning that some parts of the function are poorly commented but others are well-commented to provide clarity and maintainability. The mechanism used for XML parsing with this function involves a direct recursion approach, which can lead to potential issues such as stack overflow if not handled properly.
- **Parameters:** None
- **Returns:** class
- **Calls:** Name, XMLAttribute, Value, SetValue, ParseDeep, XMLElement
- **Variables:** XMLElement, Value, QueryIntValue, value, QueryUnsignedValue, QueryInt64Value, QueryUnsigned64Value, QueryBoolValue, QueryDoubleValue, QueryFloatValue, SetAttribute, operator, SetName, name, ParseDeep, p, curLineNumPtr, StrPair, _parseLineNum, _next, _memPool, TINYXML2_LIB, XMLDocument, SetValue, str, override, Accept, visitor, Attribute, IntAttribute, UnsignedAttribute, Int64Attribute, Unsigned64Attribute, BoolAttribute, DoubleAttribute, FloatAttribute, DeleteAttribute, FindAttribute, GetText, SetText, inText, QueryIntText, ival, QueryUnsignedText, uval, QueryInt64Text, QueryUnsigned64Text, QueryBoolText, bval, QueryDoubleText, dval, QueryFloatText, fval, IntText, UnsignedText, Int64Text, Unsigned64Text, BoolText, DoubleText, FloatText, InsertNewChildElement, InsertNewComment, comment, InsertNewText, text, InsertNewDeclaration, InsertNewUnknown, ShallowClone, document, ShallowEqual, compare, FindOrCreateAttribute, ParseAttributes, attribute, CreateAttribute, _closingType, _rootAttribute

#### GetLineNum
- **Intent:** The GetLineNum function returns an integer representing the line number where a specified section of code begins in a large file, which is typically used by other files for reference or analysis.
- **Parameters:** None
- **Returns:** int
- **Calls:** None
- **Variables:** None

#### Next
- **Intent:** The Next function is designed to traverse through a list of XML attributes, retrieving the next attribute in the sequence. It returns a pointer to an XMLAttribute structure containing the details of the next attribute encountered, which can be used for further processing or manipulation within applications that interact with XML data.
- **Parameters:** None
- **Returns:** XMLAttribute*
- **Calls:** None
- **Variables:** None

#### IntValue
- **Intent:** The IntValue function returns an integer value, which is called through the QueryIntValue call. It requires a variable i for execution, and it exists in a file with a large code size but uses some partially-documented syntax.
- **Parameters:** None
- **Returns:** int
- **Calls:** QueryIntValue
- **Variables:** i

#### Int64Value
- **Intent:** The Int64Value function returns an integer value of type int64_t, which can represent values ranging from -9,223,372,036,854,775,808 to 9,223,372,036,854,775,807. It is called by the QueryInt64Value function and requires an integer variable named i. The code style of this function is partially documented.
- **Parameters:** None
- **Returns:** int64_t
- **Calls:** QueryInt64Value
- **Variables:** i

#### Unsigned64Value
- **Intent:** The Unsigned64Value function returns a 64-bit unsigned integer value. It makes calls to QueryUnsigned64Value, and uses the variable i. The file size of this code is large, and it follows mostly documented code styles.
- **Parameters:** None
- **Returns:** uint64_t
- **Calls:** QueryUnsigned64Value
- **Variables:** i

#### UnsignedValue
- **Intent:** The UnsignedValue function returns a non-negative integer value, and it calls the QueryUnsignedValue function to retrieve the desired number. The variable i is used for iteration purposes. This function has a significant file size, which can make debugging more challenging, as it may contain complex data structures or algorithms. The code style is partially-documented, with some parts requiring additional explanation to understand its functionality.
- **Parameters:** None
- **Returns:** unsigned
- **Calls:** QueryUnsignedValue
- **Variables:** i

#### BoolValue
- **Intent:** The BoolValue function takes a boolean query result and returns a boolean value based on the truth of the query. It is part of a larger system for managing boolean queries, with calls to another function, QueryBoolValue, used internally to perform more complex operations. The code is relatively large but well-documented.
- **Parameters:** None
- **Returns:** bool
- **Calls:** QueryBoolValue
- **Variables:** b

#### DoubleValue
- **Intent:** The DoubleValue function returns a double value based on the result of querying the database for a double-valued key.
- **Parameters:** None
- **Returns:** double
- **Calls:** QueryDoubleValue
- **Variables:** d

#### FloatValue
- **Intent:** The FloatValue function in this code snippet returns a floating-point number, and it requires calling the QueryFloatValue function. The variable f is used to hold the result, and the file size for this function is large, suggesting complex data handling or calculations. The function style is partially documented, indicating that it may require additional documentation for its implementation details. Its primary role is as an entry point into the codebase.
- **Parameters:** None
- **Returns:** float
- **Calls:** QueryFloatValue
- **Variables:** f

#### XMLAttribute
- **Intent:** The XMLAttribute function in C is designed to handle attributes within an XML structure. It returns a pointer to a virtual object representing an attribute of the current element being parsed. The function also calls several other methods such as Name, XMLAttribute, Value, SetValue, ParseDeep, and XMLElement. The file size of this function is large, indicating it may be complex or resource-intensive. The code style is partially documented, meaning that some parts of the function are poorly commented but others are well-commented to provide clarity and maintainability. The mechanism used for XML parsing with this function involves a direct recursion approach, which can lead to potential issues such as stack overflow if not handled properly.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** Name, XMLAttribute, Value, SetValue, ParseDeep, XMLElement
- **Variables:** None

#### ToElement
- **Intent:** The ToElement function converts a given XML tree into an equivalent C++ representation using the XML::LibXML library. It returns a pointer to the new element, which is created by recursively traversing through the original XML tree structure and converting each node into its corresponding C++ element. The function is designed to handle complex XML structures and convert them into a form that can be easily manipulated or analyzed in C++.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToElement
- **Variables:** None

#### ToElement
- **Intent:** The ToElement function converts a given XML tree into an equivalent C++ representation using the XML::LibXML library. It returns a pointer to the new element, which is created by recursively traversing through the original XML tree structure and converting each node into its corresponding C++ element. The function is designed to handle complex XML structures and convert them into a form that can be easily manipulated or analyzed in C++.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** ToElement
- **Variables:** None

#### QueryIntAttribute
- **Intent:** The QueryIntAttribute function takes an attribute name and retrieves its integer value from XML data. It returns the error status of the operation and may call FindAttribute to locate the attribute within the XML structure.
- **Parameters:** const char* name, int* value
- **Returns:** XMLError
- **Calls:** FindAttribute, QueryIntValue
- **Variables:** FindAttribute, a

#### QueryUnsignedAttribute
- **Intent:** The QueryUnsignedAttribute function retrieves the unsigned integer value of an attribute from an XML node specified by its name. It takes two parameters: the attribute's name and a pointer to store the unsigned integer value, respectively. The function returns a success/error indicator, indicating whether the operation was successful or if there was an error.
- **Parameters:** const char* name, unsigned int* value
- **Returns:** XMLError
- **Calls:** FindAttribute, QueryUnsignedValue
- **Variables:** FindAttribute, a

#### QueryInt64Attribute
- **Intent:** The 'QueryInt64Attribute' function retrieves an integer attribute from the XML data and stores it in the provided integer pointer. It requires the attribute's name as a constant character string and a pointer to store the retrieved value. The function returns an XMLError code indicating success or failure of the operation, and calls other functions like 'FindAttribute' and 'QueryInt64Value' to perform the actual lookup and parsing of the XML data.
- **Parameters:** const char* name, int64_t* value
- **Returns:** XMLError
- **Calls:** FindAttribute, QueryInt64Value
- **Variables:** FindAttribute, a

#### QueryUnsigned64Attribute
- **Intent:** The QueryUnsigned64Attribute function is used to retrieve an unsigned 64-bit attribute from an XML document based on the provided attribute name. It expects the attribute's value to be converted into an unsigned 64-bit integer and stores it in the provided value parameter. The function calls the FindAttribute method to locate the attribute in the XML element, and then uses the QueryUnsigned64Value function to convert the found attribute value into a uint64_t. The function returns a XMLError indicating success or failure of the operation.
- **Parameters:** const char* name, uint64_t* value
- **Returns:** XMLError
- **Calls:** FindAttribute, QueryUnsigned64Value
- **Variables:** FindAttribute, a

#### QueryBoolAttribute
- **Intent:** The QueryBoolAttribute function takes an attribute name and a boolean pointer as parameters. It searches for the specified attribute within an XML element's attributes using the FindAttribute function. If the attribute is found, it reads its value using the QueryBoolValue function and stores it in the provided boolean variable. The function returns an error code indicating whether the attribute was successfully queried or not.
- **Parameters:** const char* name, bool* value
- **Returns:** XMLError
- **Calls:** FindAttribute, QueryBoolValue
- **Variables:** FindAttribute, a

#### QueryDoubleAttribute
- **Intent:** QueryDoubleAttribute is a function in C that retrieves the value of a named double attribute from an XML document. It takes a string name representing the attribute's name and a pointer to a double variable value where the retrieved value will be stored. The function returns an error code, which indicates whether the operation was successful or if there was a problem. The implementation involves searching for the specified attribute using the FindAttribute function and then extracting its value as a double using the QueryDoubleValue function.
- **Parameters:** const char* name, double* value
- **Returns:** XMLError
- **Calls:** FindAttribute, QueryDoubleValue
- **Variables:** FindAttribute, a

#### QueryFloatAttribute
- **Intent:** The function QueryFloatAttribute retrieves a floating-point attribute with the specified name from an XML document. It takes a string parameter name that specifies the name of the attribute to retrieve and a pointer to a float variable where the value will be stored. The function returns an error code indicating whether the attribute was found and successfully retrieved, or if there was an error during the process.
- **Parameters:** const char* name, float* value
- **Returns:** XMLError
- **Calls:** FindAttribute, QueryFloatValue
- **Variables:** FindAttribute, a

#### QueryStringAttribute
- **Intent:** The QueryStringAttribute function is a C function that searches for a query string parameter in a given URL. It takes two parameters: the name of the parameter to find and an array of possible values for that parameter. The function returns an error code indicating whether or not the parameter was found, and it also calls other internal functions to perform the search and retrieve the value.
- **Parameters:** const char* name, const char** value
- **Returns:** XMLError
- **Calls:** FindAttribute, Value
- **Variables:** FindAttribute, a

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, int* value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, unsigned int* value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, int64_t* value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, uint64_t* value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, bool* value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, double* value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, float* value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### QueryAttribute
- **Intent:** The QueryAttribute function is a crucial part of XML parsing and configuration in C programs. It allows developers to retrieve attribute values from an XML document based on the specified attribute name. This function interacts with lower-level functions like QueryIntAttribute, QueryUnsignedAttribute, etc., to fetch different types of attribute data, such as integers, unsigned integers, long integers, unsigned long integers, boolean values, double and float numbers, and strings. It provides a flexible way to extract configuration details from XML data, which is essential for applications requiring dynamic settings or customization based on the XML structure.
- **Parameters:** const char* name, const char** value
- **Returns:** XMLError
- **Calls:** QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute
- **Variables:** None

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, const char* value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, int value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, unsigned value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, int64_t value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, uint64_t value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, bool value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, double value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### SetAttribute
- **Intent:** The SetAttribute function in C sets an attribute with the specified name to the given floating-point value. It calls FindOrCreateAttribute to ensure the attribute exists before setting its value. This mechanism is recursive, meaning it processes attributes at any level of nesting within the tree structure.
- **Parameters:** const char* name, float value
- **Returns:** void
- **Calls:** FindOrCreateAttribute, SetAttribute
- **Variables:** FindOrCreateAttribute, a

#### FirstAttribute
- **Intent:** The function FirstAttribute returns a pointer to an XML attribute data structure, suitable for use in other files within the project.
- **Parameters:** None
- **Returns:** XMLAttribute*
- **Calls:** None
- **Variables:** None

#### ClosingType
- **Intent:** The ClosingType function returns an ElementClosingType, which describes how a closing tag in a document should be handled. It is a complex structure that contains information about the type of closing, such as whether it should be self-closing or include attributes, and specifies how it should appear in the output file.
- **Parameters:** None
- **Returns:** ElementClosingType
- **Calls:** None
- **Variables:** None

#### ToDocument
- **Intent:** ToDocument is a function in the C programming language that returns a virtual value. It is part of the library used for parsing XML documents and includes assertions to ensure data integrity. The file size is substantial, indicating a complex implementation. The code style is partly documented, which means there are some comments or documentation available but not complete or uniform throughout the file. ToDocument plays an essential role in the library's functionality by being exported and utilized by other modules.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### ToDocument
- **Intent:** ToDocument is a function in the C programming language that returns a virtual value. It is part of the library used for parsing XML documents and includes assertions to ensure data integrity. The file size is substantial, indicating a complex implementation. The code style is partly documented, which means there are some comments or documentation available but not complete or uniform throughout the file. ToDocument plays an essential role in the library's functionality by being exported and utilized by other modules.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### ProcessEntities
- **Intent:** The ProcessEntities function processes a collection of entities, returning true on success or false on failure. It is implemented in a large file with complex code that includes some documentation but is not fully commented for readability. This function is exported and serves as an essential component used by other parts of the system.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### WhitespaceMode
- **Intent:** WhitespaceMode is a function that returns the whitespace mode of a file, which can be either all whitespace or only non-whitespace characters. It's commonly used in code analysis tools to identify and highlight spaces within a source file.
- **Parameters:** None
- **Returns:** Whitespace
- **Calls:** None
- **Variables:** None

#### HasBOM
- **Intent:** The function HasBOM checks if the file has a Byte Order Mark (BOM), which is a special sequence of bytes that indicates the encoding of a text file, typically UTF-8 or another common encoding. The function returns true if the BOM is present in the file, and false otherwise. It is used to determine if the file should be treated as UTF-8 encoded, ensuring proper reading and writing of the data within the file.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### SetBOM
- **Intent:** The 'SetBOM' function sets the Byte Order Mark (BOM) in a file, which helps identify the encoding type of the text. It takes a boolean parameter useBOM to determine whether to include the BOM or not. The function returns nothing and is used by other files in order to handle different encodings properly.
- **Parameters:** bool useBOM
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### RootElement
- **Intent:** The RootElement function returns a pointer to the first child element in an XML document, potentially useful for accessing the top-level data structure.
- **Parameters:** None
- **Returns:** XMLElement*
- **Calls:** FirstChildElement
- **Variables:** None

#### RootElement
- **Intent:** The RootElement function returns a pointer to the first child element in an XML document, potentially useful for accessing the top-level data structure.
- **Parameters:** None
- **Returns:** XMLElement*
- **Calls:** FirstChildElement
- **Variables:** None

#### Error
- **Intent:** The Error function is responsible for handling errors in large codebases, typically involving checking for issues that prevent the program from functioning correctly. It returns a boolean value indicating whether an error occurred or not. This function is part of a library that helps maintain code quality and robustness, making it available to other modules or files that need to use these functions to ensure their proper execution.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### ErrorID
- **Intent:** The ErrorID function returns an error code indicating the type of XML parsing error that occurred, which can be large in size and requires proper documentation to understand its usage. It is marked as partially documented, suggesting it might have missing or incomplete information about how to use or interpret the returned error codes.
- **Parameters:** None
- **Returns:** XMLError
- **Calls:** None
- **Variables:** None

#### PrintError
- **Intent:** PrintError is a function that prints error messages, usually returned from API calls or functions in C programs. It's designed to be part of a larger codebase and is not fully documented, making it difficult for developers to understand its functionality directly from the source code alone.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### override
- **Intent:** The override keyword in C is used to indicate that a function declaration overrides a virtual function from a base class. It helps ensure that the function call matches the one expected by the base class, preventing compile-time errors related to method signatures mismatching.
- **Parameters:** None
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### DepthTracker
- **Intent:** The DepthTracker function is used to manage the depth of recursive calls in a codebase. It returns a class object that encapsulates information about the current recursion level and provides methods for pushing and popping these levels, thus tracking the call stack during execution. The file size of this function is substantial due to its complexity, with a mixture of partially documented and poorly structured code. The DepthTracker mechanism employs direct recursion to track the depth, making it an essential tool for debugging and analyzing recursive algorithms in software development.
- **Parameters:** None
- **Returns:** class
- **Calls:** DepthTracker, PushDepth, PopDepth
- **Variables:** None

#### TINYXML2_LIB
- **Intent:** **Error Handling**:.
- **Parameters:** None
- **Returns:** class
- **Calls:** StrPair, CollapseWhitespace, LastChildElement, GetDocument, FirstChildElement, _node
- **Variables:** FirstChildElement, name

#### _node
- **Intent:** The _node function is a part of a large codebase, which includes several modules. This particular function takes a reference to a variable named _node, possibly an instance of a class or structure, and then returns nothing. The function's primary purpose appears to be updating the value of _node based on some input provided elsewhere in the program.
- **Parameters:** &, node
- **Returns:** explicit
- **Calls:** None
- **Variables:** None

#### _node
- **Intent:** The _node function is a part of a large codebase, which includes several modules. This particular function takes a reference to a variable named _node, possibly an instance of a class or structure, and then returns nothing. The function's primary purpose appears to be updating the value of _node based on some input provided elsewhere in the program.
- **Parameters:** ref._node
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### FirstChild
- **Intent:** The FirstChild function returns a handle to the first child of an XML element. It traverses the XML tree in a depth-first manner and provides access to the immediate children of the current node. This function is particularly useful for processing XML data by iterating over all elements within a given parent node.
- **Parameters:** None
- **Returns:** XMLHandle
- **Calls:** FirstChild, XMLConstHandle
- **Variables:** None

#### LastChild
- **Intent:** The LastChild function returns a handle to the last child element of an XML node in C.
- **Parameters:** None
- **Returns:** XMLHandle
- **Calls:** LastChild, XMLConstHandle
- **Variables:** None

#### PreviousSibling
- **Intent:** The PreviousSibling function in C returns a handle to the previous sibling of the current element within an XML tree structure, which is defined by its type. This handle can then be used to navigate through the XML nodes to access or manipulate them as needed.
- **Parameters:** None
- **Returns:** XMLHandle
- **Calls:** PreviousSibling, XMLConstHandle
- **Variables:** None

#### NextSibling
- **Intent:** The NextSibling function returns the next sibling of an XML node, allowing you to traverse the document structure in a depth-first manner.
- **Parameters:** None
- **Returns:** XMLHandle
- **Calls:** NextSibling, XMLConstHandle
- **Variables:** None

#### ToNode
- **Intent:** The ToNode function is a part of the XML parsing library and creates an XML node from a given string. It returns a pointer to the created XML node, which can be used for further processing in an XML document. The function is large in size, with some code being partially documented, indicating it may have been developed over time and is not well-documented or utilized in the library.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** None
- **Variables:** None

#### ToElement
- **Intent:** The ToElement function converts a given XML tree into an equivalent C++ representation using the XML::LibXML library. It returns a pointer to the new element, which is created by recursively traversing through the original XML tree structure and converting each node into its corresponding C++ element. The function is designed to handle complex XML structures and convert them into a form that can be easily manipulated or analyzed in C++.
- **Parameters:** None
- **Returns:** XMLElement*
- **Calls:** ToElement
- **Variables:** None

#### ToText
- **Intent:** The ToText function converts a data structure into an XML text representation. It is part of a larger system for handling and transforming structured data into a format suitable for electronic exchange or storage. The function returns a pointer to the generated XML text string, which can be used further in applications that require specific XML structures.
- **Parameters:** None
- **Returns:** XMLText*
- **Calls:** ToText
- **Variables:** None

#### ToUnknown
- **Intent:** The ToUnknown function returns a pointer to an XML unknown object. It is called from other functions and has a large file size, partially documented code style, and uses direct recursion.
- **Parameters:** None
- **Returns:** XMLUnknown*
- **Calls:** ToUnknown
- **Variables:** None

#### ToDeclaration
- **Intent:** The ToDeclaration function is used to create an XML declaration structure, which includes version and encoding information, required by XML documents. It returns a pointer to this structure and requires knowledge of the internal workings of the XML parser it uses. This function is part of a larger XML handling library and involves direct recursion due to its recursive nature in creating nested elements and attributes.
- **Parameters:** None
- **Returns:** XMLDeclaration*
- **Calls:** ToDeclaration
- **Variables:** None

#### XMLConstHandle
- **Intent:** XMLConstHandle is a C class that provides access to the first child element of an XML document without modifying it. It includes methods for retrieving the name of the element, which is crucial for parsing and processing XML data efficiently. The class uses a direct recursive mechanism to navigate through the XML structure, making it easy to handle complex XML documents without altering their content.
- **Parameters:** None
- **Returns:** class
- **Calls:** XMLConstHandle, FirstChildElement
- **Variables:** FirstChildElement, name

#### _node
- **Intent:** The _node function is a part of a large codebase, which includes several modules. This particular function takes a reference to a variable named _node, possibly an instance of a class or structure, and then returns nothing. The function's primary purpose appears to be updating the value of _node based on some input provided elsewhere in the program.
- **Parameters:** node
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### _node
- **Intent:** The _node function is a part of a large codebase, which includes several modules. This particular function takes a reference to a variable named _node, possibly an instance of a class or structure, and then returns nothing. The function's primary purpose appears to be updating the value of _node based on some input provided elsewhere in the program.
- **Parameters:** &, node
- **Returns:** explicit
- **Calls:** None
- **Variables:** None

#### _node
- **Intent:** The _node function is a part of a large codebase, which includes several modules. This particular function takes a reference to a variable named _node, possibly an instance of a class or structure, and then returns nothing. The function's primary purpose appears to be updating the value of _node based on some input provided elsewhere in the program.
- **Parameters:** ref._node
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### FirstChild
- **Intent:** The FirstChild function returns a handle to the first child of an XML element. It traverses the XML tree in a depth-first manner and provides access to the immediate children of the current node. This function is particularly useful for processing XML data by iterating over all elements within a given parent node.
- **Parameters:** None
- **Returns:** XMLConstHandle
- **Calls:** FirstChild, XMLConstHandle
- **Variables:** None

#### LastChild
- **Intent:** The LastChild function returns a handle to the last child element of an XML node in C.
- **Parameters:** None
- **Returns:** XMLConstHandle
- **Calls:** LastChild, XMLConstHandle
- **Variables:** None

#### PreviousSibling
- **Intent:** The PreviousSibling function in C returns a handle to the previous sibling of the current element within an XML tree structure, which is defined by its type. This handle can then be used to navigate through the XML nodes to access or manipulate them as needed.
- **Parameters:** None
- **Returns:** XMLConstHandle
- **Calls:** PreviousSibling, XMLConstHandle
- **Variables:** None

#### NextSibling
- **Intent:** The NextSibling function returns the next sibling of an XML node, allowing you to traverse the document structure in a depth-first manner.
- **Parameters:** None
- **Returns:** XMLConstHandle
- **Calls:** NextSibling, XMLConstHandle
- **Variables:** None

#### ToNode
- **Intent:** The ToNode function is a part of the XML parsing library and creates an XML node from a given string. It returns a pointer to the created XML node, which can be used for further processing in an XML document. The function is large in size, with some code being partially documented, indicating it may have been developed over time and is not well-documented or utilized in the library.
- **Parameters:** None
- **Returns:** XMLNode*
- **Calls:** None
- **Variables:** None

#### ToElement
- **Intent:** The ToElement function converts a given XML tree into an equivalent C++ representation using the XML::LibXML library. It returns a pointer to the new element, which is created by recursively traversing through the original XML tree structure and converting each node into its corresponding C++ element. The function is designed to handle complex XML structures and convert them into a form that can be easily manipulated or analyzed in C++.
- **Parameters:** None
- **Returns:** XMLElement*
- **Calls:** ToElement
- **Variables:** None

#### ToText
- **Intent:** The ToText function converts a data structure into an XML text representation. It is part of a larger system for handling and transforming structured data into a format suitable for electronic exchange or storage. The function returns a pointer to the generated XML text string, which can be used further in applications that require specific XML structures.
- **Parameters:** None
- **Returns:** XMLText*
- **Calls:** ToText
- **Variables:** None

#### ToUnknown
- **Intent:** The ToUnknown function returns a pointer to an XML unknown object. It is called from other functions and has a large file size, partially documented code style, and uses direct recursion.
- **Parameters:** None
- **Returns:** XMLUnknown*
- **Calls:** ToUnknown
- **Variables:** None

#### ToDeclaration
- **Intent:** The ToDeclaration function is used to create an XML declaration structure, which includes version and encoding information, required by XML documents. It returns a pointer to this structure and requires knowledge of the internal workings of the XML parser it uses. This function is part of a larger XML handling library and involves direct recursion due to its recursive nature in creating nested elements and attributes.
- **Parameters:** None
- **Returns:** XMLDeclaration*
- **Calls:** ToDeclaration
- **Variables:** None

#### XMLPrinter
- **Intent:** The XMLPrinter function is designed to convert data structures or information into a structured XML format, which can be useful for storing, transporting, or exchanging data over networks.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### override
- **Intent:** The override keyword in C is used to indicate that a function declaration overrides a virtual function from a base class. It helps ensure that the function call matches the one expected by the base class, preventing compile-time errors related to method signatures mismatching.
- **Parameters:** None
- **Returns:** virtual
- **Calls:** None
- **Variables:** None

#### CStr
- **Intent:** CStr is a function in the C programming language that converts a given string to a character array (char*). It's designed for handling strings more effectively and efficiently compared to using strcpy. The CStr function takes a pointer to a null-terminated character array as input and returns a new pointer pointing to a dynamically allocated string with the same characters. This is useful in situations where you need to pass a string to a function that expects a char*, ensuring that the string does not occupy memory unnecessarily.
- **Parameters:** None
- **Returns:** char*
- **Calls:** Mem
- **Variables:** None

#### CStrSize
- **Intent:** The CStrSize function returns the size of a C-style string in bytes.
- **Parameters:** None
- **Returns:** size_t
- **Calls:** Size
- **Variables:** None

#### CompactMode
- **Intent:** The 'CompactMode' function is a C function that takes a pointer to an XML element and a reference to a variable, and returns a boolean indicating whether the compact mode option was successfully set on the XML element. The function modifies the XML element in-place, changing its attributes or content based on the provided parameters.
- **Parameters:** const XMLElement, &
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### Write
- **Intent:** The Write function takes a string of characters and writes it to the output stream, typically over a network or to a file. It is part of a higher-level API that allows developers to easily handle text data. The function uses direct recursion to process the input string in chunks, which optimizes performance by breaking down large strings into manageable segments.
- **Parameters:** const char* data
- **Returns:** void
- **Calls:** Write
- **Variables:** None

## Internal Call Relationships
- `tinyxml2 -> PreviousSiblingElement`
- `TINYXML2_LIB -> StrPair`
- `TINYXML2_LIB -> CollapseWhitespace`
- `TINYXML2_LIB -> LastChildElement`
- `TINYXML2_LIB -> GetDocument`
- `TINYXML2_LIB -> FirstChildElement`
- `TINYXML2_LIB -> _node`
- `Set -> Reset`
- `SetInternedStr -> Reset`
- `Clear -> Empty`
- `Clear -> Pop`
- `Push -> EnsureCapacity`
- `PushArr -> EnsureCapacity`
- `MemPool -> MemPool`
- `MemPool -> Clear`
- `Alloc -> Push`
- `Trace -> Size`
- `SkipWhiteSpace -> IsWhiteSpace`
- `SkipWhiteSpace -> SkipWhiteSpace`
- `IsWhiteSpace -> IsUTF8Continuation`
- `IsNameChar -> IsNameStartChar`
- `IsPrefixHex -> SkipWhiteSpace`
- `ToElement -> ToElement`
- `ToText -> ToText`
- `ToDeclaration -> ToDeclaration`
- `ToUnknown -> ToUnknown`
- `FirstChild -> FirstChild`
- `FirstChild -> XMLConstHandle`
- `LastChild -> LastChild`
- `LastChild -> XMLConstHandle`
- `PreviousSibling -> PreviousSibling`
- `PreviousSibling -> XMLConstHandle`
- `NextSibling -> NextSibling`
- `NextSibling -> XMLConstHandle`
- `LinkEndChild -> InsertEndChild`
- `XMLAttribute -> Name`
- `XMLAttribute -> XMLAttribute`
- `XMLAttribute -> Value`
- `XMLAttribute -> SetValue`
- `XMLAttribute -> ParseDeep`
- `XMLAttribute -> XMLElement`
- `IntValue -> QueryIntValue`
- `Int64Value -> QueryInt64Value`
- `Unsigned64Value -> QueryUnsigned64Value`
- `UnsignedValue -> QueryUnsignedValue`
- `BoolValue -> QueryBoolValue`
- `DoubleValue -> QueryDoubleValue`
- `FloatValue -> QueryFloatValue`
- `QueryIntAttribute -> FindAttribute`
- `QueryIntAttribute -> QueryIntValue`
- `QueryUnsignedAttribute -> FindAttribute`
- `QueryUnsignedAttribute -> QueryUnsignedValue`
- `QueryInt64Attribute -> FindAttribute`
- `QueryInt64Attribute -> QueryInt64Value`
- `QueryUnsigned64Attribute -> FindAttribute`
- `QueryUnsigned64Attribute -> QueryUnsigned64Value`
- `QueryBoolAttribute -> FindAttribute`
- `QueryBoolAttribute -> QueryBoolValue`
- `QueryDoubleAttribute -> FindAttribute`
- `QueryDoubleAttribute -> QueryDoubleValue`
- `QueryFloatAttribute -> FindAttribute`
- `QueryFloatAttribute -> QueryFloatValue`
- `QueryStringAttribute -> FindAttribute`
- `QueryStringAttribute -> Value`
- `QueryAttribute -> QueryIntAttribute`
- `QueryAttribute -> QueryUnsignedAttribute`
- `QueryAttribute -> QueryInt64Attribute`
- `QueryAttribute -> QueryUnsigned64Attribute`
- `QueryAttribute -> QueryBoolAttribute`
- `QueryAttribute -> QueryDoubleAttribute`
- `QueryAttribute -> QueryFloatAttribute`
- `QueryAttribute -> QueryStringAttribute`
- `SetAttribute -> FindOrCreateAttribute`
- `SetAttribute -> SetAttribute`
- `RootElement -> FirstChildElement`
- `DepthTracker -> DepthTracker`
- `DepthTracker -> PushDepth`
- `DepthTracker -> PopDepth`
- `XMLConstHandle -> XMLConstHandle`
- `XMLConstHandle -> FirstChildElement`
- `CStr -> Mem`
- `CStrSize -> Size`
- `Write -> Write`
- `NextSiblingElement`
- `XMLText`
- `XMLNode`
- `ToComment`
- `XMLComment`
- `ToDeclaration`
- `XMLDeclaration`
- `ToUnknown`
- `XMLUnknown`
- `XMLDocument`
- `ItemSize`
- `new`
- `Alloc`
- `Push`
- `LastChildElement`
- `PreviousSiblingElement`
- `XMLConstHandle`
- `XMLPrinter`
- `Clear`
- `PrepareForNewNode`

## Entry Points
> These functions are never called from anywhere in the project.

- `tinyxml2`
- `TINYXML2_LIB`
- `LinkEndChild`
- `FloatValue`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `PopArr` — never called
- `const` — never called
- `Capacity` — never called
- `override` — never called
- `ToNode` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `PeekTop`
- `SwapRemove`
- `CurrentAllocs`
- `SetTracked`
- `Untracked`
- `VisitEnter`
- `VisitExit`
- `Visit`
- `StringEqual`
- `ToDocument`
- `GetLineNum`
- `Parent`
- `NoChildren`
- `SetUserData`
- `GetUserData`
- `SetCData`
- `CData`
- `Next`
- `FirstAttribute`
- `ClosingType`
- `ProcessEntities`
- `WhitespaceMode`
- `HasBOM`
- `SetBOM`
- `Error`
- `ErrorID`
- `PrintError`
- `CompactMode`
- `Set`
- `SetInternedStr`
- `PushArr`
- `Trace`
- `IsNameChar`
- `IsPrefixHex`
- `IntValue`
- `Int64Value`
- `Unsigned64Value`
- `UnsignedValue`
- `BoolValue`
- `DoubleValue`
- `QueryAttribute`
- `RootElement`
- `CStr`
- `CStrSize`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `FindAttribute` — called by 8 function(s)
- `XMLConstHandle` — called by 6 function(s)
- `FirstChildElement` — called by 3 function(s)
- `PreviousSiblingElement` — called by 2 function(s)
- `LastChildElement` — called by 2 function(s)

## Recursive Functions
> These functions call themselves directly.

- `MemPool` — calls itself directly
- `SkipWhiteSpace` — calls itself directly
- `ToElement` — calls itself directly
- `ToText` — calls itself directly
- `ToDeclaration` — calls itself directly
- `ToUnknown` — calls itself directly
- `FirstChild` — calls itself directly
- `LastChild` — calls itself directly
- `PreviousSibling` — calls itself directly
- `NextSibling` — calls itself directly
- `XMLAttribute` — calls itself directly
- `SetAttribute` — calls itself directly
- `DepthTracker` — calls itself directly
- `XMLConstHandle` — calls itself directly
- `Write` — calls itself directly

## Longest Execution Path
- `IsPrefixHex → SkipWhiteSpace → IsWhiteSpace → IsUTF8Continuation`

