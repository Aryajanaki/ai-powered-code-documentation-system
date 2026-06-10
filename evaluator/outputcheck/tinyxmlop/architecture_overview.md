# Architecture Overview

## Summary
XMLPrinterHTML5 is a class used for generating HTML content from an XML structure. TestUtil contains utility functions for testing and validating data. import re: Regular expressions are used for text processing. import sys: System-specific parameters and functions. import optparse: Parsing command-line options. include "tinyxml2.h": Header file for the TinyXML2 library, commonly used for parsing XML files. include <new>: Standard C++ library for memory management. include <stddef.h>,    include <stdarg.h>,    include <cstddef>,    include <cstdarg>,    include <ctype.h>: Common header file for character handling functions. Cross-file calls: The XMLPrinterHTML5 class interacts with other classes and modules through various methods and properties, such as Reset, SetStr, ParseText, IsPrefixHex, etc., while the TestUtil class uses utility functions like ConvertUTF32ToUTF8 to handle UTF-8 encoding. CollapseWhitespace is a method used to remove extra whitespace from strings in the XMLPrinterHTML5 class, ensuring that the output is clean and well-formatted for HTML documents The all_0.js file contains the All_0 class. The all_1.js file contains the All_1 class. The all_10.js file contains the All_10 class. The all_11.js file contains the All_11 class. The all_12.js file contains the All_12 class. The all_13.js file contains the All_13 class. The all_14.js file contains the All_14 class. The all_2.js file contains the All_2 class. The all_3.js file contains the All_3 class. The all_4.js file contains the All_4 class. The all_5.js file contains the All_5 class. The all_6.js file contains the All_6 class. The all_7.js file contains the All_7 class. The all_8.js file contains the All_8 class. The all_9.js file contains the All_9 class. The all_a.js file contains the All_A class. The all_b.js file contains the All_B class. The all_c.js file contains the All_C class. The all_d.js file contains the All_D class. The all_e.js file contains the All_E class. The all_f.js file contains the All_F class. The classes_0.js file contains the Classes_0 class. The clipboard.js file contains the Clipboard class. The cookie.js file contains the Cookie class. The dynsections.js file contains the Dynsections class. The functions_0.js file contains the Functions_0 class. The functions_1.js file contains the Functions_1 class. The functions_10.js file contains the Functions_10 class. The functions_11.js file contains the Functions_11 class. The functions_12.js file contains the Functions_12 class. The functions_13.js file contains the Functions_13 class. The functions_2.js file contains the Functions_2 class. The functions_3.js file contains the Functions_3 class. The functions_4.js file contains the Functions_4 class. The functions_5.js file contains the Functions_5 class. The functions_6.js file contains the Functions_6 class. The functions_7.js file contains the Functions_7 class. The functions_8.js file contains the Functions_8 class. The functions_9.js file contains the Functions_9 class. The functions_a.js file contains the Functions_A class. The functions_b.js file contains the Functions_B class. The functions_c.js file contains the Functions_C class. The functions_d.js file contains the Functions_D class. The functions_e.js file contains the Functions_E class. The functions_f.js file contains the Functions_F class. The html5-printer.cpp file contains the Html5-Printer class. The jquery.js file contains the Jquery class. The menu.js file contains the Menu class. The menudata.js file contains the Menudata class. The pages_0.js file contains the Pages_0 class. The pages_1.js file contains the Pages_1 class. The pages_2.js file contains the Pages_2 class. The pages_3.js file contains the Pages_3 class. The pages_4.js file contains the Pages_4 class. The pages_5.js file contains the Pages_5 class. The pages_6.js file contains the Pages_6 class. The pages_7.js file contains the Pages_7 class. The pages_8.js file contains the Pages_8 class. The pages_9.js file contains the Pages_9 class. The pages_a.js file contains the Pages_A class. The pages_b.js file contains the Pages_B class. The pages_c.js file contains the Pages_C class. The search.js file contains the Search class. The searchdata.js file contains the Searchdata class. The setversion.py file contains the Setversion class. The xmltest.cpp file contains the Xmltest class.

## Component Responsibilities

