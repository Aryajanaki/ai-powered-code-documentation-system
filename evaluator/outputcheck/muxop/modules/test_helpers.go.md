# test_helpers.go

**Path:** `test_helpers.go`

**Language:** Go

## Imports
- `import "net/http"`

## Functions

### Module-level Functions

#### SetURLVars
- **Intent:** The SetURLVars function sets URL variables for an HTTP request, allowing you to dynamically append query parameters or fragment identifiers based on a map of key-value pairs.
- **Parameters:** r *http.Request, val map[string]string
- **Returns:** inferred
- **Calls:** requestWithVars
- **Variables:** None

## Internal Call Relationships
- `SetURLVars -> requestWithVars`

## Exported Functions
> Not called within this file but used by other files in the project.

- `SetURLVars`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `requestWithVars` — called by 1 function(s)

## Longest Execution Path
- `SetURLVars → requestWithVars`

