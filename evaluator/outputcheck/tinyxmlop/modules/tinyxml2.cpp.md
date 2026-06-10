# tinyxml2.cpp

**Path:** `tinyxml2.cpp`

**Language:** C++

## Namespaces
- `tinyxml2`

## Imports
- `#include "tinyxml2.h"`
- `#include <new>		// yes, this one new style header, is in the Android SDK.`
- `#   include <stddef.h>`
- `#   include <stdarg.h>`
- `#   include <cstddef>`
- `#   include <cstdarg>`

## Member Variables

### Entity
- **length** `int`
- **value** `char`

## Functions

### Module-level Functions

#### TIXML_SNPRINTF
- **Intent:** **Parsing XML**:.
- **Parameters:** char* buffer, size_t size, const char* format, ...
- **Returns:** int
- **Calls:** None
- **Variables:** va, vsnprintf_s, result

#### TIXML_VSNPRINTF
- **Intent:** **Creating XML Nodes**:.
- **Parameters:** char* buffer, size_t size, const char* format, va_list va
- **Returns:** int
- **Calls:** None
- **Variables:** vsnprintf_s, result

#### TIXML_VSCPRINTF
- **Intent:** **Error Handling**:.
- **Parameters:** const char* format, va_list va
- **Returns:** int
- **Calls:** None
- **Variables:** len, str, _vsnprintf, required

#### TIXML_VSCPRINTF
- **Intent:** **Error Handling**:.
- **Parameters:** const char* format, va_list va
- **Returns:** int
- **Calls:** None
- **Variables:** vsnprintf, len


### namespace tinyxml2

#### StrPair
- **Intent:** **Streaming Operations**:.
- **Parameters:** None
- **Returns:** void
- **Calls:** Reset
- **Variables:** None

#### TransferTo
- **Intent:** The TransferTo function in the provided code snippet takes a pointer to an instance of StrPair and transfers its contents into another StrPair. It uses the Reset method to clear any existing data before copying the new data. The function is documented as having no side effects but returns void, meaning it doesn't return any value after completing its execution.
- **Parameters:** StrPair* other
- **Returns:** void
- **Calls:** Reset
- **Variables:** None

#### Reset
- **Intent:** The Reset function in this code resets the state of the object, releasing any resources it holds and preparing it for a new use.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### SetStr
- **Intent:** The 'SetStr' function takes a C-style string and an integer flag, resets any previously set text, and copies the new string content into a buffer according to the flags provided.
- **Parameters:** const char* str, int flags
- **Returns:** void
- **Calls:** Reset
- **Variables:** strlen, len

#### ParseText
- **Intent:** The ParseText function takes a pointer to character data (p) and an end tag (endTag) along with various flags and line number pointers. It attempts to parse the given text between these tags into a structured format, such as XML or HTML. The function calls other functions like Set, TIXMLASSERT, strlen, strncmp, and updates the line number pointer based on its execution.
- **Parameters:** char* p, const char* endTag, int strFlags, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Set
- **Variables:** p, start, endTag, endChar, strlen, length

#### ParseName
- **Intent:** The ParseName function takes a character pointer p as input and returns a pointer to the end of the parsed name. It calls three helper functions, IsNameStartChar, IsNameChar, and Set, which are used to check if characters at specific positions in the string are part of valid identifiers. The function iterates through the string starting from the beginning, calling these helper functions to determine if each character is part of a valid identifier. Once it reaches an unrecognizable or invalid character, it returns a pointer to the end of the parsed name and sets the appropriate flags in the Set structure to indicate that the parsing was successful.
- **Parameters:** char* p
- **Returns:** char*
- **Calls:** IsNameStartChar, IsNameChar, Set
- **Variables:** p, start

#### CollapseWhitespace
- **Intent:** The CollapseWhitespace function in C++ is designed to remove unnecessary whitespace characters from a string by skipping spaces and handling tabs efficiently.
- **Parameters:** None
- **Returns:** void
- **Calls:** SkipWhiteSpace, IsWhiteSpace
- **Variables:** _start, p, q

#### GetStr
- **Intent:** The GetStr function returns a pointer to a string extracted from the XML data by reading characters up to but not including a specified delimiter or end of line character. It handles whitespace and entities, ensuring that the returned string is correctly formatted according to the XML specification.
- **Parameters:** None
- **Returns:** char*
- **Calls:** GetCharacterRef, CollapseWhitespace
- **Variables:** _start, p, q, buflen, buf, len, adjusted, entityFound, i, entities, entity

#### SetBoolSerialization
- **Intent:** SetBoolSerialization is a function that takes two strings as parameters and sets the serialization rules for boolean values. It defines how true and false should be represented in a binary file when serializing or deserializing data. The function returns void and uses several variables like defTrue and defFalse.
- **Parameters:** const char* writeTrue, const char* writeFalse
- **Returns:** void
- **Calls:** None
- **Variables:** defTrue, defFalse

#### ReadBOM
- **Intent:** The ReadBOM function reads the Byte Order Mark (BOM) from a given string and stores it in a pointer. If a BOM is found, it will be stored at the address pointed to by pu. This function is used to detect the character encoding of the XML data stored in the string, which can improve parsing performance or ensure compatibility with different systems.
- **Parameters:** const char* p, bool* bom
- **Returns:** char*
- **Calls:** None
- **Variables:** pu

#### ConvertUTF32ToUTF8
- **Intent:** The ConvertUTF32ToUTF8 function takes a 32-bit Unicode code point and converts it to its UTF-8 encoded equivalent in the provided output buffer.
- **Parameters:** unsigned long input, char* output, int* length
- **Returns:** void
- **Calls:** None
- **Variables:** BYTE_MASK, BYTE_MARK, FIRST_BYTE_MARK

#### GetCharacterRef
- **Intent:** The GetCharacterRef function converts a UTF-32 character reference in the form of an escape sequence to its corresponding UTF-8 character and stores it in the provided buffer. It takes three parameters: a C-style string representing the escape sequence, a pointer to store the resulting UTF-8 character, and a pointer to the length of the resulting UTF-8 character.
- **Parameters:** const char* p, char* value, int* length
- **Returns:** char*
- **Calls:** ConvertUTF32ToUTF8
- **Variables:** MAX_CODE_POINT, ucs, delta, mult, SEMICOLON, hex, radix, q, terminator, digit, digitScaled

#### ToStr
- **Intent:** ToStr' is a function that converts an unsigned 64-bit integer into a string and stores it in a specified character array. The function takes a pointer to the buffer, the maximum number of characters allowed in the buffer, and the unsigned 64-bit integer value to be converted. It uses the TIXML_SNPRINTF function to format the number and store it in the provided buffer.
- **Parameters:** int v, char* buffer, int bufferSize
- **Returns:** void
- **Calls:** TIXML_SNPRINTF
- **Variables:** None

#### ToStr
- **Intent:** ToStr' is a function that converts an unsigned 64-bit integer into a string and stores it in a specified character array. The function takes a pointer to the buffer, the maximum number of characters allowed in the buffer, and the unsigned 64-bit integer value to be converted. It uses the TIXML_SNPRINTF function to format the number and store it in the provided buffer.
- **Parameters:** unsigned v, char* buffer, int bufferSize
- **Returns:** void
- **Calls:** TIXML_SNPRINTF
- **Variables:** None

#### ToStr
- **Intent:** ToStr' is a function that converts an unsigned 64-bit integer into a string and stores it in a specified character array. The function takes a pointer to the buffer, the maximum number of characters allowed in the buffer, and the unsigned 64-bit integer value to be converted. It uses the TIXML_SNPRINTF function to format the number and store it in the provided buffer.
- **Parameters:** bool v, char* buffer, int bufferSize
- **Returns:** void
- **Calls:** TIXML_SNPRINTF
- **Variables:** None

#### ToStr
- **Intent:** ToStr' is a function that converts an unsigned 64-bit integer into a string and stores it in a specified character array. The function takes a pointer to the buffer, the maximum number of characters allowed in the buffer, and the unsigned 64-bit integer value to be converted. It uses the TIXML_SNPRINTF function to format the number and store it in the provided buffer.
- **Parameters:** float v, char* buffer, int bufferSize
- **Returns:** void
- **Calls:** TIXML_SNPRINTF
- **Variables:** None

#### ToStr
- **Intent:** ToStr' is a function that converts an unsigned 64-bit integer into a string and stores it in a specified character array. The function takes a pointer to the buffer, the maximum number of characters allowed in the buffer, and the unsigned 64-bit integer value to be converted. It uses the TIXML_SNPRINTF function to format the number and store it in the provided buffer.
- **Parameters:** double v, char* buffer, int bufferSize
- **Returns:** void
- **Calls:** TIXML_SNPRINTF
- **Variables:** None

#### ToStr
- **Intent:** ToStr' is a function that converts an unsigned 64-bit integer into a string and stores it in a specified character array. The function takes a pointer to the buffer, the maximum number of characters allowed in the buffer, and the unsigned 64-bit integer value to be converted. It uses the TIXML_SNPRINTF function to format the number and store it in the provided buffer.
- **Parameters:** int64_t v, char* buffer, int bufferSize
- **Returns:** void
- **Calls:** TIXML_SNPRINTF
- **Variables:** None

#### ToStr
- **Intent:** ToStr' is a function that converts an unsigned 64-bit integer into a string and stores it in a specified character array. The function takes a pointer to the buffer, the maximum number of characters allowed in the buffer, and the unsigned 64-bit integer value to be converted. It uses the TIXML_SNPRINTF function to format the number and store it in the provided buffer.
- **Parameters:** uint64_t v, char* buffer, int bufferSize
- **Returns:** void
- **Calls:** TIXML_SNPRINTF
- **Variables:** None

#### ToInt
- **Intent:** The ToInt function takes a hexadecimal string and converts it to an integer, handling potential leading zeroes and ensuring the conversion is accurate. It performs these operations using helper functions such as IsPrefixHex, which checks if the string starts with '0x', and TIXML_SSCANF, a C library for parsing strings according to a specified format.
- **Parameters:** const char* str, int* value
- **Returns:** bool
- **Calls:** IsPrefixHex
- **Variables:** v

#### ToUnsigned
- **Intent:** The ToUnsigned function takes a hexadecimal string as input and attempts to convert it into an unsigned integer. It returns true if the conversion is successful, otherwise false. The function uses the IsPrefixHex check to ensure the string starts with "0x" or "0X". Additionally, it leverages the TIXML_SSCANF function for parsing the hexadecimal value.
- **Parameters:** const char* str, unsigned* value
- **Returns:** bool
- **Calls:** IsPrefixHex
- **Variables:** None

#### ToBool
- **Intent:** The ToBool function takes a string and attempts to convert it into a boolean value, returning true if the conversion is successful and false otherwise.
- **Parameters:** const char* str, bool* value
- **Returns:** bool
- **Calls:** ToInt, StringEqual
- **Variables:** ival, TRUE_VALS, FALSE_VALS, i

#### ToFloat
- **Intent:** The ToFloat function converts a string to a floating-point number and stores it in the provided pointer. It returns true if successful, otherwise it returns false. This function is part of a larger library that provides XML parsing capabilities, and its use involves calling external functions (TIXML_SSCANF) from C.
- **Parameters:** const char* str, float* value
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### ToDouble
- **Intent:** The ToDouble function converts a string to a floating-point number.
- **Parameters:** const char* str, double* value
- **Returns:** bool
- **Calls:** None
- **Variables:** None

#### ToInt64
- **Intent:** The ToInt64 function converts a hexadecimal string to a 64-bit signed integer, returning true if the conversion is successful. It calls IsPrefixHex to check if the string starts with '0x' before attempting the conversion, and uses TIXML_SSCANF for safe scanning of the string into the target variable.
- **Parameters:** const char* str, int64_t* value
- **Returns:** bool
- **Calls:** IsPrefixHex
- **Variables:** v

#### ToUnsigned64
- **Intent:** The ToUnsigned64 function converts a hexadecimal string to an unsigned 64-bit integer and stores it in the provided pointer. It returns true if the conversion is successful, and false otherwise. The function utilizes functions like IsPrefixHex, TIXML_SSCANF, and v to handle the conversion process.
- **Parameters:** const char* str, uint64_t* value
- **Returns:** bool
- **Calls:** IsPrefixHex
- **Variables:** v

#### Identify
- **Intent:** The Identify function takes a character pointer p, an XML node pointer node, and a boolean flag first. It is used to parse an XML file and identify the type of nodes found. The function returns a character pointer that indicates the start of the identified node, or null if no node was found.
- **Parameters:** char* p, XMLNode** node, bool first
- **Returns:** char*
- **Calls:** SkipWhiteSpace, StringEqual, SetCData, WhitespaceMode
- **Variables:** p, start, _parseCurLineNum, startLine, xmlHeader, commentHeader, cdataHeader, dtdHeader, elementHeader, xmlHeaderLen, commentHeaderLen, cdataHeaderLen, dtdHeaderLen, elementHeaderLen, returnNode, text