### html5-printer.cpp
- **Classes:** XMLPrinterHTML5
- **Functions (4):** XMLPrinterHTML5, CloseElement, isVoidElement, main
- **Imports:** `#include "../tinyxml2.h"`, `#include <iostream>`, `using namespace tinyxml2;`

### clipboard.js
- **Functions (10):** clipboard_title, clipboard_icon, clipboard_successIcon, clipboard_successDuration, fragments, clipboard_div, content, node, text, clipboard_icon

### cookie.js
- **Functions (11):** Cookie, readSetting, val, myCookie, index, valStart, valEnd, writeSetting, date, expiration, eraseSetting

### dynsections.js
- **Functions (21):** dynsection, base, summary, content, trigger, src, currentRow, rows, re, childRows, currentRowSpans, currentRowSpans, childRowsSpans, rows, img, src, codefold, id, start, end, line

### jquery.js
- **Functions (141):** se, ue, le, ce, fe, pe, de, he, ge, ve, ye, me, xe, be, we, Te, Ce, Ee, ee, ae, se, ue, le, ce, ge, ve, ye, me, xe, be, we, Te, Ce, Ee, Se, ke, je, De, qe, Le, He, Oe, Pe, We, Fe, Be, ze, Ue, Ye, Qe, Je, Ke, Ze, ot, at, st, ut, lt, ct, pt, ht, gt, vt, yt, mt, bt, Ct, At, Nt, It, Wt, Ft, Bt, _t, Xt, Vt, $document, DATA_DISPLAYCONTROLLER, session, Collision, targetElements, $this, displayController, CSSCoordinates, me, DisplayController, hoverTimer, openTooltip, closeTooltip, checkForIntent, xDifference, cancelTimer, cancelClose, closeAnyDelayed, repositionTooltip, PlacementCalculator, computePlacementCoords, placementBase, getHtmlPlacement, objectOffset, getSvgPlacement, svgElement, pushPlacement, TooltipController, placementCalculator, beginShowTip, showTip, tipContent, target, hideTip, coords, positionTipOnCursor, tipWidth, positionTipOnElement, priorityList, collisions, placeTooltip, iterationCount, closeDesyncedTip, isDesynced, isSvgElement, isMouseEvent, initTracking, getViewportDimensions, trackResize, trackScroll, trackMouse, isMouseOver, elementPosition, getTooltipContent, tipText, getViewportCollisions, viewportTop, countFlags, count, initMouseDetection, isTouchEvent, getEventsNS, menuTrees, args, dataOpts

### menu.js
- **Functions (16):** initMenu, makeTree, result, url, link, searchBoxHtml, $mainMenuState, prevWidth, initResizableIfExists, $menu, options, $menu, $menu, resetState, $menu, newWidth

### menudata.js
- **Functions (1):** menudata

### all_0.js
- **Functions (1):** searchData

### all_1.js
- **Functions (1):** searchData

### all_10.js
- **Functions (1):** searchData

### all_11.js
- **Functions (1):** searchData

### all_12.js
- **Functions (1):** searchData

### all_13.js
- **Functions (1):** searchData

### all_14.js
- **Functions (1):** searchData

### all_2.js
- **Functions (1):** searchData

### all_3.js
- **Functions (1):** searchData

### all_4.js
- **Functions (1):** searchData

### all_5.js
- **Functions (1):** searchData

### all_6.js
- **Functions (1):** searchData

### all_7.js
- **Functions (1):** searchData

### all_8.js
- **Functions (1):** searchData

### all_9.js
- **Functions (1):** searchData

### all_a.js
- **Functions (1):** searchData

### all_b.js
- **Functions (1):** searchData

### all_c.js
- **Functions (1):** searchData

### all_d.js
- **Functions (1):** searchData

### all_e.js
- **Functions (1):** searchData

### all_f.js
- **Functions (1):** searchData

### classes_0.js
- **Functions (1):** searchData

### functions_0.js
- **Functions (1):** searchData

### functions_1.js
- **Functions (1):** searchData

### functions_10.js
- **Functions (1):** searchData

### functions_11.js
- **Functions (1):** searchData

### functions_12.js
- **Functions (1):** searchData

### functions_13.js
- **Functions (1):** searchData

### functions_2.js
- **Functions (1):** searchData

### functions_3.js
- **Functions (1):** searchData

### functions_4.js
- **Functions (1):** searchData

