# xmltest.cpp

**Path:** `xmltest.cpp`

**Language:** C++

## Imports
- `#include "tinyxml2.h"`
- `#include <cerrno>`
- `#include <cstdlib>`
- `#include <cstring>`
- `#include <ctime>`
- `#include <crtdbg.h>`
- `#include <windows.h>`
- `#include <sys/stat.h>`
- `#include <sys/types.h>`
- `using namespace tinyxml2;`
- `using namespace std;`

## Functions

### Module-level Functions

#### XMLTest
- **Intent:** EXACTLY XMLTest initializes a new XMLTest instance.
- **Parameters:** const char* testString, const char* expected, const char* found, bool echo=true, bool extraNL=false
- **Returns:** bool
- **Calls:** XMLTest, ErrorIDToName, ToStr
- **Variables:** pass

#### XMLTest
- **Intent:** EXACTLY XMLTest initializes a new XMLTest instance.
- **Parameters:** const char* testString, XMLError expected, XMLError found, bool echo = true, bool extraNL = false
- **Returns:** bool
- **Calls:** XMLTest, ErrorIDToName, ToStr
- **Variables:** None

#### XMLTest
- **Intent:** EXACTLY XMLTest initializes a new XMLTest instance.
- **Parameters:** const char* testString, bool expected, bool found, bool echo = true, bool extraNL = false
- **Returns:** bool
- **Calls:** XMLTest, ErrorIDToName, ToStr
- **Variables:** None

#### XMLTest
- **Intent:** EXACTLY XMLTest initializes a new XMLTest instance.
- **Parameters:** const char* testString, T expected, T found, bool echo=true
- **Returns:** bool
- **Calls:** XMLTest, ErrorIDToName, ToStr
- **Variables:** pass, expectedAsString, foundAsString

#### NullLineEndings
- **Intent:** EXACTLY NullLineEndings removes any trailing null characters from the provided character array.
- **Parameters:** char* p
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### example_1
- **Intent:** EXACTLY example_1 returns an integer based on the loaded file content.
- **Parameters:** None
- **Returns:** int
- **Calls:** LoadFile, ErrorID
- **Variables:** doc

#### example_2
- **Intent:** EXACTLY example_2 parses the XML string and returns an error status.
- **Parameters:** None
- **Returns:** int
- **Calls:** Parse, ErrorID
- **Variables:** xml, doc

#### example_3
- **Intent:** EXACTLY example_3 demonstrates how to traverse an XML tree structure and extract text values.
- **Parameters:** None
- **Returns:** int
- **Calls:** Parse, FirstChildElement, GetText, ToText, FirstChild, Value, ErrorID
- **Variables:** xml, doc, titleElement, title, textNode

#### example_4
- **Intent:** EXACTLY example_4 processes an XML document by querying integer attributes and texts.
- **Parameters:** None
- **Returns:** bool
- **Calls:** Parse, FirstChildElement, QueryIntAttribute, QueryIntText, Error
- **Variables:** xml, doc, v0, v1, attributeApproachElement, textApproachElement