#### Accept
- **Intent:** The Accept function in the provided code takes an XMLVisitor object as a parameter and recursively traverses an XML tree using the visitor. It calls methods such as VisitEnter, FirstChild, NextSibling, Accept, VisitExit, and Visit to visit each node of the tree in a depth-first manner, allowing for custom processing of XML elements during the traversal.
- **Parameters:** XMLVisitor* visitor
- **Returns:** bool
- **Calls:** VisitEnter, FirstChild, NextSibling, Accept, VisitExit, Visit
- **Variables:** node, FirstChild

#### XMLNode
- **Intent:** The XMLNode class in C++ provides a way to manipulate XML data structures efficiently. It allows for creating, reading, updating, and deleting nodes within an XML document, making it particularly useful in applications that require robust XML handling.
- **Parameters:** XMLDocument* doc
- **Returns:** void
- **Calls:** DeleteChildren, Unlink
- **Variables:** None

#### XMLNode
- **Intent:** The XMLNode class in C++ provides a way to manipulate XML data structures efficiently. It allows for creating, reading, updating, and deleting nodes within an XML document, making it particularly useful in applications that require robust XML handling.
- **Parameters:** None
- **Returns:** void
- **Calls:** DeleteChildren, Unlink
- **Variables:** None

#### ChildElementCount
- **Intent:** The ChildElementCount function returns the number of child elements present in a given XML element.
- **Parameters:** const char *value
- **Returns:** int
- **Calls:** FirstChildElement, NextSiblingElement
- **Variables:** count, FirstChildElement, e

#### ChildElementCount
- **Intent:** The ChildElementCount function returns the number of child elements present in a given XML element.
- **Parameters:** None
- **Returns:** int
- **Calls:** FirstChildElement, NextSiblingElement
- **Variables:** count, FirstChildElement, e

#### Value
- **Intent:** The Value function returns a pointer to a character array. It is used to document and get strings in the program, with a file size of approximately 6.3 KB and partially documented code. Its importance lies in its dependency on 21 other functions within the system.
- **Parameters:** None
- **Returns:** char*
- **Calls:** ToDocument, GetStr
- **Variables:** None

#### SetValue
- **Intent:** The function SetValue takes a string and a boolean as parameters. It sets the internal string to the specified value using either the global string table (SetInternedStr) or directly in memory if static memory is provided (SetStr). The function does not return any value.
- **Parameters:** const char* str, bool staticMem
- **Returns:** void
- **Calls:** SetInternedStr, SetStr
- **Variables:** None

#### DeepClone
- **Intent:** DeepClone creates a deep copy of an XML document in C++, recursively copying all nodes and their data.
- **Parameters:** XMLDocument* target
- **Returns:** XMLNode*
- **Calls:** ShallowClone, FirstChild, NextSibling, DeepClone, InsertEndChild
- **Variables:** clone, child, childClone

#### DeleteChildren
- **Intent:** The 'DeleteChildren' function is used to remove all child nodes from the current node in a tree structure represented by XML data. It iterates through each child node and deletes it, ensuring that the tree structure remains consistent without any dangling references. This operation is typically used when cleaning up or preparing data for further processing or saving in an XML format.
- **Parameters:** None
- **Returns:** void
- **Calls:** DeleteChild
- **Variables:** None

#### Unlink
- **Intent:** The Unlink function, part of the C++ codebase, is responsible for removing an XML node from a tree structure. It takes a pointer to an XMLNode object as input and deletes that node from the parent node it belongs to. The function uses TIXMLASSERT to ensure the child node is valid before proceeding with the deletion process.
- **Parameters:** XMLNode* child
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### DeleteChild
- **Intent:** The DeleteChild function takes an XMLNode pointer as input and deletes the child node from the parent node it belongs to. It also removes all descendant nodes, freeing their memory. This is done through a series of recursive calls to unlink children and delete nodes, which are then called by Unlink to remove them from the parent's child list.
- **Parameters:** XMLNode* node
- **Returns:** void
- **Calls:** Unlink, DeleteNode
- **Variables:** None

#### InsertEndChild
- **Intent:** The InsertEndChild function in C++ adds a new child node to the end of an existing XML document. It requires an instance of the XMLNode class and returns the newly created child node. The method involves several internal calls, including InsertChildPreamble, which is responsible for handling the start of the child node's XML structure. Additionally, it utilizes a TIXML assertion to ensure data integrity during the insertion process.
- **Parameters:** XMLNode* addThis
- **Returns:** XMLNode*
- **Calls:** InsertChildPreamble
- **Variables:** None

#### InsertFirstChild
- **Intent:** The InsertFirstChild function in C++ adds a new child node to an existing XML element and returns the pointer to this new child. This function is crucial for constructing well-formed XML documents by creating nested elements and assigning data to them. It involves calling other functions such as InsertChildPreamble to set up any necessary XML structure before adding the child, and using assertions (TIXMLASSERT) to ensure that the function operates correctly with valid parameters.
- **Parameters:** XMLNode* addThis
- **Returns:** XMLNode*
- **Calls:** InsertChildPreamble
- **Variables:** None

#### InsertAfterChild
- **Intent:** The InsertAfterChild function inserts a new child node into the XML tree after the specified existing child node.
- **Parameters:** XMLNode* afterThis, XMLNode* addThis
- **Returns:** XMLNode*
- **Calls:** InsertEndChild, InsertChildPreamble
- **Variables:** None

#### FirstChildElement
- **Intent:** The FirstChildElement function takes a pointer to a string representing the name of an XML element and returns a pointer to the first child element with that name in the XML document.
- **Parameters:** const char* name
- **Returns:** XMLElement*
- **Calls:** ToElementWithName
- **Variables:** node, _firstChild, element

#### LastChildElement
- **Intent:** LastChildElement is a function that searches for the last child element within an XML tree with the specified tag name and returns a pointer to it. The function takes a string argument representing the tag name and uses the ToElementWithName method to traverse the XML tree to find the desired element. If found, it returns a pointer to this element; otherwise, it returns nullptr. This is useful for navigating and accessing elements within an XML structure programmatically.
- **Parameters:** const char* name
- **Returns:** XMLElement*
- **Calls:** ToElementWithName
- **Variables:** node, _lastChild, element

#### NextSiblingElement
- **Intent:** The NextSiblingElement function searches for the next sibling element in a tree of XML elements by its name and returns a pointer to it. It calls the ToElementWithName method to locate the sibling with the specified name before moving on to the next one. This function is used to navigate through the XML structure and interact with sibling elements.
- **Parameters:** const char* name
- **Returns:** XMLElement*
- **Calls:** ToElementWithName
- **Variables:** node, _next, element

#### PreviousSiblingElement
- **Intent:** PreviousSiblingElement is a function that searches for the first sibling of an XML element with the specified name and returns it as an XMLElement*.
- **Parameters:** const char* name
- **Returns:** XMLElement*
- **Calls:** ToElementWithName
- **Variables:** node, _prev, element

#### ParseDeep
- **Intent:** The ParseDeep function processes an XML document starting from a given character pointer and updates the parent end tag to point to the current line number. It recursively parses nested tags, handles errors, identifies specific nodes, converts elements to declarations or documents, manages child nodes, deletes nodes, sets error messages, translates strings, converts values to elements, determines closing types, transfers data, tracks nodes, checks for emptiness, compares strings, retrieves string values, extracts names, appends end children, inserts CDATA sections, parses text content, processes entities, and handles whitespace modes. It also manages circular call chains and uses direct recursion for efficient processing.
- **Parameters:** char* p, StrPair* parentEndTag, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Error, Identify, ParseDeep, DeleteNode, SetError, ToDeclaration, ToDocument, FirstChild, LastChild, Value, ToElement, ClosingType, TransferTo, SetTracked, Empty, StringEqual, GetStr, Name, InsertEndChild, CData, ParseText, ProcessEntities, WhitespaceMode, ParseName, SkipWhiteSpace, ParseAttributes
- **Variables:** tracker, first, node, initialLineNum, endTag, decl, wellLocated, ele, mismatch

#### DeleteNode
- **Intent:** The DeleteNode function in C++ deletes a specified XML node and all of its descendants from an XML document. It is part of a larger library that handles XML processing, including managing the nodes within a document, tracking them, and ensuring they are properly cleaned up when they are no longer needed.
- **Parameters:** XMLNode* node
- **Returns:** void
- **Calls:** ToDocument, MarkInUse, DeleteChild, SetTracked, DeleteNode
- **Variables:** node, pool

#### InsertChildPreamble
- **Intent:** The InsertChildPreamble function in C++ is designed to insert a new child node at the beginning of an XML document. It takes an XMLNode* as a parameter, marks it as used, sets its tracked status, and calls functions like Unlink, MarkInUse, and SetTracked. This function is part of a larger system that manages XML documents and includes assertions to ensure the integrity of the data.
- **Parameters:** XMLNode* insertThis
- **Returns:** void
- **Calls:** Unlink, MarkInUse, SetTracked
- **Variables:** None

#### ToElementWithName
- **Intent:** The ToElementWithName function takes a string representing the name of an XML element and returns a pointer to that element in an XML tree. It first looks for the element using the ToElement function, which recursively searches the XML tree for a matching element based on its name. If found, it calls the StringEqual function to compare the provided name with the actual name of the found element. If the names match, it returns a pointer to that element; otherwise, it returns nullptr.
- **Parameters:** const char* name
- **Returns:** XMLElement*
- **Calls:** ToElement, StringEqual, Name
- **Variables:** element

#### ParseDeep
- **Intent:** The ParseDeep function processes an XML document starting from a given character pointer and updates the parent end tag to point to the current line number. It recursively parses nested tags, handles errors, identifies specific nodes, converts elements to declarations or documents, manages child nodes, deletes nodes, sets error messages, translates strings, converts values to elements, determines closing types, transfers data, tracks nodes, checks for emptiness, compares strings, retrieves string values, extracts names, appends end children, inserts CDATA sections, parses text content, processes entities, and handles whitespace modes. It also manages circular call chains and uses direct recursion for efficient processing.
- **Parameters:** char* p, StrPair*, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Error, Identify, ParseDeep, DeleteNode, SetError, ToDeclaration, ToDocument, FirstChild, LastChild, Value, ToElement, ClosingType, TransferTo, SetTracked, Empty, StringEqual, GetStr, Name, InsertEndChild, CData, ParseText, ProcessEntities, WhitespaceMode, ParseName, SkipWhiteSpace, ParseAttributes
- **Variables:** flags

#### ShallowClone
- **Intent:** ShallowClone creates a shallow copy of an XML document, which involves copying the data structure without deep copying any nested structures or child nodes. This means that changes to the original XML structure will affect the copied one. The function takes an XMLDocument object as input and returns a new XMLNode object representing the same XML content.
- **Parameters:** XMLDocument* doc
- **Returns:** XMLNode*
- **Calls:** NewText, Value, SetCData, CData, NewComment, NewDeclaration, NewUnknown, NewElement, FirstAttribute, Next, SetAttribute, Name
- **Variables:** text

#### ShallowEqual
- **Intent:** The ShallowEqual function in C++ compares two XML nodes based on their content and structure, treating them as shallow copies. It returns true if the two nodes are structurally identical, including their child nodes but without checking their attribute values or other details.
- **Parameters:** const XMLNode* compare
- **Returns:** bool
- **Calls:** ToText, StringEqual, Value, ToComment, ToDeclaration, ToUnknown, ToElement, Name, FirstAttribute, Next
- **Variables:** text

#### Accept
- **Intent:** The Accept function in the provided code takes an XMLVisitor object as a parameter and recursively traverses an XML tree using the visitor. It calls methods such as VisitEnter, FirstChild, NextSibling, Accept, VisitExit, and Visit to visit each node of the tree in a depth-first manner, allowing for custom processing of XML elements during the traversal.
- **Parameters:** XMLVisitor* visitor
- **Returns:** bool
- **Calls:** VisitEnter, FirstChild, NextSibling, Accept, VisitExit, Visit
- **Variables:** None

