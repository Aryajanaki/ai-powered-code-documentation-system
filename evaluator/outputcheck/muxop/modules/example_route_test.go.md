# example_route_test.go

**Path:** `example_route_test.go`

**Language:** Go

## Imports
- `fmt`
- `net/http`
- `github.com/gorilla/mux`

## Functions

### Module-level Functions

#### ExampleRoute_HeadersRegexp
- **Intent:** EXACTLY ExampleRoute_HeadersRegexp initializes a new ExampleRoute_HeadersRegexp instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** NewRouter, HeadersRegexp, NewRoute, Match
- **Variables:** r, route, req1, _, req2, matchInfo

#### ExampleRoute_HeadersRegexp_exactMatch
- **Intent:** EXACTLY ExampleRoute_HeadersRegexp_exactMatch also initializes a new ExampleRoute_HeadersRegexp instance.
- **Parameters:** None
- **Returns:** void
- **Calls:** NewRouter, HeadersRegexp, NewRoute, Match
- **Variables:** r, route, yes, _, no, matchInfo

## Internal Call Relationships
- `ExampleRoute_HeadersRegexp -> NewRouter`
- `ExampleRoute_HeadersRegexp -> HeadersRegexp`
- `ExampleRoute_HeadersRegexp -> NewRoute`
- `ExampleRoute_HeadersRegexp -> Match`
- `ExampleRoute_HeadersRegexp_exactMatch -> NewRouter`
- `ExampleRoute_HeadersRegexp_exactMatch -> HeadersRegexp`
- `ExampleRoute_HeadersRegexp_exactMatch -> NewRoute`
- `ExampleRoute_HeadersRegexp_exactMatch -> Match`

## Entry Points
> These functions are never called from anywhere in the project.

- `ExampleRoute_HeadersRegexp`
- `ExampleRoute_HeadersRegexp_exactMatch`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `NewRouter` — called by 2 function(s)
- `HeadersRegexp` — called by 2 function(s)
- `NewRoute` — called by 2 function(s)
- `Match` — called by 2 function(s)

## Longest Execution Path
- `ExampleRoute_HeadersRegexp → NewRouter`