### functions_5.js
- **Functions (1):** searchData

### functions_6.js
- **Functions (1):** searchData

### functions_7.js
- **Functions (1):** searchData

### functions_8.js
- **Functions (1):** searchData

### functions_9.js
- **Functions (1):** searchData

### functions_a.js
- **Functions (1):** searchData

### functions_b.js
- **Functions (1):** searchData

### functions_c.js
- **Functions (1):** searchData

### functions_d.js
- **Functions (1):** searchData

### functions_e.js
- **Functions (1):** searchData

### functions_f.js
- **Functions (1):** searchData

### pages_0.js
- **Functions (1):** searchData

### pages_1.js
- **Functions (1):** searchData

### pages_2.js
- **Functions (1):** searchData

### pages_3.js
- **Functions (1):** searchData

### pages_4.js
- **Functions (1):** searchData

### pages_5.js
- **Functions (1):** searchData

### pages_6.js
- **Functions (1):** searchData

### pages_7.js
- **Functions (1):** searchData

### pages_8.js
- **Functions (1):** searchData

### pages_9.js
- **Functions (1):** searchData

### pages_a.js
- **Functions (1):** searchData

### pages_b.js
- **Functions (1):** searchData

### pages_c.js
- **Functions (1):** searchData

### search.js
- **Functions (98):** SEARCH_COOKIE_NAME, searchResults, SearchBox, getXPos, getYPos, document, document, document, document, document, document, document, searchSelectWindow, searchField, left, top, win, child, elem, searchValue, count, win, child, win, child, win, child, node, searchValue, searchValue, code, idxChar, jsFile, idx, hexCode, loadJS, scriptTag, domPopupSearchResultsWindow, domSearchBox, domPopupSearchResults, domSearchClose, resultsPath, handleResults, left, top, maxWidth, maxHeight, width, height, SearchResults, convertToId, result, cn, parentElement, element, element, resultRows, matches, row, rowMatchName, focusItem, focusName, focusItem, focusName, newIndex, focusItem, child, tmpElem, newIndex, focusItem, item, elem, item, elem, item, elem, newIndex, newIndex, elem, createResults, setKeyActions, setClassAttr, results, elem, id, srResult, srEntry, srLink, srScope, srChildren, srChild, init_search, results, link, input, searchSelectWindow, name, id

### searchdata.js
- **Functions (3):** indexSectionsWithContent, indexSectionNames, indexSectionLabels

### setversion.py
- **Functions (7):** fileProcess, echoInput, engineRule, macroVersionRule, doxRule, cmakeRule, mesonRule
- **Imports:** `import re`, `import sys`, `import optparse`