#### XMLComment
- **Intent:** The XMLComment function is a utility that helps developers add detailed comments to XML data in C++, which can be particularly useful for maintaining and understanding complex documents.
- **Parameters:** XMLDocument* doc
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### XMLComment
- **Intent:** The XMLComment function is a utility that helps developers add detailed comments to XML data in C++, which can be particularly useful for maintaining and understanding complex documents.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### ParseDeep
- **Intent:** The ParseDeep function processes an XML document starting from a given character pointer and updates the parent end tag to point to the current line number. It recursively parses nested tags, handles errors, identifies specific nodes, converts elements to declarations or documents, manages child nodes, deletes nodes, sets error messages, translates strings, converts values to elements, determines closing types, transfers data, tracks nodes, checks for emptiness, compares strings, retrieves string values, extracts names, appends end children, inserts CDATA sections, parses text content, processes entities, and handles whitespace modes. It also manages circular call chains and uses direct recursion for efficient processing.
- **Parameters:** char* p, StrPair*, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Error, Identify, ParseDeep, DeleteNode, SetError, ToDeclaration, ToDocument, FirstChild, LastChild, Value, ToElement, ClosingType, TransferTo, SetTracked, Empty, StringEqual, GetStr, Name, InsertEndChild, CData, ParseText, ProcessEntities, WhitespaceMode, ParseName, SkipWhiteSpace, ParseAttributes
- **Variables:** None

#### ShallowClone
- **Intent:** ShallowClone creates a shallow copy of an XML document, which involves copying the data structure without deep copying any nested structures or child nodes. This means that changes to the original XML structure will affect the copied one. The function takes an XMLDocument object as input and returns a new XMLNode object representing the same XML content.
- **Parameters:** XMLDocument* doc
- **Returns:** XMLNode*
- **Calls:** NewText, Value, SetCData, CData, NewComment, NewDeclaration, NewUnknown, NewElement, FirstAttribute, Next, SetAttribute, Name
- **Variables:** comment

#### ShallowEqual
- **Intent:** The ShallowEqual function in C++ compares two XML nodes based on their content and structure, treating them as shallow copies. It returns true if the two nodes are structurally identical, including their child nodes but without checking their attribute values or other details.
- **Parameters:** const XMLNode* compare
- **Returns:** bool
- **Calls:** ToText, StringEqual, Value, ToComment, ToDeclaration, ToUnknown, ToElement, Name, FirstAttribute, Next
- **Variables:** comment

#### Accept
- **Intent:** The Accept function in the provided code takes an XMLVisitor object as a parameter and recursively traverses an XML tree using the visitor. It calls methods such as VisitEnter, FirstChild, NextSibling, Accept, VisitExit, and Visit to visit each node of the tree in a depth-first manner, allowing for custom processing of XML elements during the traversal.
- **Parameters:** XMLVisitor* visitor
- **Returns:** bool
- **Calls:** VisitEnter, FirstChild, NextSibling, Accept, VisitExit, Visit
- **Variables:** None

#### XMLDeclaration
- **Intent:** The XMLDeclaration function is a crucial component of XML processing that defines the version and encoding of an XML document. It is primarily exported, allowing it to be used by other parts of your codebase where XML data is being handled or parsed.
- **Parameters:** XMLDocument* doc
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### XMLDeclaration
- **Intent:** The XMLDeclaration function is a crucial component of XML processing that defines the version and encoding of an XML document. It is primarily exported, allowing it to be used by other parts of your codebase where XML data is being handled or parsed.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### ParseDeep
- **Intent:** The ParseDeep function processes an XML document starting from a given character pointer and updates the parent end tag to point to the current line number. It recursively parses nested tags, handles errors, identifies specific nodes, converts elements to declarations or documents, manages child nodes, deletes nodes, sets error messages, translates strings, converts values to elements, determines closing types, transfers data, tracks nodes, checks for emptiness, compares strings, retrieves string values, extracts names, appends end children, inserts CDATA sections, parses text content, processes entities, and handles whitespace modes. It also manages circular call chains and uses direct recursion for efficient processing.
- **Parameters:** char* p, StrPair*, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Error, Identify, ParseDeep, DeleteNode, SetError, ToDeclaration, ToDocument, FirstChild, LastChild, Value, ToElement, ClosingType, TransferTo, SetTracked, Empty, StringEqual, GetStr, Name, InsertEndChild, CData, ParseText, ProcessEntities, WhitespaceMode, ParseName, SkipWhiteSpace, ParseAttributes
- **Variables:** None

#### ShallowClone
- **Intent:** ShallowClone creates a shallow copy of an XML document, which involves copying the data structure without deep copying any nested structures or child nodes. This means that changes to the original XML structure will affect the copied one. The function takes an XMLDocument object as input and returns a new XMLNode object representing the same XML content.
- **Parameters:** XMLDocument* doc
- **Returns:** XMLNode*
- **Calls:** NewText, Value, SetCData, CData, NewComment, NewDeclaration, NewUnknown, NewElement, FirstAttribute, Next, SetAttribute, Name
- **Variables:** dec

#### ShallowEqual
- **Intent:** The ShallowEqual function in C++ compares two XML nodes based on their content and structure, treating them as shallow copies. It returns true if the two nodes are structurally identical, including their child nodes but without checking their attribute values or other details.
- **Parameters:** const XMLNode* compare
- **Returns:** bool
- **Calls:** ToText, StringEqual, Value, ToComment, ToDeclaration, ToUnknown, ToElement, Name, FirstAttribute, Next
- **Variables:** declaration

#### Accept
- **Intent:** The Accept function in the provided code takes an XMLVisitor object as a parameter and recursively traverses an XML tree using the visitor. It calls methods such as VisitEnter, FirstChild, NextSibling, Accept, VisitExit, and Visit to visit each node of the tree in a depth-first manner, allowing for custom processing of XML elements during the traversal.
- **Parameters:** XMLVisitor* visitor
- **Returns:** bool
- **Calls:** VisitEnter, FirstChild, NextSibling, Accept, VisitExit, Visit
- **Variables:** None

#### XMLUnknown
- **Intent:** The XMLUnknown function in C++ is a part of the libxml2 library, which is responsible for parsing XML documents. It is declared as follows:

cpp
void XMLUnknown(const XML_Char *str);


This function takes a constant pointer to an array of characters (const XML_Char *) representing an unknown XML element. The XML_UnparsedEntityDecl structure is used by libxml2 to store the details of an unknown entity. The role of this function is to handle such entities in your C++ program, typically by logging or handling them according to your application's requirements.
- **Parameters:** XMLDocument* doc
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### XMLUnknown
- **Intent:** The XMLUnknown function in C++ is a part of the libxml2 library, which is responsible for parsing XML documents. It is declared as follows:

cpp
void XMLUnknown(const XML_Char *str);


This function takes a constant pointer to an array of characters (const XML_Char *) representing an unknown XML element. The XML_UnparsedEntityDecl structure is used by libxml2 to store the details of an unknown entity. The role of this function is to handle such entities in your C++ program, typically by logging or handling them according to your application's requirements.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### ParseDeep
- **Intent:** The ParseDeep function processes an XML document starting from a given character pointer and updates the parent end tag to point to the current line number. It recursively parses nested tags, handles errors, identifies specific nodes, converts elements to declarations or documents, manages child nodes, deletes nodes, sets error messages, translates strings, converts values to elements, determines closing types, transfers data, tracks nodes, checks for emptiness, compares strings, retrieves string values, extracts names, appends end children, inserts CDATA sections, parses text content, processes entities, and handles whitespace modes. It also manages circular call chains and uses direct recursion for efficient processing.
- **Parameters:** char* p, StrPair*, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Error, Identify, ParseDeep, DeleteNode, SetError, ToDeclaration, ToDocument, FirstChild, LastChild, Value, ToElement, ClosingType, TransferTo, SetTracked, Empty, StringEqual, GetStr, Name, InsertEndChild, CData, ParseText, ProcessEntities, WhitespaceMode, ParseName, SkipWhiteSpace, ParseAttributes
- **Variables:** None

#### ShallowClone
- **Intent:** ShallowClone creates a shallow copy of an XML document, which involves copying the data structure without deep copying any nested structures or child nodes. This means that changes to the original XML structure will affect the copied one. The function takes an XMLDocument object as input and returns a new XMLNode object representing the same XML content.
- **Parameters:** XMLDocument* doc
- **Returns:** XMLNode*
- **Calls:** NewText, Value, SetCData, CData, NewComment, NewDeclaration, NewUnknown, NewElement, FirstAttribute, Next, SetAttribute, Name
- **Variables:** text

#### ShallowEqual
- **Intent:** The ShallowEqual function in C++ compares two XML nodes based on their content and structure, treating them as shallow copies. It returns true if the two nodes are structurally identical, including their child nodes but without checking their attribute values or other details.
- **Parameters:** const XMLNode* compare
- **Returns:** bool
- **Calls:** ToText, StringEqual, Value, ToComment, ToDeclaration, ToUnknown, ToElement, Name, FirstAttribute, Next
- **Variables:** unknown

#### Accept
- **Intent:** The Accept function in the provided code takes an XMLVisitor object as a parameter and recursively traverses an XML tree using the visitor. It calls methods such as VisitEnter, FirstChild, NextSibling, Accept, VisitExit, and Visit to visit each node of the tree in a depth-first manner, allowing for custom processing of XML elements during the traversal.
- **Parameters:** XMLVisitor* visitor
- **Returns:** bool
- **Calls:** VisitEnter, FirstChild, NextSibling, Accept, VisitExit, Visit
- **Variables:** None

#### Name
- **Intent:** The function "Name" in this code returns a pointer to a character array, and it calls another function named "GetStr". The code is written with some incomplete documentation, making it difficult to understand the intended use of the function.
- **Parameters:** None
- **Returns:** char*
- **Calls:** GetStr
- **Variables:** None

#### Value
- **Intent:** The Value function returns a pointer to a character array. It is used to document and get strings in the program, with a file size of approximately 6.3 KB and partially documented code. Its importance lies in its dependency on 21 other functions within the system.
- **Parameters:** None
- **Returns:** char*
- **Calls:** ToDocument, GetStr
- **Variables:** None

#### ParseDeep
- **Intent:** The ParseDeep function processes an XML document starting from a given character pointer and updates the parent end tag to point to the current line number. It recursively parses nested tags, handles errors, identifies specific nodes, converts elements to declarations or documents, manages child nodes, deletes nodes, sets error messages, translates strings, converts values to elements, determines closing types, transfers data, tracks nodes, checks for emptiness, compares strings, retrieves string values, extracts names, appends end children, inserts CDATA sections, parses text content, processes entities, and handles whitespace modes. It also manages circular call chains and uses direct recursion for efficient processing.
- **Parameters:** char* p, bool processEntities, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Error, Identify, ParseDeep, DeleteNode, SetError, ToDeclaration, ToDocument, FirstChild, LastChild, Value, ToElement, ClosingType, TransferTo, SetTracked, Empty, StringEqual, GetStr, Name, InsertEndChild, CData, ParseText, ProcessEntities, WhitespaceMode, ParseName, SkipWhiteSpace, ParseAttributes
- **Variables:** endTag

#### SetName
- **Intent:** The SetName function takes a constant character pointer as a parameter and sets the name associated with an object. It does not return any value, and it calls another function named SetStr. The file size of this function is considered large, and its code style appears to be partially documented.
- **Parameters:** const char* n
- **Returns:** void
- **Calls:** SetStr
- **Variables:** None

#### QueryIntValue
- **Intent:** The QueryIntValue function retrieves the integer value of a given XML element stored in an array of integers. It requires a pointer to an integer as input and returns an error code indicating success or failure. The function calls ToInt to convert the XML element's text content into an integer, which it then stores in the provided array location.
- **Parameters:** int* value
- **Returns:** XMLError
- **Calls:** ToInt, Value
- **Variables:** None

#### QueryUnsignedValue
- **Intent:** QueryUnsignedValue is a function that takes an unsigned integer pointer as input and returns an error code. It converts the integer into its unsigned equivalent using ToUnsigned, then sets the value in the output pointer using Value. The file size of this function is large, and it has partially-documented code style.
- **Parameters:** unsigned int* value
- **Returns:** XMLError
- **Calls:** ToUnsigned, Value
- **Variables:** None

#### QueryInt64Value
- **Intent:** The QueryInt64Value function takes a pointer to an integer (int64_t) as a parameter and attempts to retrieve its value from the XML structure. If successful, it returns an error status indicating whether the operation was successful or not. The function calls the ToInt64 function to convert the XML data into an integer, and then stores this integer in the provided pointer.
- **Parameters:** int64_t* value
- **Returns:** XMLError
- **Calls:** ToInt64, Value
- **Variables:** None

#### QueryUnsigned64Value
- **Intent:** The QueryUnsigned64Value function takes a pointer to an unsigned 64-bit integer and attempts to convert it from the XML data. If successful, it returns no error code (XMLError::Success). The conversion process involves calling ToUnsigned64, which converts the raw XML value into the desired unsigned 64-bit format.
- **Parameters:** uint64_t* value
- **Returns:** XMLError
- **Calls:** ToUnsigned64, Value
- **Variables:** None

