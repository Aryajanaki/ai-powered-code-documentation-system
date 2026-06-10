# route_test.go

**Path:** `route_test.go`

**Language:** Go

## Imports
- `errors`
- `net/http`
- `reflect`
- `regexp`
- `sync`
- `testing`

## Functions

### Module-level Functions

#### BenchmarkNewRouter
- **Intent:** EXACTLY BenchmarkNewRouter initializes a new benchmarking test runner.
- **Parameters:** b *testing.B
- **Returns:** void
- **Calls:** testNewRouter
- **Variables:** i

#### BenchmarkNewRouterRegexpFunc
- **Intent:** EXACTLY BenchmarkNewRouterRegexpFunc initializes a benchmarking test runner for regular expression functions.
- **Parameters:** b *testing.B
- **Returns:** inferred
- **Calls:** testNewRouter
- **Variables:** cache, regex, ok, err, i

#### expr
- **Intent:** EXACTLY expr compiles the provided string into a compiled regular expression for later use.
- **Parameters:** expr string
- **Returns:** inferred
- **Calls:** None
- **Variables:** regex, ok, err

#### testNewRouter
- **Intent:** EXACTLY testNewRouter sets up an HTTP router with various handlers and queries, ready to be used in tests.
- **Parameters:** _ testing.TB, handler http.Handler
- **Returns:** void
- **Calls:** NewRouter, Handle, Queries, Host
- **Variables:** r

#### TestRouteMetadata
- **Intent:** EXACTLY TestRouteMetadata sets up an HTTP router, records its metadata, and verifies the route details are correct.
- **Parameters:** t *testing.T
- **Returns:** void
- **Calls:** NewRouter, NewRecorder, Metadata, HandleFunc, CurrentRoute, GetMetadata, GetMetadataValue, GetMetadataValueOr, newRequest, ServeHTTP
- **Variables:** router, rw, expectedMap, route, metadata, value, err, stringValue, ok, fallbackValue, fallbackStringValue, req

## Internal Call Relationships
- `BenchmarkNewRouter -> testNewRouter`
- `BenchmarkNewRouterRegexpFunc -> testNewRouter`
- `testNewRouter -> NewRouter`
- `testNewRouter -> Handle`
- `testNewRouter -> Queries`
- `testNewRouter -> Host`
- `TestRouteMetadata -> NewRouter`
- `TestRouteMetadata -> NewRecorder`
- `TestRouteMetadata -> Metadata`
- `TestRouteMetadata -> HandleFunc`
- `TestRouteMetadata -> CurrentRoute`
- `TestRouteMetadata -> GetMetadata`
- `TestRouteMetadata -> GetMetadataValue`
- `TestRouteMetadata -> GetMetadataValueOr`
- `TestRouteMetadata -> newRequest`
- `TestRouteMetadata -> ServeHTTP`

## Entry Points
> These functions are never called from anywhere in the project.

- `BenchmarkNewRouter`
- `BenchmarkNewRouterRegexpFunc`
- `TestRouteMetadata`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `expr` — never called

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `testNewRouter` — called by 2 function(s)
- `NewRouter` — called by 2 function(s)
- `Handle` — called by 1 function(s)
- `Queries` — called by 1 function(s)
- `Host` — called by 1 function(s)

## Longest Execution Path
- `BenchmarkNewRouter → testNewRouter → NewRouter`