### tinyxml2.cpp
- **Namespaces:** tinyxml2
- **Functions (205):** TIXML_SNPRINTF, TIXML_VSNPRINTF, TIXML_VSCPRINTF, TIXML_VSCPRINTF, StrPair, TransferTo, Reset, SetStr, ParseText, ParseName, CollapseWhitespace, GetStr, SetBoolSerialization, ReadBOM, ConvertUTF32ToUTF8, GetCharacterRef, ToStr, ToStr, ToStr, ToStr, ToStr, ToStr, ToStr, ToInt, ToUnsigned, ToBool, ToFloat, ToDouble, ToInt64, ToUnsigned64, Identify, Accept, XMLNode, XMLNode, ChildElementCount, ChildElementCount, Value, SetValue, DeepClone, DeleteChildren, Unlink, DeleteChild, InsertEndChild, InsertFirstChild, InsertAfterChild, FirstChildElement, LastChildElement, NextSiblingElement, PreviousSiblingElement, ParseDeep, DeleteNode, InsertChildPreamble, ToElementWithName, ParseDeep, ShallowClone, ShallowEqual, Accept, XMLComment, XMLComment, ParseDeep, ShallowClone, ShallowEqual, Accept, XMLDeclaration, XMLDeclaration, ParseDeep, ShallowClone, ShallowEqual, Accept, XMLUnknown, XMLUnknown, ParseDeep, ShallowClone, ShallowEqual, Accept, Name, Value, ParseDeep, SetName, QueryIntValue, QueryUnsignedValue, QueryInt64Value, QueryUnsigned64Value, QueryBoolValue, QueryFloatValue, QueryDoubleValue, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, XMLElement, XMLElement, FindAttribute, Attribute, IntAttribute, UnsignedAttribute, Int64Attribute, Unsigned64Attribute, BoolAttribute, DoubleAttribute, FloatAttribute, GetText, SetText, SetText, SetText, SetText, SetText, SetText, SetText, SetText, QueryIntText, QueryUnsignedText, QueryInt64Text, QueryUnsigned64Text, QueryBoolText, QueryDoubleText, QueryFloatText, IntText, UnsignedText, Int64Text, Unsigned64Text, BoolText, DoubleText, FloatText, FindOrCreateAttribute, DeleteAttribute, ParseAttributes, DeleteAttribute, CreateAttribute, InsertNewChildElement, InsertNewComment, InsertNewText, InsertNewDeclaration, InsertNewUnknown, ParseDeep, ShallowClone, ShallowEqual, Accept, XMLDocument, XMLDocument, MarkInUse, Clear, DeepCopy, NewElement, NewComment, NewText, NewDeclaration, NewUnknown, callfopen, DeleteNode, LoadFile, LoadFile, SaveFile, SaveFile, Parse, Print, ClearError, SetError, ErrorIDToName, ErrorStr, PrintError, ErrorName, Parse, PushDepth, PopDepth, XMLPrinter, Print, Write, Putc, PrintSpace, PrintString, PushHeader, PrepareForNewNode, OpenElement, PushAttribute, PushAttribute, PushAttribute, PushAttribute, PushAttribute, PushAttribute, PushAttribute, CloseElement, SealElementIfJustOpened, PushText, PushText, PushText, PushText, PushText, PushText, PushText, PushText, PushComment, PushDeclaration, PushUnknown, VisitEnter, VisitEnter, VisitExit, Visit, Visit, Visit, Visit
- **Fields:** length, value
- **Imports:** `#include "tinyxml2.h"`, `#include <new>		// yes, this one new style header, is in the Android SDK.`, `#   include <stddef.h>`, `#   include <stdarg.h>`, `#   include <cstddef>`

### tinyxml2.h
- **Functions (168):** tinyxml2, TINYXML2_LIB, Set, Empty, SetInternedStr, Clear, Push, PushArr, Pop, PopArr, Empty, const, PeekTop, Size, Capacity, SwapRemove, Mem, Mem, EnsureCapacity, MemPool, MemPool, ItemSize, Clear, ItemSize, CurrentAllocs, Alloc, override, Trace, SetTracked, Untracked, TINYXML2_LIB, VisitEnter, VisitExit, VisitEnter, VisitExit, Visit, Visit, Visit, Visit, TINYXML2_LIB, SkipWhiteSpace, SkipWhiteSpace, IsWhiteSpace, IsNameStartChar, IsNameChar, IsPrefixHex, StringEqual, IsUTF8Continuation, TINYXML2_LIB, GetDocument, ToElement, ToText, ToComment, ToDocument, ToDeclaration, ToUnknown, ToElement, ToText, ToComment, ToDocument, ToDeclaration, ToUnknown, GetLineNum, Parent, Parent, NoChildren, FirstChild, FirstChild, LastChild, LastChild, PreviousSibling, PreviousSibling, NextSibling, NextSibling, LinkEndChild, SetUserData, GetUserData, ToText, ToText, SetCData, CData, XMLText, ToComment, ToDeclaration, ToUnknown, XMLAttribute, GetLineNum, Next, IntValue, Int64Value, Unsigned64Value, UnsignedValue, BoolValue, DoubleValue, FloatValue, XMLAttribute, ToElement, ToElement, QueryIntAttribute, QueryUnsignedAttribute, QueryInt64Attribute, QueryUnsigned64Attribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryStringAttribute, QueryAttribute, QueryAttribute, QueryAttribute, QueryAttribute, QueryAttribute, QueryAttribute, QueryAttribute, QueryAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, SetAttribute, FirstAttribute, ClosingType, ToDocument, ToDocument, ProcessEntities, WhitespaceMode, HasBOM, SetBOM, RootElement, RootElement, Error, ErrorID, PrintError, override, DepthTracker, TINYXML2_LIB, _node, _node, FirstChild, LastChild, PreviousSibling, NextSibling, ToNode, ToElement, ToText, ToUnknown, ToDeclaration, XMLConstHandle, _node, _node, _node, FirstChild, LastChild, PreviousSibling, NextSibling, ToNode, ToElement, ToText, ToUnknown, ToDeclaration, XMLPrinter, override, CStr, CStrSize, CompactMode, Write
- **Imports:** `#   include <ctype.h>`, `#   include <limits.h>`, `#   include <stdio.h>`, `#   include <stdlib.h>`, `#   include <string.h>`