#### QueryBoolValue
- **Intent:** The QueryBoolValue function takes a pointer to a boolean variable and returns an error code based on the parsing of the XML data. It calls the ToBool method on the parsed value and updates the specified boolean variable with the result.
- **Parameters:** bool* value
- **Returns:** XMLError
- **Calls:** ToBool, Value
- **Variables:** None

#### QueryFloatValue
- **Intent:** The QueryFloatValue function retrieves a floating-point number from an XML element and stores it in the provided pointer. It returns an error code indicating whether the operation was successful or not. The function relies on the ToFloat helper function to convert the string value of the XML element into a floating-point number, and then calls the Value method to store the result in the passed pointer.
- **Parameters:** float* value
- **Returns:** XMLError
- **Calls:** ToFloat, Value
- **Variables:** None

#### QueryDoubleValue
- **Intent:** QueryDoubleValue takes a pointer to a double and retrieves the current value as a double from the XML data by converting it to a double. It returns an error if the retrieval fails.
- **Parameters:** double* value
- **Returns:** XMLError
- **Calls:** ToDouble, Value
- **Variables:** None

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** const char* v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** None

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** int v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** buf

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** unsigned v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** buf

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** int64_t v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** buf

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** uint64_t v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** buf

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** bool v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** buf

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** double v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** buf

#### SetAttribute
- **Intent:** The SetAttribute function sets the value of an attribute to a specified floating-point number. It requires one parameter: v, which is the new value to be assigned to the attribute. The function returns void, indicating that it does not return any specific value. It also makes calls to other functions such as SetStr and ToStr. The variable buf is used to store intermediate results, and the code style of the function is partially-documented.
- **Parameters:** float v
- **Returns:** void
- **Calls:** SetStr, ToStr
- **Variables:** buf

#### XMLElement
- **Intent:** The XMLElement function is a part of a C++ library used to manipulate XML documents. It takes no arguments and does not return any value. The function calls the DeleteAttribute method on an object called _rootAttribute, which is likely intended for managing attributes in the XML structure. Additionally, it uses a variable named next which may be used for iterating through the XML elements.
- **Parameters:** XMLDocument* doc
- **Returns:** void
- **Calls:** DeleteAttribute
- **Variables:** None

#### XMLElement
- **Intent:** The XMLElement function is a part of a C++ library used to manipulate XML documents. It takes no arguments and does not return any value. The function calls the DeleteAttribute method on an object called _rootAttribute, which is likely intended for managing attributes in the XML structure. Additionally, it uses a variable named next which may be used for iterating through the XML elements.
- **Parameters:** None
- **Returns:** void
- **Calls:** DeleteAttribute
- **Variables:** _rootAttribute, next

#### FindAttribute
- **Intent:** The FindAttribute function searches for an XML attribute by its name within a given node and returns a pointer to the corresponding XMLAttribute object if found. The function utilizes helper functions such as StringEqual to compare strings and Name to retrieve the names of attributes. It is part of a larger module responsible for managing XML documents and their attributes, with a code style that includes partially-documented sections.
- **Parameters:** const char* name
- **Returns:** XMLAttribute*
- **Calls:** StringEqual, Name
- **Variables:** a, _rootAttribute

#### Attribute
- **Intent:** The 'Attribute' function is responsible for setting or retrieving an attribute value in the C++ application, using the provided 'name' and 'value'. It interacts with the 'FindAttribute', 'StringEqual', and 'Value' functions to perform the necessary operations. The function is implemented as a large piece of code that follows a partially-documented style guide.
- **Parameters:** const char* name, const char* value
- **Returns:** char*
- **Calls:** FindAttribute, StringEqual, Value
- **Variables:** FindAttribute, a

#### IntAttribute
- **Intent:** The IntAttribute class is a utility for reading and setting integer values from a configuration file or database, with options to provide default values if the attribute is not found.
- **Parameters:** const char* name, int defaultValue
- **Returns:** int
- **Calls:** QueryIntAttribute
- **Variables:** defaultValue, i

#### UnsignedAttribute
- **Intent:** The UnsignedAttribute function retrieves an unsigned integer attribute from a configuration file based on the provided name and default value. It is used to specify numeric values without negative constraints. The function interacts with another internal method called QueryUnsignedAttribute, which performs the actual retrieval of the attribute's value from the configuration data.
- **Parameters:** const char* name, unsigned defaultValue
- **Returns:** unsigned
- **Calls:** QueryUnsignedAttribute
- **Variables:** defaultValue, i

#### Int64Attribute
- **Intent:** The Int64Attribute function is used to query an integer attribute from a configuration file or database. It takes the name of the attribute and its default value as parameters and returns the current value if it exists, otherwise returns the default value. The function interacts with the external system through the QueryInt64Attribute method, which is responsible for retrieving the attribute's value based on the provided name and default value.
- **Parameters:** const char* name, int64_t defaultValue
- **Returns:** int64_t
- **Calls:** QueryInt64Attribute
- **Variables:** defaultValue, i

#### Unsigned64Attribute
- **Intent:** The Unsigned64Attribute function retrieves a 64-bit unsigned integer value from an attribute named by the name parameter. It takes a default value as input if no such attribute is found in the system. The function calls another function, QueryUnsigned64Attribute, to fetch the actual value from the underlying system attributes.
- **Parameters:** const char* name, uint64_t defaultValue
- **Returns:** uint64_t
- **Calls:** QueryUnsigned64Attribute
- **Variables:** defaultValue, i

#### BoolAttribute
- **Intent:** The BoolAttribute class is used to manage boolean configuration values in a C++ application. It takes a string name representing the attribute name and a boolean defaultValue as parameters. The method returns a boolean value indicating whether the attribute's current state matches the provided default value, and it also calls the QueryBoolAttribute function to update its state based on any changes made in a configuration file or environment settings. The class is designed with a large size for efficient storage of attributes and partially-documented code for clarity.
- **Parameters:** const char* name, bool defaultValue
- **Returns:** bool
- **Calls:** QueryBoolAttribute
- **Variables:** defaultValue, b

#### DoubleAttribute
- **Intent:** The DoubleAttribute class in the code manages a double-valued attribute that can be queried from a data source. It takes a string name and a default value as parameters. The method returns the current double-value of the attribute, and it interacts with another function to fetch the latest value.
- **Parameters:** const char* name, double defaultValue
- **Returns:** double
- **Calls:** QueryDoubleAttribute
- **Variables:** defaultValue, d

#### FloatAttribute
- **Intent:** The FloatAttribute function allows you to retrieve or set a floating-point value for a specific attribute with a given name in a system. It takes two parameters: the name of the attribute and the default value to return if no attribute is found. The function returns a float, which can be used to read or modify the attribute's value. It uses the QueryFloatAttribute function internally to interact with the system's attribute storage.
- **Parameters:** const char* name, float defaultValue
- **Returns:** float
- **Calls:** QueryFloatAttribute
- **Variables:** defaultValue, f

#### GetText
- **Intent:** The GetText function in this code retrieves the text content of a specified HTML element. It starts by calling the FirstChild method to find the first child node, then proceeds to navigate through the other elements using various methods like ToComment, NextSibling, and ToText. Finally, it accesses the Value property of the node to retrieve the actual text content.
- **Parameters:** None
- **Returns:** char*
- **Calls:** FirstChild, ToComment, NextSibling, ToText, Value
- **Variables:** FirstChild, node

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** const char* inText
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** theText

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** int v
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** buf

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** unsigned v
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** buf

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** int64_t v
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** buf

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** uint64_t v
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** buf

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** bool v
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** buf

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** float v
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** buf

#### SetText
- **Intent:** The 'SetText' function in your C++ code takes a double value as input and sets it to the text of an object. It uses various helper functions like FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, and SetText internally to assemble the desired text string.
- **Parameters:** double v
- **Returns:** void
- **Calls:** FirstChild, ToText, SetValue, NewText, GetDocument, InsertFirstChild, ToStr, SetText
- **Variables:** buf

#### QueryIntText
- **Intent:** The QueryIntText function is used to retrieve the integer value from an XML element, extracting the text content as a string first. It handles potential errors that might occur during the extraction process and returns an error code indicating the result of this operation. The function interacts with multiple internal functions such as FirstChild, ToText, Value, and ToInt, which are responsible for navigating through the XML structure and extracting the necessary data.
- **Parameters:** int* ival
- **Returns:** XMLError
- **Calls:** FirstChild, ToText, Value, ToInt
- **Variables:** t

#### QueryUnsignedText
- **Intent:** The 'QueryUnsignedText' function is designed to retrieve the value of a specified unsigned integer stored in XML data. It takes an unsigned pointer as input and returns an XMLError object indicating whether the operation was successful or not. The function interacts with several internal helper functions such as FirstChild, ToText, Value, and ToUnsigned to navigate through the XML structure and extract the desired value.
- **Parameters:** unsigned* uval
- **Returns:** XMLError
- **Calls:** FirstChild, ToText, Value, ToUnsigned
- **Variables:** t

#### QueryInt64Text
- **Intent:** The function 'QueryInt64Text' retrieves an integer value from an XML element by parsing its text content and converting it to a long integer. It calls several helper functions such as 'FirstChild', 'ToText', 'Value', and 'ToInt64' to extract the necessary data. The function is used in applications that require numeric input or output, particularly when interfacing with XML documents.
- **Parameters:** int64_t* ival
- **Returns:** XMLError
- **Calls:** FirstChild, ToText, Value, ToInt64
- **Variables:** t

#### QueryUnsigned64Text
- **Intent:** QueryUnsigned64Text retrieves an unsigned 64-bit integer value from XML data and stores it in the provided pointer. The function uses various XML parsing methods to locate and extract the required information, ensuring that the parsed value can be safely converted to a uint64_t type before returning its result.
- **Parameters:** uint64_t* uval
- **Returns:** XMLError
- **Calls:** FirstChild, ToText, Value, ToUnsigned64
- **Variables:** t

#### QueryBoolText
- **Intent:** The QueryBoolText function takes a pointer to a boolean value and retrieves the corresponding text from an XML element. It then converts this text into a boolean value using methods like FirstChild, ToText, Value, and ToBool. The function returns an error if any of these conversions fail, indicating issues with the XML structure or parsing.
- **Parameters:** bool* bval
- **Returns:** XMLError
- **Calls:** FirstChild, ToText, Value, ToBool
- **Variables:** t

#### QueryDoubleText
- **Intent:** The QueryDoubleText function retrieves a floating-point value from an XML text node as a double. It requires a pointer to store the retrieved value and returns an error code indicating success or failure of the operation. The function calls other necessary functions to extract the text content, convert it to a double value, and ensure proper handling of errors during the process.
- **Parameters:** double* dval
- **Returns:** XMLError
- **Calls:** FirstChild, ToText, Value, ToDouble
- **Variables:** t

#### QueryFloatText
- **Intent:** The QueryFloatText function takes a pointer to a float value and returns the XML error associated with the process. It also calls several helper functions such as FirstChild, ToText, Value, and ToFloat. The code is quite large, with some parts commented out in the source code provided.
- **Parameters:** float* fval
- **Returns:** XMLError
- **Calls:** FirstChild, ToText, Value, ToFloat
- **Variables:** t

#### IntText
- **Intent:** The IntText function retrieves an integer value from a query in a large codebase by calling the QueryIntText function. It accepts an optional default value to return if the query result is not found or if the default value is provided as zero.
- **Parameters:** int defaultValue
- **Returns:** int
- **Calls:** QueryIntText
- **Variables:** defaultValue, i

#### UnsignedText
- **Intent:** The UnsignedText function takes an unsigned default value and returns an unsigned result based on the queried value from QueryUnsignedText. It uses a for loop to iterate up to defaultValue, updating the current value in i at each iteration. The resulting unsigned value is returned after iterating through all the iterations.
- **Parameters:** unsigned defaultValue
- **Returns:** unsigned
- **Calls:** QueryUnsignedText
- **Variables:** defaultValue, i

#### Int64Text
- **Intent:** The Int64Text function retrieves an integer value from a database column, handling the case where it may not exist by returning a default value.
- **Parameters:** int64_t defaultValue
- **Returns:** int64_t
- **Calls:** QueryInt64Text
- **Variables:** defaultValue, i

#### Unsigned64Text
- **Intent:** The Unsigned64Text function takes a 64-bit unsigned integer value as input and returns the same value. It queries a database for the latest available 64-bit unsigned integer value and updates the internal storage with this new value. The function is primarily used for persisting and retrieving large, non-negative integers in a database.
- **Parameters:** uint64_t defaultValue
- **Returns:** uint64_t
- **Calls:** QueryUnsigned64Text
- **Variables:** defaultValue, i

