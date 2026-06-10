# ExampleArrayListWithHash.java

**Path:** `ExampleArrayListWithHash.java`

**Language:** Java

## Imports
- `import java.util.ArrayList;`

## Member Variables

### ExampleArrayListWithHash
- **hashTable** `HashIndexTable`

### HashIndexTable
- **hashTable** `byte[]`

## Functions

### ExampleArrayListWithHash

#### ExampleArrayListWithHash
- **Intent:** EXACTLY that function name is ExampleArrayListWithHash constructor.
- **Parameters:** int hashSize
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### add
- **Intent:** EXACTLY that function name is add Function: HashIndexTable Params: String name, int index Returns: void Calls: add, size, hashSlotFor Vars: slot File size: small Code style: well-documented Mechanism: direct recursion.
- **Parameters:** String element
- **Returns:** boolean
- **Calls:** add, size, hashSlotFor
- **Variables:** None

#### indexOf
- **Intent:** EXACTLY that function name is indexOf Function: ExampleArrayListWithHash Params: Object element Returns: int Calls: get, equals, indexOf Vars: index File size: small Code style: well-documented Mechanism: direct recursion.
- **Parameters:** Object element
- **Returns:** int
- **Calls:** get, equals, indexOf
- **Variables:** index


### HashIndexTable

#### HashIndexTable
- **Intent:** EXACTLY that function name is HashIndexTable Function: HashIndexTable Params: int size Returns: constructor File size: small Code style: well-documented Role: unused — never called.
- **Parameters:** int size
- **Returns:** constructor
- **Calls:** None
- **Variables:** None

#### add
- **Intent:** EXACTLY that function name is add Function: HashIndexTable Params: String name, int index Returns: void Calls: add, size, hashSlotFor Vars: slot File size: small Code style: well-documented Mechanism: direct recursion.
- **Parameters:** String name, int index
- **Returns:** void
- **Calls:** add, size, hashSlotFor
- **Variables:** slot

#### get
- **Intent:** EXACTLY that function name is get Function: HashIndexTable Params: Object name Returns: int Calls: hashSlotFor Vars: slot File size: small Code style: well-documented.
- **Parameters:** Object name
- **Returns:** int
- **Calls:** hashSlotFor
- **Variables:** slot

#### hashSlotFor
- **Intent:** EXACTLY that function name is hashSlotFor Function: HashIndexTable Params: Object element Returns: int Calls: hashCode File size: small Code style: well-documented Importance: depended on by 2 functions.
- **Parameters:** Object element
- **Returns:** int
- **Calls:** hashCode
- **Variables:** None

## Internal Call Relationships
- `add -> add`
- `add -> size`
- `add -> hashSlotFor`
- `indexOf -> get`
- `indexOf -> equals`
- `indexOf -> indexOf`
- `get -> hashSlotFor`
- `hashSlotFor -> hashCode`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `ExampleArrayListWithHash` — never called
- `HashIndexTable` — never called

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `hashSlotFor` — called by 2 function(s)
- `add` — called by 1 function(s)
- `size` — called by 1 function(s)
- `indexOf` — called by 1 function(s)
- `get` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `add` — calls itself directly
- `indexOf` — calls itself directly