### xmltest.cpp
- **Classes:** TestUtil
- **Functions (22):** XMLTest, XMLTest, XMLTest, XMLTest, NullLineEndings, example_1, example_2, example_3, example_4, main, TestUtil, TestParseError, TestStringLines, TestFileLines, Push, VisitEnter, VisitEnter, Visit, Visit, Visit, Visit, TestDocLines
- **Imports:** `#include "tinyxml2.h"`, `#include <cerrno>`, `#include <cstdlib>`, `#include <cstring>`, `#include <ctime>`

## Data Flow (Cross-File Calls)

### html5-printer.cpp
- `CloseElement -> PeekTop`
- `CloseElement -> SealElementIfJustOpened`
- `main -> Parse`
- `main -> Print`
- `main -> CStr`

### jquery.js
- `Se -> trigger`
- `showTip -> trigger`
- `hideTip -> trigger`
- `getViewportDimensions -> width`
- `getViewportDimensions -> height`
- `trackResize -> width`
- `trackResize -> height`
- `__module__ -> matches`
- `__module__ -> index`
- `__module__ -> text`
- `__module__ -> end`
- `__module__ -> start`
- `__module__ -> val`
- `__module__ -> trigger`
- `__module__ -> width`
- `__module__ -> height`

### search.js
- `SearchBox -> writeSetting`

### tinyxml2.cpp
- `ParseText -> Set`
- `ParseName -> IsNameStartChar`
- `ParseName -> IsNameChar`
- `ParseName -> Set`
- `CollapseWhitespace -> SkipWhiteSpace`
- `CollapseWhitespace -> IsWhiteSpace`
- `ToInt -> IsPrefixHex`
- `ToUnsigned -> IsPrefixHex`
- `ToBool -> StringEqual`
- `ToInt64 -> IsPrefixHex`
- `ToUnsigned64 -> IsPrefixHex`
- `Identify -> SkipWhiteSpace`
- `Identify -> StringEqual`
- `Identify -> SetCData`
- `Identify -> WhitespaceMode`
- `Accept -> FirstChild`
- `Accept -> NextSibling`
- `Value -> ToDocument`
- `SetValue -> SetInternedStr`
- `DeepClone -> FirstChild`
- `DeepClone -> NextSibling`
- `ParseDeep -> Error`
- `ParseDeep -> ToDeclaration`
- `ParseDeep -> ToDocument`
- `ParseDeep -> FirstChild`
- `ParseDeep -> LastChild`
- `ParseDeep -> ToElement`
- `ParseDeep -> ClosingType`
- `ParseDeep -> SetTracked`
- `ParseDeep -> Empty`
- `ParseDeep -> StringEqual`
- `ParseDeep -> CData`
- `ParseDeep -> ProcessEntities`
- `ParseDeep -> WhitespaceMode`
- `ParseDeep -> SkipWhiteSpace`
- `DeleteNode -> ToDocument`
- `DeleteNode -> SetTracked`
- `InsertChildPreamble -> SetTracked`
- `ToElementWithName -> ToElement`
- `ToElementWithName -> StringEqual`
- `ShallowClone -> SetCData`
- `ShallowClone -> CData`
- `ShallowClone -> FirstAttribute`
- `ShallowClone -> Next`
- `ShallowEqual -> ToText`
- `ShallowEqual -> StringEqual`
- `ShallowEqual -> ToComment`
- `ShallowEqual -> ToDeclaration`
- `ShallowEqual -> ToUnknown`
- `ShallowEqual -> ToElement`
- `ShallowEqual -> FirstAttribute`
- `ShallowEqual -> Next`
- `FindAttribute -> StringEqual`
- `Attribute -> StringEqual`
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
- `SetText -> FirstChild`
- `SetText -> ToText`
- `SetText -> GetDocument`
- `QueryIntText -> FirstChild`
- `QueryIntText -> ToText`
- `QueryUnsignedText -> FirstChild`
- `QueryUnsignedText -> ToText`
- `QueryInt64Text -> FirstChild`
- `QueryInt64Text -> ToText`
- `QueryUnsigned64Text -> FirstChild`
- `QueryUnsigned64Text -> ToText`
- `QueryBoolText -> FirstChild`
- `QueryBoolText -> ToText`
- `QueryDoubleText -> FirstChild`
- `QueryDoubleText -> ToText`
- `QueryFloatText -> FirstChild`
- `QueryFloatText -> ToText`
- `FindOrCreateAttribute -> StringEqual`
- `DeleteAttribute -> StringEqual`
- `ParseAttributes -> SkipWhiteSpace`
- `ParseAttributes -> IsNameStartChar`
- `ParseAttributes -> ProcessEntities`
- `CreateAttribute -> ItemSize`
- `CreateAttribute -> Alloc`
- `CreateAttribute -> SetTracked`
- `MarkInUse -> Size`
- `MarkInUse -> SwapRemove`
- `Clear -> Size`
- `Clear -> Error`
- `Clear -> Trace`
- `Clear -> CurrentAllocs`
- `Clear -> Untracked`
- `DeepCopy -> FirstChild`
- `DeepCopy -> NextSibling`
- `Parse -> Error`
- `Parse -> NoChildren`
- `Parse -> SkipWhiteSpace`
- `Print -> Size`
- `Print -> PushArr`
- `ErrorStr -> Empty`
- `XMLPrinter -> Push`
- `Write -> PushArr`
- `Putc -> PushArr`
- `OpenElement -> Push`
- `CloseElement -> Pop`
- `VisitEnter -> ProcessEntities`
- `VisitEnter -> HasBOM`
- `VisitEnter -> Parent`
- `VisitEnter -> ToElement`
- `VisitEnter -> CompactMode`
- `VisitEnter -> Next`
- `VisitExit -> CompactMode`
- `Visit -> CData`