#### BoolText
- **Intent:** The BoolText function takes a boolean default value and returns a boolean value by querying the database using the QueryBoolText function. It is used to retrieve a boolean value from a database table based on some criteria and includes documentation for its parameters, return type, dependencies, size, and code style.
- **Parameters:** bool defaultValue
- **Returns:** bool
- **Calls:** QueryBoolText
- **Variables:** defaultValue, b

#### DoubleText
- **Intent:** The DoubleText function returns a double value obtained from the database, where it checks if the default value is provided. If not, it queries the database to retrieve the double value. The function uses a variable defaultValue and another variable d. It calls another function QueryDoubleText for further processing.
- **Parameters:** double defaultValue
- **Returns:** double
- **Calls:** QueryDoubleText
- **Variables:** defaultValue, d

#### FloatText
- **Intent:** FloatText is a function that takes a default value of type float, queries the current value of a floating-point text setting using QueryFloatText, and returns the updated value. It is used to dynamically adjust the settings based on user input or other events in a program. The function requires access to the QueryFloatText API, which manages configurations for various aspects of the application's interface.
- **Parameters:** float defaultValue
- **Returns:** float
- **Calls:** QueryFloatText
- **Variables:** defaultValue, f

#### FindOrCreateAttribute
- **Intent:** The FindOrCreateAttribute function in C++ searches through an XML document's attributes to find one with a specific name. If it finds the attribute, it returns it; otherwise, it creates a new attribute with that name and returns it.
- **Parameters:** const char* name
- **Returns:** XMLAttribute*
- **Calls:** StringEqual, Name, CreateAttribute, SetName
- **Variables:** last, attrib

#### DeleteAttribute
- **Intent:** The 'DeleteAttribute' function is a method that removes an XML attribute from a document. It takes an XMLAttribute* object as a parameter and frees the associated memory using Free. The function calls other helper functions such as StringEqual, Name, and DeleteAttribute to perform the deletion. The file size of this function is large, and its code style is partially documented with comments.
- **Parameters:** const char* name
- **Returns:** void
- **Calls:** StringEqual, Name, DeleteAttribute
- **Variables:** prev, a, _rootAttribute

#### ParseAttributes
- **Intent:** The ParseAttributes function parses XML attributes from a character array, handling whitespace, setting errors, checking attribute names, creating and parsing deep elements, processing entities, and managing attribute objects. It also includes functions like SkipWhiteSpace, SetError, and Name. The function takes pointers to the current line number and a previous attribute object to manage the XML structure effectively.
- **Parameters:** char* p, int* curLineNumPtr
- **Returns:** char*
- **Calls:** SkipWhiteSpace, SetError, Name, IsNameStartChar, CreateAttribute, ParseDeep, ProcessEntities, Attribute, DeleteAttribute
- **Variables:** prevAttribute, CreateAttribute, attrib, attrLineNum

#### DeleteAttribute
- **Intent:** The 'DeleteAttribute' function is a method that removes an XML attribute from a document. It takes an XMLAttribute* object as a parameter and frees the associated memory using Free. The function calls other helper functions such as StringEqual, Name, and DeleteAttribute to perform the deletion. The file size of this function is large, and its code style is partially documented with comments.
- **Parameters:** XMLAttribute* attribute
- **Returns:** void
- **Calls:** StringEqual, Name, DeleteAttribute
- **Variables:** attribute, pool

#### CreateAttribute
- **Intent:** The CreateAttribute function in the code creates a new attribute for an XML node with the specified name and value. It returns a pointer to this attribute, which can be used to set further attributes or add more complex data structures related to the node. The function interacts with several other functions like ItemSize, Alloc, and SetTracked to manage memory and track changes in the XML structure.
- **Parameters:** None
- **Returns:** XMLAttribute*
- **Calls:** ItemSize, Alloc, SetTracked
- **Variables:** attrib

#### InsertNewChildElement
- **Intent:** InsertNewChildElement is a function in the C++ codebase that creates and adds a new child element to an existing XML structure. It takes the name of the child element as a parameter and returns a pointer to the newly created XMLElement. This function utilizes the NewElement and InsertEndChild functions to handle the creation and insertion of the XML node, respectively. The code is large and partially documented, making it suitable for entry points where XML manipulation is required.
- **Parameters:** const char* name
- **Returns:** XMLElement*
- **Calls:** NewElement, InsertEndChild
- **Variables:** node

#### InsertNewComment
- **Intent:** The InsertNewComment function is used to add a new comment node to an XML document. It takes a string parameter representing the comment text and returns a pointer to the newly created XML comment object. The function calls helper functions such as NewComment for creating the comment and InsertEndChild for adding it to the appropriate parent element in the XML tree. The code snippet is part of a larger system responsible for managing XML documents, particularly focusing on adding comments.
- **Parameters:** const char* comment
- **Returns:** XMLComment*
- **Calls:** NewComment, InsertEndChild
- **Variables:** node

#### InsertNewText
- **Intent:** The function InsertNewText takes a string as input and inserts it as a new text element in an XML tree. It uses the NewText function to create the text node and then appends it to the specified parent node using the InsertEndChild method. The function returns a pointer to the newly created text node for further use or manipulation.
- **Parameters:** const char* text
- **Returns:** XMLText*
- **Calls:** NewText, InsertEndChild
- **Variables:** node

#### InsertNewDeclaration
- **Intent:** The InsertNewDeclaration function in the provided code snippet is used to insert a new XML declaration into an XML document. It takes a string representing the text of the declaration as input and returns a pointer to the newly created XML declaration node. The function utilizes helper functions NewDeclaration to create the declaration and InsertEndChild to append it to the parent node.
- **Parameters:** const char* text
- **Returns:** XMLDeclaration*
- **Calls:** NewDeclaration, InsertEndChild
- **Variables:** node

#### InsertNewUnknown
- **Intent:** The InsertNewUnknown function is responsible for creating a new unknown XML element in an XML tree. It takes a character array (text) representing the text content of the unknown element and returns a pointer to the newly created XMLUnknown object. The function calls the NewUnknown method to allocate memory for the new unknown element, and then uses the InsertEndChild method to append the unknown element as the last child of an existing node in the XML tree.
- **Parameters:** const char* text
- **Returns:** XMLUnknown*
- **Calls:** NewUnknown, InsertEndChild
- **Variables:** node

#### ParseDeep
- **Intent:** The ParseDeep function processes an XML document starting from a given character pointer and updates the parent end tag to point to the current line number. It recursively parses nested tags, handles errors, identifies specific nodes, converts elements to declarations or documents, manages child nodes, deletes nodes, sets error messages, translates strings, converts values to elements, determines closing types, transfers data, tracks nodes, checks for emptiness, compares strings, retrieves string values, extracts names, appends end children, inserts CDATA sections, parses text content, processes entities, and handles whitespace modes. It also manages circular call chains and uses direct recursion for efficient processing.
- **Parameters:** char* p, StrPair* parentEndTag, int* curLineNumPtr
- **Returns:** char*
- **Calls:** Error, Identify, ParseDeep, DeleteNode, SetError, ToDeclaration, ToDocument, FirstChild, LastChild, Value, ToElement, ClosingType, TransferTo, SetTracked, Empty, StringEqual, GetStr, Name, InsertEndChild, CData, ParseText, ProcessEntities, WhitespaceMode, ParseName, SkipWhiteSpace, ParseAttributes
- **Variables:** None

#### ShallowClone
- **Intent:** ShallowClone creates a shallow copy of an XML document, which involves copying the data structure without deep copying any nested structures or child nodes. This means that changes to the original XML structure will affect the copied one. The function takes an XMLDocument object as input and returns a new XMLNode object representing the same XML content.
- **Parameters:** XMLDocument* doc
- **Returns:** XMLNode*
- **Calls:** NewText, Value, SetCData, CData, NewComment, NewDeclaration, NewUnknown, NewElement, FirstAttribute, Next, SetAttribute, Name
- **Variables:** element, a, FirstAttribute

#### ShallowEqual
- **Intent:** The ShallowEqual function in C++ compares two XML nodes based on their content and structure, treating them as shallow copies. It returns true if the two nodes are structurally identical, including their child nodes but without checking their attribute values or other details.
- **Parameters:** const XMLNode* compare
- **Returns:** bool
- **Calls:** ToText, StringEqual, Value, ToComment, ToDeclaration, ToUnknown, ToElement, Name, FirstAttribute, Next
- **Variables:** other, FirstAttribute, a, b

#### Accept
- **Intent:** The Accept function in the provided code takes an XMLVisitor object as a parameter and recursively traverses an XML tree using the visitor. It calls methods such as VisitEnter, FirstChild, NextSibling, Accept, VisitExit, and Visit to visit each node of the tree in a depth-first manner, allowing for custom processing of XML elements during the traversal.
- **Parameters:** XMLVisitor* visitor
- **Returns:** bool
- **Calls:** VisitEnter, FirstChild, NextSibling, Accept, VisitExit, Visit
- **Variables:** node, FirstChild

#### XMLDocument
- **Intent:** The XMLDocument class is a C++ class that represents an XML document. It provides methods for creating, modifying, and parsing XML documents. The class allows you to add nodes and attributes, retrieve information about the document structure, and save it to a file. However, while the XML document can be large in size due to its complexity, the code style is partially documented, which may require additional effort to fully understand and use effectively.
- **Parameters:** bool processEntities, Whitespace whitespaceMode
- **Returns:** void
- **Calls:** Clear
- **Variables:** None

#### XMLDocument
- **Intent:** The XMLDocument class is a C++ class that represents an XML document. It provides methods for creating, modifying, and parsing XML documents. The class allows you to add nodes and attributes, retrieve information about the document structure, and save it to a file. However, while the XML document can be large in size due to its complexity, the code style is partially documented, which may require additional effort to fully understand and use effectively.
- **Parameters:** None
- **Returns:** void
- **Calls:** Clear
- **Variables:** None

#### MarkInUse
- **Intent:** The MarkInUse function is used to mark a XMLNode as in use within a program. It takes a pointer to an XMLNode as an argument and modifies it by calling the Size method on it, which typically returns the size of the node. The function also calls the SwapRemove method to perform some cleanup or deallocation operations related to the node. It then performs assertions using TIXMLASSERT to ensure that the node is not null before proceeding with any further operations.
- **Parameters:** const XMLNode* const node
- **Returns:** void
- **Calls:** Size, SwapRemove
- **Variables:** i

#### Clear
- **Intent:** The 'Clear' function in C++ is used to reset and clear any data structures or objects that may have been previously set up by the program. It performs several cleanup tasks, including removing all children from a tree structure, resetting the size of a container, deleting a node if it exists, setting an error message, clearing any previous error, tracing the current allocation status, tracking unallocated memory, and asserting conditions using TIXMLASSERT.
- **Parameters:** None
- **Returns:** void
- **Calls:** DeleteChildren, Size, DeleteNode, Error, ClearError, Trace, CurrentAllocs, Untracked
- **Variables:** Error, hadError

#### DeepCopy
- **Intent:** The 'DeepCopy' function performs a deep copy of an XML document, creating a new instance with all its child nodes and attributes. It allocates memory for the new XMLDocument object, iterates through the existing nodes using FirstChild and NextSibling, and inserts each node into the new document using InsertEndChild. Additionally, it calls DeepClone recursively to handle nested XML elements.
- **Parameters:** XMLDocument* target
- **Returns:** void
- **Calls:** Clear, FirstChild, NextSibling, InsertEndChild, DeepClone
- **Variables:** node

#### NewElement
- **Intent:** The function NewElement creates a new XML element with the specified name. It requires the element's name as a parameter and returns a pointer to an XMLElement object. The function also calls the SetName method on the created element to set its name. The size of this function is relatively large, and it adheres to partially-documented practices in terms of code style.
- **Parameters:** const char* name
- **Returns:** XMLElement*
- **Calls:** SetName
- **Variables:** ele

#### NewComment
- **Intent:** The NewComment function is used to create a new XML Comment object, which is used to store comments in an XML document. It takes a string parameter str, which represents the content of the comment, and returns a pointer to the newly created XMLComment object. The SetValue method is called on this object to set the content of the comment.
- **Parameters:** const char* str
- **Returns:** XMLComment*
- **Calls:** SetValue
- **Variables:** comment

#### NewText
- **Intent:** The NewText function creates a new instance of an XML text element with the specified string content. It returns a pointer to the newly created text element, which can be used in further operations such as setting its value. The function takes a constant character pointer as input and does not modify it during execution, adhering to good coding practices.
- **Parameters:** const char* str
- **Returns:** XMLText*
- **Calls:** SetValue
- **Variables:** text

