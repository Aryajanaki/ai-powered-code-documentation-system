# bench_test.go

**Path:** `bench_test.go`

**Language:** Go

## Imports
- `net/http`
- `net/http/httptest`
- `testing`

## Functions

### Module-level Functions

#### BenchmarkMux
- **Intent:** EXACTLY BenchmarkMux initializes a new benchmark instance.
- **Parameters:** b *testing.B
- **Returns:** void
- **Calls:** HandleFunc, ServeHTTP
- **Variables:** router, handler, request, _, i

#### BenchmarkMuxSimple
- **Intent:** EXACTLY BenchmarkMuxSimple initializes a new benchmark instance for a simple route.
- **Parameters:** b *testing.B
- **Returns:** void
- **Calls:** HandleFunc, OmitRouteFromContext, ServeHTTP
- **Variables:** router, handler, testCases, _, tc, request, i

#### BenchmarkMuxAlternativeInRegexp
- **Intent:** EXACTLY BenchmarkMuxAlternativeInRegexp initializes a new benchmark instance using an alternative regular expression format.
- **Parameters:** b *testing.B
- **Returns:** void
- **Calls:** HandleFunc, ServeHTTP
- **Variables:** router, handler, requestA, _, requestB, i

#### BenchmarkManyPathVariables
- **Intent:** EXACTLY BenchmarkManyPathVariables initializes a new benchmark instance for handling multiple path variables.
- **Parameters:** b *testing.B
- **Returns:** void
- **Calls:** HandleFunc, NewRecorder, ServeHTTP
- **Variables:** router, handler, matchingRequest, _, notMatchingRequest, recorder, i

## Internal Call Relationships
- `BenchmarkMux -> HandleFunc`
- `BenchmarkMux -> ServeHTTP`
- `BenchmarkMuxSimple -> HandleFunc`
- `BenchmarkMuxSimple -> OmitRouteFromContext`
- `BenchmarkMuxSimple -> ServeHTTP`
- `BenchmarkMuxAlternativeInRegexp -> HandleFunc`
- `BenchmarkMuxAlternativeInRegexp -> ServeHTTP`
- `BenchmarkManyPathVariables -> HandleFunc`
- `BenchmarkManyPathVariables -> NewRecorder`
- `BenchmarkManyPathVariables -> ServeHTTP`

## Entry Points
> These functions are never called from anywhere in the project.

- `BenchmarkMux`
- `BenchmarkMuxSimple`
- `BenchmarkMuxAlternativeInRegexp`
- `BenchmarkManyPathVariables`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `HandleFunc` — called by 4 function(s)
- `ServeHTTP` — called by 4 function(s)
- `OmitRouteFromContext` — called by 1 function(s)
- `NewRecorder` — called by 1 function(s)

## Longest Execution Path
- `BenchmarkMux → HandleFunc`