#### main
- **Intent:** EXACTLY main is the entry point for the program, initializing various components including XML parsing functions.
- **Parameters:** int argc, const char ** argv
- **Returns:** int
- **Calls:** XMLTest, LoadFile, ErrorID, example_1, example_2, example_3, example_4, Parse, Error, Print, NewElement, InsertEndChild, InsertAfterChild, FirstChildElement, InsertFirstChild, SetAttribute, NewComment, SetUserData, NewText, Value, FirstChild, Attribute, IntAttribute, LastChildElement, ToText, GetUserData, DeleteChild, DeleteNode, DeleteAttribute, BoolAttribute, QueryIntAttribute, CStr, SaveFile, PrintError, ToDeclaration, ToUnknown, NextSibling, GetText, LastChild, ErrorStr, QueryDoubleAttribute, DoubleAttribute, QueryAttribute, NullLineEndings, RootElement, SetText, QueryUnsignedAttribute, QueryStringAttribute, UnsignedAttribute, QueryInt64Attribute, Int64Attribute, QueryUnsigned64Attribute, Unsigned64Attribute, QueryBoolAttribute, SetBoolSerialization, QueryFloatAttribute, FloatAttribute, QueryInt64Text, QueryUnsigned64Text, OpenElement, PushAttribute, CloseElement, FindAttribute, IntValue, UnsignedValue, Int64Value, Unsigned64Value, BoolValue, DoubleValue, PushDeclaration, PushText, PushComment, IntText, UnsignedText, Int64Text, Unsigned64Text, FloatText, DoubleText, BoolText, ToComment, Accept, Name, ShallowClone, ShallowEqual, DeepClone, DeepCopy, FirstAttribute, Next, NextSiblingElement, ToElement, XMLConstHandle, NewDeclaration, SetBOM, CStrSize, PreviousSiblingElement, QueryIntText, QueryUnsignedText, QueryFloatText, QueryDoubleText, QueryBoolText, NoChildren, Clear, ErrorName, HasBOM, GetDocument, ErrorIDToName, TestParseError, TestStringLines, TestFileLines
- **Variables:** _CrtDumpMemoryLeaks, leaksOnStart, doc, clock, startTime, loadTime, errorID, deleteTime, fopen, fp, test, i, element1, element2, root, newElement, first, firstAfterInsertion, last, lastAfterInsertion, middle, middleAfterInsertion, element, sub, dummyInitialValue, dummyValue, comment, defaultIntValue, replacementIntValue, value1, value2, result, streamer, doc2, error, errorStr, str, ele, iVal, dVal, answer, cStr, queryResult, correctValue, russianElementName, russianText, text, roundTripOkay, saved, verify, verifyBuf, savedBuf, BIG, BIG_POS, v, printerfp, printer, cdoc, attrib, fp1, text_value, int_value, unsigned_value, int64_t_value, uint64_t_value, float_value, double_value, bool_value, comment_value, declaration, declaration_value, parent, childText0, childText1, childNode0, childNode1, passages, psg, context, expected, textFilePath, textfile, acceptResult, buf, doctype, decl, xml, e0, e1, c0, c1, count, pub, clone, node, copy, a, b, printer1, printer2, subElement, clonedSubElement, xml0, xml1, xml2, doc0, doc1, ele0, ele1, equal, docH, pointElement, test1, test2, test3, test4, test5, test6, PlaylistNode, PropertyNode, ElementPlaylist, pre, ElementBlank, next, ElementEntry, intValue, unsignedValue, floatValue, doubleValue, boolValue, COLLAPSE_WHITESPACE, xmlDoc, PRESERVE_WHITESPACE, PEDANTIC_WHITESPACE, xml_bom_preservation, xmlInsideTwo, xmlAfterOne, xmlAfterTwo, subtree, two, one, printer3, printer4, xmlText, pRoot, unlinkedRoot, linkedRoot, xml3, xml4, validXml, name, TESTS, err, playlist, elementName, entry, todelete, blank, nProperty, p, tester, value, value3, value4, value5, testText, defaultPrinter, defaultOutput, foundTextWithUnescapedApos, parsingDoc, customPrinter, customOutput, start, perfFP, ftell, size, mem, fread, bytesRead, cstart, parseDreamXmlFailed, COUNT, cend, TINYXML2_DEBUG, note, duration, diffMemState, leaksBeforeExit


### TestUtil

#### TestUtil
- **Intent:** EXACTLY TestUtil defines a utility class with no constructor.
- **Parameters:** None
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### TestParseError
- **Intent:** EXACTLY TestParseError tests for parse errors in the provided string against expected errors.
- **Parameters:** const char *testString, const char *docStr, XMLError expected_error, int expectedLine
- **Returns:** void
- **Calls:** Parse, XMLTest, ErrorID, Error
- **Variables:** doc, parseError

#### TestStringLines
- **Intent:** EXACTLY TestStringLines validates if each line of text matches the expected lines.
- **Parameters:** const char *testString, const char *docStr, const char *expectedLines
- **Returns:** void
- **Calls:** Parse, XMLTest, Error, TestDocLines
- **Variables:** doc