#### NewDeclaration
- **Intent:** The NewDeclaration function in C++ is used to create a new XMLDeclaration object from the provided string. This object encapsulates information about the XML declaration, such as version and encoding, which are typically found at the beginning of an XML document. The function returns a pointer to this newly created declaration object, facilitating the integration of these details into larger XML processing frameworks or documents.
- **Parameters:** const char* str
- **Returns:** XMLDeclaration*
- **Calls:** SetValue
- **Variables:** dec

#### NewUnknown
- **Intent:** The NewUnknown function creates an XML unknown element with a given string value and initializes its private member variable, unk. It calls the SetValue method to populate the XML element. This function is used in large XML parsing tasks where unknown elements need to be handled appropriately.
- **Parameters:** const char* str
- **Returns:** XMLUnknown*
- **Calls:** SetValue
- **Variables:** unk

#### callfopen
- **Intent:** The callfopen function in C++ is designed to open a file at the specified path and mode. It takes two parameters: filepath, which is the name of the file to be opened, and mode, which specifies how the file should be opened (e.g., "r" for reading, "w" for writing). The function returns a pointer to the FILE object representing the opened file or NULL if the opening fails.
- **Parameters:** const char* filepath, const char* mode
- **Returns:** FILE*
- **Calls:** None
- **Variables:** fp, fopen_s, err, fopen

#### DeleteNode
- **Intent:** The DeleteNode function in C++ deletes a specified XML node and all of its descendants from an XML document. It is part of a larger library that handles XML processing, including managing the nodes within a document, tracking them, and ensuring they are properly cleaned up when they are no longer needed.
- **Parameters:** XMLNode* node
- **Returns:** void
- **Calls:** ToDocument, MarkInUse, DeleteChild, SetTracked, DeleteNode
- **Variables:** None

#### LoadFile
- **Intent:** The LoadFile function takes a file pointer as input and loads XML data from it into an internal structure. It returns an XMLError code indicating the success or failure of the operation. The function interacts with several external functions like SetError, Clear, callfopen, LoadFile, Parse, TIXML_FSEEK, fgetc, ferror, TIXML_FTELL, TIXMLASSERT, and fread to handle file I/O and parsing. It maintains the file size, checks for errors during reading, and uses recursion to parse the XML data structure until the entire file is processed.
- **Parameters:** const char* filename
- **Returns:** XMLError
- **Calls:** SetError, Clear, callfopen, LoadFile, Parse
- **Variables:** callfopen, fp

#### LoadFile
- **Intent:** The LoadFile function takes a file pointer as input and loads XML data from it into an internal structure. It returns an XMLError code indicating the success or failure of the operation. The function interacts with several external functions like SetError, Clear, callfopen, LoadFile, Parse, TIXML_FSEEK, fgetc, ferror, TIXML_FTELL, TIXMLASSERT, and fread to handle file I/O and parsing. It maintains the file size, checks for errors during reading, and uses recursion to parse the XML data structure until the entire file is processed.
- **Parameters:** FILE* fp
- **Returns:** XMLError
- **Calls:** SetError, Clear, callfopen, LoadFile, Parse
- **Variables:** filelength, TIXML_FTELL, fileLengthSigned, maxSizeT, size, fread, read

#### SaveFile
- **Intent:** SaveFile is a function that takes a file pointer and a boolean value to save an XML file using the XMLWriter class. It returns an error code indicating whether the operation was successful or not. The function calls several other helper functions such as SetError, callfopen, SaveFile, ClearError, and Print to perform the actual file saving process.
- **Parameters:** const char* filename, bool compact
- **Returns:** XMLError
- **Calls:** SetError, callfopen, SaveFile, ClearError, Print
- **Variables:** callfopen, fp

#### SaveFile
- **Intent:** SaveFile is a function that takes a file pointer and a boolean value to save an XML file using the XMLWriter class. It returns an error code indicating whether the operation was successful or not. The function calls several other helper functions such as SetError, callfopen, SaveFile, ClearError, and Print to perform the actual file saving process.
- **Parameters:** FILE* fp, bool compact
- **Returns:** XMLError
- **Calls:** SetError, callfopen, SaveFile, ClearError, Print
- **Variables:** stream

#### Parse
- **Intent:** The Parse function in C++ is a method used to parse an XML document. It takes no parameters and returns nothing. The function calls other methods such as Clear, SetError, Parse, Error, DeleteChildren, NoChildren, SkipWhiteSpace, ReadBOM, and ParseDeep to handle the parsing process. This method is part of a larger library for XML manipulation, which may be used in applications that require robust XML parsing capabilities.
- **Parameters:** const char* xml, size_t nBytes
- **Returns:** XMLError
- **Calls:** Clear, SetError, Parse, Error, DeleteChildren, NoChildren, SkipWhiteSpace, ReadBOM, ParseDeep
- **Variables:** None

#### Print
- **Intent:** The Print function in C++ is a utility that formats and outputs strings to the console based on the provided format string and variable arguments. It uses the vfprintf function from the standard library to handle the formatting process, which can be particularly useful for displaying output with dynamic content. The function accepts a format string along with a variable number of arguments, allowing flexibility in how information is presented to the user.
- **Parameters:** XMLPrinter* streamer
- **Returns:** void
- **Calls:** Accept, TIXML_VSCPRINTF, Size, PushArr, TIXML_VSNPRINTF
- **Variables:** stdoutStreamer

#### ClearError
- **Intent:** The ClearError function clears any previous errors that may have occurred in a C++ program.
- **Parameters:** None
- **Returns:** void
- **Calls:** Reset
- **Variables:** None

#### SetError
- **Intent:** The SetError function sets an error message in the context of an XML parsing process. It takes several parameters including an XML error object, line number, a format string for the error message, and optional arguments that can be used to customize the message. The function returns void but calls other internal functions such as Reset, TIXML_SNPRINTF, ErrorIDToName, TIXML_VSNPRINTF, SetStr, TIXMLASSERT, strlen, va_start, and va_end to handle string manipulation and error management. The function is part of a larger XML parsing library designed for handling well-formed and malformed XML data.
- **Parameters:** XMLError error, int lineNum, const char* format, ...
- **Returns:** void
- **Calls:** Reset, TIXML_SNPRINTF, ErrorIDToName, TIXML_VSNPRINTF, SetStr
- **Variables:** BUFFER_SIZE, buffer, strlen, len, va

#### ErrorIDToName
- **Intent:** The function ErrorIDToName converts an XML error ID to its corresponding descriptive name using a lookup table stored in _errorNames. It takes a single parameter of type XMLError, which represents the error code, and returns a pointer to a null-terminated string containing the error description.
- **Parameters:** XMLError errorID
- **Returns:** char*
- **Calls:** None
- **Variables:** _errorNames, errorName

#### ErrorStr
- **Intent:** The ErrorStr function is a large function that, when called, returns a pointer to a character array. It likely contains error information or messages, which can be printed out for debugging purposes. The function calls functions like Empty and GetStr, indicating it may be part of a larger system or library designed to handle errors or log messages.
- **Parameters:** None
- **Returns:** char*
- **Calls:** Empty, GetStr
- **Variables:** None

#### PrintError
- **Intent:** The PrintError function is designed to print error messages in a structured and user-friendly manner. It accepts an std::string representing the error message and uses the printf function for formatting and output. The PrintError function is part of the C++ codebase, and its size is large enough to be considered complex due to its extensive use of string manipulation and output formatting.
- **Parameters:** None
- **Returns:** void
- **Calls:** ErrorStr
- **Variables:** None

#### ErrorName
- **Intent:** ErrorName is a function that takes an integer error ID and returns the corresponding error name as a string. It calls another function, ErrorIDToName, to map the error ID to its name. The file size of this function is relatively large due to its extensive logic for string mapping. Additionally, while the code style may be partially documented, it still requires careful review and updates to maintain clarity and readability in future development.
- **Parameters:** None
- **Returns:** char*
- **Calls:** ErrorIDToName
- **Variables:** None

#### Parse
- **Intent:** The Parse function in C++ is a method used to parse an XML document. It takes no parameters and returns nothing. The function calls other methods such as Clear, SetError, Parse, Error, DeleteChildren, NoChildren, SkipWhiteSpace, ReadBOM, and ParseDeep to handle the parsing process. This method is part of a larger library for XML manipulation, which may be used in applications that require robust XML parsing capabilities.
- **Parameters:** None
- **Returns:** void
- **Calls:** Clear, SetError, Parse, Error, DeleteChildren, NoChildren, SkipWhiteSpace, ReadBOM, ParseDeep
- **Variables:** _charBuffer, p

#### PushDepth
- **Intent:** The PushDepth function in your C++ code, which is described as having a large file size and partially-documented, performs the task of setting an error depth when pushing data into a stack or list. It calls another function, SetError, to handle the error condition.
- **Parameters:** None
- **Returns:** void
- **Calls:** SetError
- **Variables:** None

#### PopDepth
- **Intent:** The PopDepth function is a method in C++ that decrements the depth counter for XML parsing, which helps track how many nested levels of tags are being handled within an XML document. This is crucial for managing nested structures and ensuring that all tags are properly closed before proceeding with further processing.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### XMLPrinter
- **Intent:** The XMLPrinter function in C++ takes a file pointer, a boolean indicating if XML should be compact, an integer for depth, and an escape character flag. It outputs XML data to the specified file while adhering to the provided options.
- **Parameters:** FILE* file, bool compact, int depth, EscapeAposCharsInAttributes aposInAttributes
- **Returns:** void
- **Calls:** Push
- **Variables:** i, entityValue, flagIndex

#### Print
- **Intent:** The Print function in C++ is a utility that formats and outputs strings to the console based on the provided format string and variable arguments. It uses the vfprintf function from the standard library to handle the formatting process, which can be particularly useful for displaying output with dynamic content. The function accepts a format string along with a variable number of arguments, allowing flexibility in how information is presented to the user.
- **Parameters:** const char* format, ...
- **Returns:** void
- **Calls:** Accept, TIXML_VSCPRINTF, Size, PushArr, TIXML_VSNPRINTF
- **Variables:** va, TIXML_VSCPRINTF, len, p

#### Write
- **Intent:** The 'Write' function takes a string of data and the number of characters it contains as input, then writes that data to a file in binary format.
- **Parameters:** const char* data, size_t size
- **Returns:** void
- **Calls:** PushArr
- **Variables:** p

#### Putc
- **Intent:** The Putc function in C++ writes a character to a file. It takes a character as an argument and appends it to the end of the file, ensuring that the file size increases by one byte each time it is called.
- **Parameters:** char ch
- **Returns:** void
- **Calls:** PushArr
- **Variables:** p

#### PrintSpace
- **Intent:** The PrintSpace function in C++ prints spaces of varying depths for formatting output. It takes an integer parameter depth which determines the number of spaces to be printed. The function is used to improve readability by adding indentation or visually grouping related data.
- **Parameters:** int depth
- **Returns:** void
- **Calls:** Write
- **Variables:** i

#### PrintString
- **Intent:** The PrintString function takes a pointer to a constant character string and a boolean flag as input. It writes the string to a file handle while escaping special characters according to XML rules, if necessary. The function uses a variety of helper functions to manage the output process, including writing to a specified file descriptor using Write and putting characters out to a buffer using PUTC.
- **Parameters:** const char* p, bool restricted
- **Returns:** void
- **Calls:** Write, Putc
- **Variables:** p, q, restricted, _restrictedEntityFlag, _entityFlag, flag, delta, INT_MAX, toPrint, entityPatternPrinted, i

#### PushHeader
- **Intent:** The 'PushHeader' function is used to push the header of an XML document to a file using the TinyXML library. It writes a BOM (Byte Order Mark) and a declaration if specified by the parameters writeBOM and writeDec.
- **Parameters:** bool writeBOM, bool writeDec
- **Returns:** void
- **Calls:** Write, PushDeclaration
- **Variables:** TIXML_UTF_LEAD_0, TIXML_UTF_LEAD_1, TIXML_UTF_LEAD_2, bom

#### PrepareForNewNode
- **Intent:** The PrepareForNewNode function in the provided code prepares a new node for a document. It checks if compactMode is true, seals the element (if just opened), prints space characters as necessary, and then puts a character to the output stream. The function is part of a larger class that handles printing and processing XML documents.
- **Parameters:** bool compactMode
- **Returns:** void
- **Calls:** SealElementIfJustOpened, PrintSpace, Putc
- **Variables:** None