### tinyxml2.h
- `tinyxml2 -> PreviousSiblingElement`
- `TINYXML2_LIB -> StrPair`
- `TINYXML2_LIB -> CollapseWhitespace`
- `TINYXML2_LIB -> LastChildElement`
- `TINYXML2_LIB -> FirstChildElement`
- `Set -> Reset`
- `SetInternedStr -> Reset`
- `LinkEndChild -> InsertEndChild`
- `XMLAttribute -> Name`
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
- `SetAttribute -> FindOrCreateAttribute`
- `RootElement -> FirstChildElement`
- `DepthTracker -> PushDepth`
- `DepthTracker -> PopDepth`
- `XMLConstHandle -> FirstChildElement`
- `__module__ -> NextSiblingElement`
- `__module__ -> XMLNode`
- `__module__ -> XMLComment`
- `__module__ -> XMLDeclaration`
- `__module__ -> XMLUnknown`
- `__module__ -> XMLDocument`
- `__module__ -> LastChildElement`
- `__module__ -> PreviousSiblingElement`
- `__module__ -> PrepareForNewNode`

### xmltest.cpp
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
- `main -> LoadFile`
- `main -> ErrorID`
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
- `TestParseError -> Parse`
- `TestParseError -> ErrorID`
- `TestParseError -> Error`
- `TestStringLines -> Parse`
- `TestStringLines -> Error`
- `TestFileLines -> LoadFile`
- `TestFileLines -> Error`
- `VisitEnter -> GetLineNum`
- `VisitEnter -> Next`
- `Visit -> GetLineNum`
- `TestDocLines -> Clear`
- `TestDocLines -> Accept`
- `TestDocLines -> Mem`

## Module Dependencies

**html5-printer.cpp** depends on:
- `#include "../tinyxml2.h"`
- `using namespace tinyxml2;`
- calls `CloseElement, Parse, Print, SealElementIfJustOpened` from `tinyxml2.cpp`
- calls `CStr, PeekTop` from `tinyxml2.h`

