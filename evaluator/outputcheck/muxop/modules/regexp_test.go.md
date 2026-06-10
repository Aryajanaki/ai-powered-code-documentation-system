# regexp_test.go

**Path:** `regexp_test.go`

**Language:** Go

## Imports
- `net/url`
- `reflect`
- `strconv`
- `strings`
- `testing`

## Functions

### Module-level Functions

#### Test_newRouteRegexp_Errors
- **Intent:** EXACTLY Test_newRouteRegexp_Errors initializes a new test for parsing route regexp errors.
- **Parameters:** t *testing.T
- **Returns:** None
- **Calls:** newRouteRegexp
- **Variables:** tests, _, tc, err

#### Test_findFirstQueryKey
- **Intent:** EXACTLY Test_findFirstQueryKey does not require any parameters and outputs nothing.
- **Parameters:** t *testing.T
- **Returns:** void
- **Calls:** findFirstQueryKey
- **Variables:** tests, _, query, all, key, want, got, ok

#### Benchmark_findQueryKey
- **Intent:** EXACTLY Benchmark_findQueryKey conducts benchmarks to measure the performance of finding query keys in tests.
- **Parameters:** b *testing.B
- **Returns:** void
- **Calls:** findFirstQueryKey
- **Variables:** tests, i, query, all, _, key

#### Benchmark_findQueryKeyGoLib
- **Intent:** EXACTLY Benchmark_findQueryKeyGoLib is not a benchmarking function; it uses Query from Go's standard library instead.
- **Parameters:** b *testing.B
- **Returns:** void
- **Calls:** None
- **Variables:** tests, i, query, all, _, key, v

## Internal Call Relationships
- `Test_newRouteRegexp_Errors -> newRouteRegexp`
- `Test_findFirstQueryKey -> findFirstQueryKey`
- `Benchmark_findQueryKey -> findFirstQueryKey`

## Entry Points
> These functions are never called from anywhere in the project.

- `Test_newRouteRegexp_Errors`
- `Test_findFirstQueryKey`
- `Benchmark_findQueryKey`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `Benchmark_findQueryKeyGoLib` — never called

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `findFirstQueryKey` — called by 2 function(s)
- `newRouteRegexp` — called by 1 function(s)

## Longest Execution Path
- `Test_newRouteRegexp_Errors → newRouteRegexp`