#### OpenElement
- **Intent:** The OpenElement function in C++ is used to open a new XML element in an XML document, preparing the environment for writing child elements or attributes. It takes the name of the element as a parameter and a boolean flag indicating whether to use compact mode. The function initializes the necessary context for writing the element, sets up the necessary pointers, and then calls PrepareForNewNode to start preparing the buffer for the new element's content. Finally, it pushes the element onto the stack and writes its opening tag using the Write function.
- **Parameters:** const char* name, bool compactMode
- **Returns:** void
- **Calls:** PrepareForNewNode, Push, Write
- **Variables:** None

#### PushAttribute
- **Intent:** The PushAttribute function takes a character string name and a double value v, then writes the attribute data to a file using various helper functions such as Putc, Write, PrintString, ToStr, and PushAttribute.
- **Parameters:** const char* name, const char* value
- **Returns:** void
- **Calls:** Putc, Write, PrintString, ToStr, PushAttribute
- **Variables:** None

#### PushAttribute
- **Intent:** The PushAttribute function takes a character string name and a double value v, then writes the attribute data to a file using various helper functions such as Putc, Write, PrintString, ToStr, and PushAttribute.
- **Parameters:** const char* name, int v
- **Returns:** void
- **Calls:** Putc, Write, PrintString, ToStr, PushAttribute
- **Variables:** buf

#### PushAttribute
- **Intent:** The PushAttribute function takes a character string name and a double value v, then writes the attribute data to a file using various helper functions such as Putc, Write, PrintString, ToStr, and PushAttribute.
- **Parameters:** const char* name, unsigned v
- **Returns:** void
- **Calls:** Putc, Write, PrintString, ToStr, PushAttribute
- **Variables:** buf

#### PushAttribute
- **Intent:** The PushAttribute function takes a character string name and a double value v, then writes the attribute data to a file using various helper functions such as Putc, Write, PrintString, ToStr, and PushAttribute.
- **Parameters:** const char* name, int64_t v
- **Returns:** void
- **Calls:** Putc, Write, PrintString, ToStr, PushAttribute
- **Variables:** buf

#### PushAttribute
- **Intent:** The PushAttribute function takes a character string name and a double value v, then writes the attribute data to a file using various helper functions such as Putc, Write, PrintString, ToStr, and PushAttribute.
- **Parameters:** const char* name, uint64_t v
- **Returns:** void
- **Calls:** Putc, Write, PrintString, ToStr, PushAttribute
- **Variables:** buf

#### PushAttribute
- **Intent:** The PushAttribute function takes a character string name and a double value v, then writes the attribute data to a file using various helper functions such as Putc, Write, PrintString, ToStr, and PushAttribute.
- **Parameters:** const char* name, bool v
- **Returns:** void
- **Calls:** Putc, Write, PrintString, ToStr, PushAttribute
- **Variables:** buf

#### PushAttribute
- **Intent:** The PushAttribute function takes a character string name and a double value v, then writes the attribute data to a file using various helper functions such as Putc, Write, PrintString, ToStr, and PushAttribute.
- **Parameters:** const char* name, double v
- **Returns:** void
- **Calls:** Putc, Write, PrintString, ToStr, PushAttribute
- **Variables:** buf

#### CloseElement
- **Intent:** The CloseElement function is used to close an HTML tag in a web document. It takes a boolean parameter to determine if the closing tag should be compacted. The function calls various other functions such as Pop, Write, Putc, and PrintSpace to ensure that all necessary elements are properly closed.
- **Parameters:** bool compactMode
- **Returns:** void
- **Calls:** Pop, Write, Putc, PrintSpace
- **Variables:** name

#### SealElementIfJustOpened
- **Intent:** SealElementIfJustOpened is a function that seals an element if it was just opened.
- **Parameters:** None
- **Returns:** void
- **Calls:** Putc
- **Variables:** None

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** const char* text, bool cdata
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** None

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** int64_t value
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** buf

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** uint64_t value
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** buf

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** int value
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** buf

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** unsigned value
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** buf

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** bool value
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** buf

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** float value
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** buf

#### PushText
- **Intent:** The PushText function is used to add text content to a document by calling various helper functions such as SealElementIfJustOpened, Write, PrintString, ToStr, and PushText. It processes the text in a deeply recursive manner, handling large files and adhering to partially-documented coding standards.
- **Parameters:** double value
- **Returns:** void
- **Calls:** SealElementIfJustOpened, Write, PrintString, ToStr, PushText
- **Variables:** buf

#### PushComment
- **Intent:** The PushComment function is used to add a new comment node to the XML document being prepared for writing. It takes a string parameter representing the comment content and does not return any value directly. The function relies on two other functions, PrepareForNewNode and Write, to manage the process of adding nodes and writing them to the XML file.
- **Parameters:** const char* comment
- **Returns:** void
- **Calls:** PrepareForNewNode, Write
- **Variables:** None

#### PushDeclaration
- **Intent:** The PushDeclaration function takes a pointer to a null-terminated string and uses it to declare a new node in a configuration file. It prepares the node for writing and then writes it to the configuration file using the 'PrepareForNewNode' and 'Write' functions, respectively. The size of this function is large due to its complexity and the need for multiple steps to set up the declaration properly. The code style is partially-documented, meaning that while some aspects of the function are well documented, others may require more explanation or comments for clarity.
- **Parameters:** const char* value
- **Returns:** void
- **Calls:** PrepareForNewNode, Write
- **Variables:** None

#### PushUnknown
- **Intent:** The function PushUnknown is used to prepare for a new node in the data structure, write its content to a stream, and then put a specific character on it. It takes an input string and uses several other functions within the context of parsing or processing unknown data types in a high-performance text editor.
- **Parameters:** const char* value
- **Returns:** void
- **Calls:** PrepareForNewNode, Write, Putc
- **Variables:** None

#### VisitEnter
- **Intent:** The VisitEnter function in the C++ code is designed to process XML elements and attributes. It checks for special entities, has a Byte Order Mark (BOM), pushes a header, and then performs several other operations like processing entities, handling BOMs, pushing headers, navigating parents, converting elements to strings, compacting mode, opening an element, getting the name of the element, pushing attributes, setting values, and moving to the next sibling.
- **Parameters:** const XMLDocument& doc
- **Returns:** bool
- **Calls:** ProcessEntities, HasBOM, PushHeader, Parent, ToElement, CompactMode, OpenElement, Name, PushAttribute, Value, Next
- **Variables:** None

#### VisitEnter
- **Intent:** The VisitEnter function in the C++ code is designed to process XML elements and attributes. It checks for special entities, has a Byte Order Mark (BOM), pushes a header, and then performs several other operations like processing entities, handling BOMs, pushing headers, navigating parents, converting elements to strings, compacting mode, opening an element, getting the name of the element, pushing attributes, setting values, and moving to the next sibling.
- **Parameters:** const XMLElement& element, const XMLAttribute* attribute
- **Returns:** bool
- **Calls:** ProcessEntities, HasBOM, PushHeader, Parent, ToElement, CompactMode, OpenElement, Name, PushAttribute, Value, Next
- **Variables:** parentElem, _compactMode, compactMode

#### VisitExit
- **Intent:** The VisitExit function takes a reference to an XML element and determines if it should be visited based on its specific attributes or content. It calls the CloseElement function to close any open elements before processing the current one, and uses the CompactMode flag to determine whether the function should compact the output data during its execution.
- **Parameters:** const XMLElement& element
- **Returns:** bool
- **Calls:** CloseElement, CompactMode
- **Variables:** None

#### Visit
- **Intent:** The 'Visit' function is a crucial part of parsing and handling XML data in C++. It processes an XMLUnknown object by calling other helper functions such as PushText, Value, CData, PushComment, PushDeclaration, and PushUnknown. This allows the program to extract and process various types of elements within the XML document, which is essential for applications that need to parse and manipulate structured data.
- **Parameters:** const XMLText& text
- **Returns:** bool
- **Calls:** PushText, Value, CData, PushComment, PushDeclaration, PushUnknown
- **Variables:** None

#### Visit
- **Intent:** The 'Visit' function is a crucial part of parsing and handling XML data in C++. It processes an XMLUnknown object by calling other helper functions such as PushText, Value, CData, PushComment, PushDeclaration, and PushUnknown. This allows the program to extract and process various types of elements within the XML document, which is essential for applications that need to parse and manipulate structured data.
- **Parameters:** const XMLComment& comment
- **Returns:** bool
- **Calls:** PushText, Value, CData, PushComment, PushDeclaration, PushUnknown
- **Variables:** None

#### Visit
- **Intent:** The 'Visit' function is a crucial part of parsing and handling XML data in C++. It processes an XMLUnknown object by calling other helper functions such as PushText, Value, CData, PushComment, PushDeclaration, and PushUnknown. This allows the program to extract and process various types of elements within the XML document, which is essential for applications that need to parse and manipulate structured data.
- **Parameters:** const XMLDeclaration& declaration
- **Returns:** bool
- **Calls:** PushText, Value, CData, PushComment, PushDeclaration, PushUnknown
- **Variables:** None

#### Visit
- **Intent:** The 'Visit' function is a crucial part of parsing and handling XML data in C++. It processes an XMLUnknown object by calling other helper functions such as PushText, Value, CData, PushComment, PushDeclaration, and PushUnknown. This allows the program to extract and process various types of elements within the XML document, which is essential for applications that need to parse and manipulate structured data.
- **Parameters:** const XMLUnknown& unknown
- **Returns:** bool
- **Calls:** PushText, Value, CData, PushComment, PushDeclaration, PushUnknown
- **Variables:** None