**jquery.js** depends on:
- calls `text` from `clipboard.js`
- calls `index, val` from `cookie.js`
- calls `end, start, trigger` from `dynsections.js`
- calls `height, matches, width` from `search.js`

**search.js** depends on:
- calls `writeSetting` from `cookie.js`

**tinyxml2.cpp** depends on:
- `#include "tinyxml2.h"`
- calls `CloseElement` from `html5-printer.cpp`
- calls `Alloc, CData, Clear, ClosingType, CompactMode, CurrentAllocs, Empty, Error, FirstAttribute, FirstChild, GetDocument, HasBOM, IsNameChar, IsNameStartChar, IsPrefixHex, IsWhiteSpace, ItemSize, LastChild, Next, NextSibling, NoChildren, Parent, Pop, ProcessEntities, Push, PushArr, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryInt64Attribute, QueryIntAttribute, QueryUnsigned64Attribute, QueryUnsignedAttribute, Set, SetAttribute, SetCData, SetInternedStr, SetTracked, Size, SkipWhiteSpace, StringEqual, SwapRemove, ToComment, ToDeclaration, ToDocument, ToElement, ToText, ToUnknown, Trace, Untracked, Visit, VisitEnter, VisitExit, WhitespaceMode, Write` from `tinyxml2.h`
- calls `Push, Visit, VisitEnter` from `xmltest.cpp`

**tinyxml2.h** depends on:
- calls `Clear, CollapseWhitespace, FindAttribute, FindOrCreateAttribute, FirstChildElement, InsertEndChild, LastChildElement, Name, NextSiblingElement, ParseDeep, PopDepth, PrepareForNewNode, PreviousSiblingElement, PushDepth, QueryBoolValue, QueryDoubleValue, QueryFloatValue, QueryInt64Value, QueryIntValue, QueryUnsigned64Value, QueryUnsignedValue, Reset, SetAttribute, SetValue, StrPair, Value, Write, XMLComment, XMLDeclaration, XMLDocument, XMLElement, XMLNode, XMLPrinter, XMLUnknown` from `tinyxml2.cpp`
- calls `Push` from `xmltest.cpp`

**xmltest.cpp** depends on:
- `#include "tinyxml2.h"`
- `using namespace tinyxml2;`
- calls `CloseElement` from `html5-printer.cpp`
- calls `Accept, Attribute, BoolAttribute, BoolText, Clear, CloseElement, DeepClone, DeepCopy, DeleteAttribute, DeleteChild, DeleteNode, DoubleAttribute, DoubleText, ErrorIDToName, ErrorName, ErrorStr, FindAttribute, FirstChildElement, FloatAttribute, FloatText, GetText, InsertAfterChild, InsertEndChild, InsertFirstChild, Int64Attribute, Int64Text, IntAttribute, IntText, LastChildElement, LoadFile, Name, NewComment, NewDeclaration, NewElement, NewText, NextSiblingElement, OpenElement, Parse, PreviousSiblingElement, Print, PrintError, PushAttribute, PushComment, PushDeclaration, PushText, QueryBoolText, QueryDoubleText, QueryFloatText, QueryInt64Text, QueryIntText, QueryUnsigned64Text, QueryUnsignedText, SaveFile, SetAttribute, SetBoolSerialization, SetText, ShallowClone, ShallowEqual, ToStr, Unsigned64Attribute, Unsigned64Text, UnsignedAttribute, UnsignedText, Value` from `tinyxml2.cpp`
- calls `BoolValue, CStr, CStrSize, Clear, DoubleValue, Error, ErrorID, FirstAttribute, FirstChild, GetDocument, GetLineNum, GetUserData, HasBOM, Int64Value, IntValue, LastChild, Mem, Next, NextSibling, NoChildren, PrintError, Push, QueryAttribute, QueryBoolAttribute, QueryDoubleAttribute, QueryFloatAttribute, QueryInt64Attribute, QueryIntAttribute, QueryStringAttribute, QueryUnsigned64Attribute, QueryUnsignedAttribute, RootElement, SetAttribute, SetBOM, SetUserData, ToComment, ToDeclaration, ToElement, ToText, ToUnknown, Unsigned64Value, UnsignedValue, XMLConstHandle` from `tinyxml2.h`