#### TestFileLines
- **Intent:** EXACTLY TestFileLines checks if the content of a file matches expected lines.
- **Parameters:** const char *testString, const char *file_name, const char *expectedLines
- **Returns:** void
- **Calls:** LoadFile, XMLTest, Error, TestDocLines
- **Variables:** doc

#### Push
- **Intent:** EXACTLY Push pushes an element or attribute to a stack for later processing.
- **Parameters:** char type, int lineNum
- **Returns:** void
- **Calls:** Push
- **Variables:** None

#### VisitEnter
- **Intent:** EXACTLY Visit processes different types of XML elements, such as declarations, text, comments, and unknowns.
- **Parameters:** const XMLDocument& doc
- **Returns:** bool
- **Calls:** Push, GetLineNum, Next
- **Variables:** None

#### VisitEnter
- **Intent:** EXACTLY Visit processes different types of XML elements, such as declarations, text, comments, and unknowns.
- **Parameters:** const XMLElement& element, const XMLAttribute* firstAttribute
- **Returns:** bool
- **Calls:** Push, GetLineNum, Next
- **Variables:** firstAttribute, attr

#### Visit
- **Intent:** EXACTLY Visit processes XML unknown nodes and their contents.
- **Parameters:** const XMLDeclaration& declaration
- **Returns:** bool
- **Calls:** Push, GetLineNum
- **Variables:** None

#### Visit
- **Intent:** EXACTLY Visit processes XML unknown nodes and their contents.
- **Parameters:** const XMLText& text
- **Returns:** bool
- **Calls:** Push, GetLineNum
- **Variables:** None

#### Visit
- **Intent:** EXACTLY Visit processes XML unknown nodes and their contents.
- **Parameters:** const XMLComment& comment
- **Returns:** bool
- **Calls:** Push, GetLineNum
- **Variables:** None

#### Visit
- **Intent:** EXACTLY Visit processes XML unknown nodes and their contents.
- **Parameters:** const XMLUnknown& unknown
- **Returns:** bool
- **Calls:** Push, GetLineNum
- **Variables:** None

#### TestDocLines
- **Intent:** EXACTLY TestDocLines compares the parsed document against expected lines, including comments and whitespace handling.
- **Parameters:** const char *testString, XMLDocument &doc, const char *expectedLines
- **Returns:** void
- **Calls:** Clear, Accept, XMLTest, Push, Mem
- **Variables:** acceptResult