## Internal Call Relationships
- `StrPair -> Reset`
- `TransferTo -> Reset`
- `SetStr -> Reset`
- `ParseText -> Set`
- `ParseName -> IsNameStartChar`
- `ParseName -> IsNameChar`
- `ParseName -> Set`
- `CollapseWhitespace -> SkipWhiteSpace`
- `CollapseWhitespace -> IsWhiteSpace`
- `GetStr -> GetCharacterRef`
- `GetStr -> CollapseWhitespace`
- `GetCharacterRef -> ConvertUTF32ToUTF8`
- `ToStr -> TIXML_SNPRINTF`
- `ToInt -> IsPrefixHex`
- `ToUnsigned -> IsPrefixHex`
- `ToBool -> ToInt`
- `ToBool -> StringEqual`
- `ToInt64 -> IsPrefixHex`
- `ToUnsigned64 -> IsPrefixHex`
- `Identify -> SkipWhiteSpace`
- `Identify -> StringEqual`
- `Identify -> SetCData`
- `Identify -> WhitespaceMode`
- `Accept -> VisitEnter`
- `Accept -> FirstChild`
- `Accept -> NextSibling`
- `Accept -> Accept`
- `Accept -> VisitExit`
- `Accept -> Visit`
- `XMLNode -> DeleteChildren`
- `XMLNode -> Unlink`
- `ChildElementCount -> FirstChildElement`
- `ChildElementCount -> NextSiblingElement`
- `Value -> ToDocument`
- `Value -> GetStr`
- `SetValue -> SetInternedStr`
- `SetValue -> SetStr`
- `DeepClone -> ShallowClone`
- `DeepClone -> FirstChild`
- `DeepClone -> NextSibling`
- `DeepClone -> DeepClone`
- `DeepClone -> InsertEndChild`
- `DeleteChildren -> DeleteChild`
- `DeleteChild -> Unlink`
- `DeleteChild -> DeleteNode`
- `InsertEndChild -> InsertChildPreamble`
- `InsertFirstChild -> InsertChildPreamble`
- `InsertAfterChild -> InsertEndChild`
- `InsertAfterChild -> InsertChildPreamble`
- `FirstChildElement -> ToElementWithName`
- `LastChildElement -> ToElementWithName`
- `NextSiblingElement -> ToElementWithName`
- `PreviousSiblingElement -> ToElementWithName`
- `ParseDeep -> Error`
- `ParseDeep -> Identify`
- `ParseDeep -> ParseDeep`
- `ParseDeep -> DeleteNode`
- `ParseDeep -> SetError`
- `ParseDeep -> ToDeclaration`
- `ParseDeep -> ToDocument`
- `ParseDeep -> FirstChild`
- `ParseDeep -> LastChild`
- `ParseDeep -> Value`
- `ParseDeep -> ToElement`
- `ParseDeep -> ClosingType`
- `ParseDeep -> TransferTo`
- `ParseDeep -> SetTracked`
- `ParseDeep -> Empty`
- `ParseDeep -> StringEqual`
- `ParseDeep -> GetStr`
- `ParseDeep -> Name`
- `ParseDeep -> InsertEndChild`
- `ParseDeep -> CData`
- `ParseDeep -> ParseText`
- `ParseDeep -> ProcessEntities`
- `ParseDeep -> WhitespaceMode`
- `ParseDeep -> ParseName`
- `ParseDeep -> SkipWhiteSpace`
- `ParseDeep -> ParseAttributes`
- `DeleteNode -> ToDocument`
- `DeleteNode -> MarkInUse`
- `DeleteNode -> DeleteChild`
- `DeleteNode -> SetTracked`
- `DeleteNode -> DeleteNode`
- `InsertChildPreamble -> Unlink`
- `InsertChildPreamble -> MarkInUse`
- `InsertChildPreamble -> SetTracked`
- `ToElementWithName -> ToElement`
- `ToElementWithName -> StringEqual`
- `ToElementWithName -> Name`
- `ShallowClone -> NewText`
- `ShallowClone -> Value`
- `ShallowClone -> SetCData`
- `ShallowClone -> CData`
- `ShallowClone -> NewComment`
- `ShallowClone -> NewDeclaration`
- `ShallowClone -> NewUnknown`
- `ShallowClone -> NewElement`
- `ShallowClone -> FirstAttribute`
- `ShallowClone -> Next`
- `ShallowClone -> SetAttribute`
- `ShallowClone -> Name`
- `ShallowEqual -> ToText`
- `ShallowEqual -> StringEqual`
- `ShallowEqual -> Value`
- `ShallowEqual -> ToComment`
- `ShallowEqual -> ToDeclaration`
- `ShallowEqual -> ToUnknown`
- `ShallowEqual -> ToElement`
- `ShallowEqual -> Name`
- `ShallowEqual -> FirstAttribute`
- `ShallowEqual -> Next`
- `Name -> GetStr`
- `SetName -> SetStr`
- `QueryIntValue -> ToInt`
- `QueryIntValue -> Value`
- `QueryUnsignedValue -> ToUnsigned`
- `QueryUnsignedValue -> Value`
- `QueryInt64Value -> ToInt64`
- `QueryInt64Value -> Value`
- `QueryUnsigned64Value -> ToUnsigned64`
- `QueryUnsigned64Value -> Value`
- `QueryBoolValue -> ToBool`
- `QueryBoolValue -> Value`
- `QueryFloatValue -> ToFloat`
- `QueryFloatValue -> Value`
- `QueryDoubleValue -> ToDouble`
- `QueryDoubleValue -> Value`
- `SetAttribute -> SetStr`
- `SetAttribute -> ToStr`
- `XMLElement -> DeleteAttribute`
- `FindAttribute -> StringEqual`
- `FindAttribute -> Name`
- `Attribute -> FindAttribute`
- `Attribute -> StringEqual`
- `Attribute -> Value`
- `IntAttribute -> QueryIntAttribute`
- `UnsignedAttribute -> QueryUnsignedAttribute`
- `Int64Attribute -> QueryInt64Attribute`
- `Unsigned64Attribute -> QueryUnsigned64Attribute`
- `BoolAttribute -> QueryBoolAttribute`
- `DoubleAttribute -> QueryDoubleAttribute`
- `FloatAttribute -> QueryFloatAttribute`
- `GetText -> FirstChild`
- `GetText -> ToComment`
- `GetText -> NextSibling`
- `GetText -> ToText`
- `GetText -> Value`
- `SetText -> FirstChild`
- `SetText -> ToText`
- `SetText -> SetValue`
- `SetText -> NewText`
- `SetText -> GetDocument`
- `SetText -> InsertFirstChild`
- `SetText -> ToStr`
- `SetText -> SetText`
- `QueryIntText -> FirstChild`
- `QueryIntText -> ToText`
- `QueryIntText -> Value`
- `QueryIntText -> ToInt`
- `QueryUnsignedText -> FirstChild`
- `QueryUnsignedText -> ToText`
- `QueryUnsignedText -> Value`
- `QueryUnsignedText -> ToUnsigned`
- `QueryInt64Text -> FirstChild`
- `QueryInt64Text -> ToText`
- `QueryInt64Text -> Value`
- `QueryInt64Text -> ToInt64`
- `QueryUnsigned64Text -> FirstChild`
- `QueryUnsigned64Text -> ToText`
- `QueryUnsigned64Text -> Value`
- `QueryUnsigned64Text -> ToUnsigned64`
- `QueryBoolText -> FirstChild`
- `QueryBoolText -> ToText`
- `QueryBoolText -> Value`
- `QueryBoolText -> ToBool`
- `QueryDoubleText -> FirstChild`
- `QueryDoubleText -> ToText`
- `QueryDoubleText -> Value`
- `QueryDoubleText -> ToDouble`
- `QueryFloatText -> FirstChild`
- `QueryFloatText -> ToText`
- `QueryFloatText -> Value`
- `QueryFloatText -> ToFloat`
- `IntText -> QueryIntText`
- `UnsignedText -> QueryUnsignedText`
- `Int64Text -> QueryInt64Text`
- `Unsigned64Text -> QueryUnsigned64Text`
- `BoolText -> QueryBoolText`
- `DoubleText -> QueryDoubleText`
- `FloatText -> QueryFloatText`
- `FindOrCreateAttribute -> StringEqual`
- `FindOrCreateAttribute -> Name`
- `FindOrCreateAttribute -> CreateAttribute`
- `FindOrCreateAttribute -> SetName`
- `DeleteAttribute -> StringEqual`
- `DeleteAttribute -> Name`
- `DeleteAttribute -> DeleteAttribute`
- `ParseAttributes -> SkipWhiteSpace`
- `ParseAttributes -> SetError`
- `ParseAttributes -> Name`
- `ParseAttributes -> IsNameStartChar`
- `ParseAttributes -> CreateAttribute`
- `ParseAttributes -> ParseDeep`
- `ParseAttributes -> ProcessEntities`
- `ParseAttributes -> Attribute`
- `ParseAttributes -> DeleteAttribute`
- `CreateAttribute -> ItemSize`
- `CreateAttribute -> Alloc`
- `CreateAttribute -> SetTracked`
- `InsertNewChildElement -> NewElement`
- `InsertNewChildElement -> InsertEndChild`
- `InsertNewComment -> NewComment`
- `InsertNewComment -> InsertEndChild`
- `InsertNewText -> NewText`
- `InsertNewText -> InsertEndChild`
- `InsertNewDeclaration -> NewDeclaration`
- `InsertNewDeclaration -> InsertEndChild`
- `InsertNewUnknown -> NewUnknown`
- `InsertNewUnknown -> InsertEndChild`
- `XMLDocument -> Clear`
- `MarkInUse -> Size`
- `MarkInUse -> SwapRemove`
- `Clear -> DeleteChildren`
- `Clear -> Size`
- `Clear -> DeleteNode`
- `Clear -> Error`
- `Clear -> ClearError`
- `Clear -> Trace`
- `Clear -> CurrentAllocs`
- `Clear -> Untracked`
- `DeepCopy -> Clear`
- `DeepCopy -> FirstChild`
- `DeepCopy -> NextSibling`
- `DeepCopy -> InsertEndChild`
- `DeepCopy -> DeepClone`
- `NewElement -> SetName`
- `NewComment -> SetValue`
- `NewText -> SetValue`
- `NewDeclaration -> SetValue`
- `NewUnknown -> SetValue`
- `LoadFile -> SetError`
- `LoadFile -> Clear`
- `LoadFile -> callfopen`
- `LoadFile -> LoadFile`
- `LoadFile -> Parse`
- `SaveFile -> SetError`
- `SaveFile -> callfopen`
- `SaveFile -> SaveFile`
- `SaveFile -> ClearError`
- `SaveFile -> Print`
- `Parse -> Clear`
- `Parse -> SetError`
- `Parse -> Parse`
- `Parse -> Error`
- `Parse -> DeleteChildren`
- `Parse -> NoChildren`
- `Parse -> SkipWhiteSpace`
- `Parse -> ReadBOM`
- `Parse -> ParseDeep`
- `Print -> Accept`
- `Print -> TIXML_VSCPRINTF`
- `Print -> Size`
- `Print -> PushArr`
- `Print -> TIXML_VSNPRINTF`
- `ClearError -> Reset`
- `SetError -> Reset`
- `SetError -> TIXML_SNPRINTF`
- `SetError -> ErrorIDToName`
- `SetError -> TIXML_VSNPRINTF`
- `SetError -> SetStr`
- `ErrorStr -> Empty`
- `ErrorStr -> GetStr`
- `PrintError -> ErrorStr`
- `ErrorName -> ErrorIDToName`
- `PushDepth -> SetError`
- `XMLPrinter -> Push`
- `Write -> PushArr`
- `Putc -> PushArr`
- `PrintSpace -> Write`
- `PrintString -> Write`
- `PrintString -> Putc`
- `PushHeader -> Write`
- `PushHeader -> PushDeclaration`
- `PrepareForNewNode -> SealElementIfJustOpened`
- `PrepareForNewNode -> PrintSpace`
- `PrepareForNewNode -> Putc`
- `OpenElement -> PrepareForNewNode`
- `OpenElement -> Push`
- `OpenElement -> Write`
- `PushAttribute -> Putc`
- `PushAttribute -> Write`
- `PushAttribute -> PrintString`
- `PushAttribute -> ToStr`
- `PushAttribute -> PushAttribute`
- `CloseElement -> Pop`
- `CloseElement -> Write`
- `CloseElement -> Putc`
- `CloseElement -> PrintSpace`
- `SealElementIfJustOpened -> Putc`
- `PushText -> SealElementIfJustOpened`
- `PushText -> Write`
- `PushText -> PrintString`
- `PushText -> ToStr`
- `PushText -> PushText`
- `PushComment -> PrepareForNewNode`
- `PushComment -> Write`
- `PushDeclaration -> PrepareForNewNode`
- `PushDeclaration -> Write`
- `PushUnknown -> PrepareForNewNode`
- `PushUnknown -> Write`
- `PushUnknown -> Putc`
- `VisitEnter -> ProcessEntities`
- `VisitEnter -> HasBOM`
- `VisitEnter -> PushHeader`
- `VisitEnter -> Parent`
- `VisitEnter -> ToElement`
- `VisitEnter -> CompactMode`
- `VisitEnter -> OpenElement`
- `VisitEnter -> Name`
- `VisitEnter -> PushAttribute`
- `VisitEnter -> Value`
- `VisitEnter -> Next`
- `VisitExit -> CloseElement`
- `VisitExit -> CompactMode`
- `Visit -> PushText`
- `Visit -> Value`
- `Visit -> CData`
- `Visit -> PushComment`
- `Visit -> PushDeclaration`
- `Visit -> PushUnknown`

## Entry Points
> These functions are never called from anywhere in the project.

- `ChildElementCount`
- `InsertNewChildElement`
- `InsertNewComment`
- `InsertNewText`
- `InsertNewDeclaration`
- `InsertNewUnknown`

## Exported Functions
> Not called within this file but used by other files in the project.

- `SetBoolSerialization`
- `XMLComment`
- `XMLDeclaration`
- `XMLUnknown`
- `PopDepth`
- `StrPair`
- `XMLNode`
- `InsertAfterChild`
- `LastChildElement`
- `PreviousSiblingElement`
- `ShallowEqual`
- `QueryIntValue`
- `QueryUnsignedValue`
- `QueryInt64Value`
- `QueryUnsigned64Value`
- `QueryBoolValue`
- `QueryFloatValue`
- `QueryDoubleValue`
- `XMLElement`
- `IntAttribute`
- `UnsignedAttribute`
- `Int64Attribute`
- `Unsigned64Attribute`
- `BoolAttribute`
- `DoubleAttribute`
- `FloatAttribute`
- `GetText`
- `IntText`
- `UnsignedText`
- `Int64Text`
- `Unsigned64Text`
- `BoolText`
- `DoubleText`
- `FloatText`
- `FindOrCreateAttribute`
- `XMLDocument`
- `DeepCopy`
- `PrintError`
- `ErrorName`
- `PushDepth`
- `XMLPrinter`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `Value` — called by 21 function(s)
- `FirstChild` — called by 13 function(s)
- `ToText` — called by 10 function(s)
- `Write` — called by 10 function(s)
- `StringEqual` — called by 9 function(s)

## Recursive Functions
> These functions call themselves directly.

- `Accept` — calls itself directly
- `DeepClone` — calls itself directly
- `DeleteNode` — calls itself directly
- `ParseDeep` — calls itself directly
- `DeleteAttribute` — calls itself directly
- `SetText` — calls itself directly
- `LoadFile` — calls itself directly
- `Parse` — calls itself directly
- `SaveFile` — calls itself directly
- `PushAttribute` — calls itself directly
- `PushText` — calls itself directly

## Circular Call Warnings
> These functions form mutual or chain circular call chains.

- `ParseDeep → ParseAttributes`
- `DeleteNode → DeleteChild`

## Longest Execution Path
- `ChildElementCount → FirstChildElement → ToElementWithName → Name → GetStr → CollapseWhitespace → SkipWhiteSpace`