## Internal Call Relationships
- `XMLTest -> XMLTest`
- `XMLTest -> ErrorIDToName`
- `XMLTest -> ToStr`
- `example_1 -> LoadFile`
- `example_1 -> ErrorID`
- `example_2 -> Parse`
- `example_2 -> ErrorID`
- `example_3 -> Parse`
- `example_3 -> FirstChildElement`
- `example_3 -> GetText`
- `example_3 -> ToText`
- `example_3 -> FirstChild`
- `example_3 -> Value`
- `example_3 -> ErrorID`
- `example_4 -> Parse`
- `example_4 -> FirstChildElement`
- `example_4 -> QueryIntAttribute`
- `example_4 -> QueryIntText`
- `example_4 -> Error`
- `main -> XMLTest`
- `main -> LoadFile`
- `main -> ErrorID`
- `main -> example_1`
- `main -> example_2`
- `main -> example_3`
- `main -> example_4`
- `main -> Parse`
- `main -> Error`
- `main -> Print`
- `main -> NewElement`
- `main -> InsertEndChild`
- `main -> InsertAfterChild`
- `main -> FirstChildElement`
- `main -> InsertFirstChild`
- `main -> SetAttribute`
- `main -> NewComment`
- `main -> SetUserData`
- `main -> NewText`
- `main -> Value`
- `main -> FirstChild`
- `main -> Attribute`
- `main -> IntAttribute`
- `main -> LastChildElement`
- `main -> ToText`
- `main -> GetUserData`
- `main -> DeleteChild`
- `main -> DeleteNode`
- `main -> DeleteAttribute`
- `main -> BoolAttribute`
- `main -> QueryIntAttribute`
- `main -> CStr`
- `main -> SaveFile`
- `main -> PrintError`
- `main -> ToDeclaration`
- `main -> ToUnknown`
- `main -> NextSibling`
- `main -> GetText`
- `main -> LastChild`
- `main -> ErrorStr`
- `main -> QueryDoubleAttribute`
- `main -> DoubleAttribute`
- `main -> QueryAttribute`
- `main -> NullLineEndings`
- `main -> RootElement`
- `main -> SetText`
- `main -> QueryUnsignedAttribute`
- `main -> QueryStringAttribute`
- `main -> UnsignedAttribute`
- `main -> QueryInt64Attribute`
- `main -> Int64Attribute`
- `main -> QueryUnsigned64Attribute`
- `main -> Unsigned64Attribute`
- `main -> QueryBoolAttribute`
- `main -> SetBoolSerialization`
- `main -> QueryFloatAttribute`
- `main -> FloatAttribute`
- `main -> QueryInt64Text`
- `main -> QueryUnsigned64Text`
- `main -> OpenElement`
- `main -> PushAttribute`
- `main -> CloseElement`
- `main -> FindAttribute`
- `main -> IntValue`
- `main -> UnsignedValue`
- `main -> Int64Value`
- `main -> Unsigned64Value`
- `main -> BoolValue`
- `main -> DoubleValue`
- `main -> PushDeclaration`
- `main -> PushText`
- `main -> PushComment`
- `main -> IntText`
- `main -> UnsignedText`
- `main -> Int64Text`
- `main -> Unsigned64Text`
- `main -> FloatText`
- `main -> DoubleText`
- `main -> BoolText`
- `main -> ToComment`
- `main -> Accept`
- `main -> Name`
- `main -> ShallowClone`
- `main -> ShallowEqual`
- `main -> DeepClone`
- `main -> DeepCopy`
- `main -> FirstAttribute`
- `main -> Next`
- `main -> NextSiblingElement`
- `main -> ToElement`
- `main -> XMLConstHandle`
- `main -> NewDeclaration`
- `main -> SetBOM`
- `main -> CStrSize`
- `main -> PreviousSiblingElement`
- `main -> QueryIntText`
- `main -> QueryUnsignedText`
- `main -> QueryFloatText`
- `main -> QueryDoubleText`
- `main -> QueryBoolText`
- `main -> NoChildren`
- `main -> Clear`
- `main -> ErrorName`
- `main -> HasBOM`
- `main -> GetDocument`
- `main -> ErrorIDToName`
- `main -> TestParseError`
- `main -> TestStringLines`
- `main -> TestFileLines`
- `TestParseError -> Parse`
- `TestParseError -> XMLTest`
- `TestParseError -> ErrorID`
- `TestParseError -> Error`
- `TestStringLines -> Parse`
- `TestStringLines -> XMLTest`
- `TestStringLines -> Error`
- `TestStringLines -> TestDocLines`
- `TestFileLines -> LoadFile`
- `TestFileLines -> XMLTest`
- `TestFileLines -> Error`
- `TestFileLines -> TestDocLines`
- `Push -> Push`
- `VisitEnter -> Push`
- `VisitEnter -> GetLineNum`
- `VisitEnter -> Next`
- `Visit -> Push`
- `Visit -> GetLineNum`
- `TestDocLines -> Clear`
- `TestDocLines -> Accept`
- `TestDocLines -> XMLTest`
- `TestDocLines -> Push`
- `TestDocLines -> Mem`

## Entry Points
> These functions are never called from anywhere in the project.

- `main`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `TestUtil` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `VisitEnter`
- `Visit`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `XMLTest` — called by 6 function(s)
- `Parse` — called by 6 function(s)
- `ErrorID` — called by 5 function(s)
- `Error` — called by 5 function(s)
- `Push` — called by 4 function(s)

## Recursive Functions
> These functions call themselves directly.

- `XMLTest` — calls itself directly
- `Push` — calls itself directly

## Longest Execution Path
- `main → TestStringLines → TestDocLines → Push`

