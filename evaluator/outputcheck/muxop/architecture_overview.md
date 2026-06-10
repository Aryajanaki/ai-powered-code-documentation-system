# Architecture Overview

## Summary
This file contains benchmarks for different aspects of the mux library to ensure its efficiency and performance. This test file demonstrates how to use a middleware to authenticate requests in an example application. It shows how to create a middleware that adds CORS (Cross-Origin Resource Sharing) headers and supports different HTTP methods. This file tests the ability of mux to handle individual routes by serving different content based on the request method and path. This test verifies that mux correctly processes route variables in incoming requests. The middleware package provides various middleware functions for handling HTTP requests in a web application. This file includes tests for the Middleware package to ensure its correctness and reliability. The mux package is the primary core module of mux, responsible for creating routes and handling incoming requests. This test file checks the functionality of a HTTP server using the mux library. It tests various functionalities of the mux package, such as route matching, middleware integration, and serving multiple handlers per request. This file contains legacy code for an older version of mux, demonstrating the changes made in the latest release. The regexp package provides support for regular expressions, which is used in various parts of the mux library to match and extract data from incoming requests. This file includes tests for the regexp package to ensure its correctness and reliability. The route package handles the routing logic within the mux application, allowing for flexible and scalable URL matching and handling of different HTTP methods. This test verifies that the route package functions correctly by testing various route configurations and their behavior. This file contains utility functions and helpers used throughout the project to simplify testing and debugging scenarios The bench_test.go file contains the Bench_Test class. The example_authentication_middleware_test.go file contains the Example_Authentication_Middleware_Test class. The example_cors_method_middleware_test.go file contains the Example_Cors_Method_Middleware_Test class. The example_route_test.go file contains the Example_Route_Test class. The example_route_vars_test.go file contains the Example_Route_Vars_Test class. The middleware_test.go file contains the Middleware_Test class. The mux_httpserver_test.go file contains the Mux_Httpserver_Test class. The mux_test.go file contains the Mux_Test class. The old_test.go file contains the Old_Test class. The regexp_test.go file contains the Regexp_Test class. The route_test.go file contains the Route_Test class. The test_helpers.go file contains the Test_Helpers class.

## Component Responsibilities

### bench_test.go
- **Functions (4):** BenchmarkMux, BenchmarkMuxSimple, BenchmarkMuxAlternativeInRegexp, BenchmarkManyPathVariables
- **Imports:** `net/http`, `net/http/httptest`, `testing`

### example_authentication_middleware_test.go
- **Functions (3):** Populate, Middleware, Example_authenticationMiddleware
- **Imports:** `log`, `net/http`, `github.com/gorilla/mux`

### example_cors_method_middleware_test.go
- **Functions (1):** ExampleCORSMethodMiddleware
- **Imports:** `fmt`, `net/http`, `net/http/httptest`, `github.com/gorilla/mux`

### example_route_test.go
- **Functions (2):** ExampleRoute_HeadersRegexp, ExampleRoute_HeadersRegexp_exactMatch
- **Imports:** `fmt`, `net/http`, `github.com/gorilla/mux`

### example_route_vars_test.go
- **Functions (2):** ExampleRoute_GetVarNames, key
- **Imports:** `fmt`, `github.com/gorilla/mux`

### middleware.go
- **Functions (8):** Middleware, Use, useInterface, Use, useInterface, CORSMethodMiddleware, next, getAllMethodsForRoute
- **Imports:** `net/http`, `strings`

### middleware_test.go
- **Functions (19):** Middleware, dummyHandler, TestMiddlewareAdd, handler, TestMiddleware, TestMiddlewareSubrouter, TestMiddlewareExecution, TestMiddlewareNotFound, rw, TestMiddlewareMethodMismatch, rw, TestMiddlewareNotFoundSubrouter, rw, TestMiddlewareMethodMismatchSubrouter, rw, TestCORSMethodMiddleware, TestCORSMethodMiddlewareSubrouter, TestMiddlewareOnMultiSubrouter, rw
- **Imports:** `bytes`, `fmt`, `net/http`, `testing`

### mux.go
- **Functions (44):** NewRouter, copyRouteConf, copyRouteRegexp, Match, ServeHTTP, Get, GetRoute, StrictSlash, SkipClean, OmitRouteFromContext, OmitRouterFromContext, UseEncodedPath, NewRoute, Name, Handle, HandleFunc, Headers, Host, MatcherFunc, Methods, Path, PathPrefix, Queries, Schemes, BuildVarsFunc, Walk, walk, Vars, CurrentRoute, CurrentRouter, requestWithVars, requestWithRouteAndVars, requestWithRouter, cleanPath, replaceURLPath, uniqueVars, checkPairs, mapFromPairsToString, mapFromPairsToRegex, matchInArray, matchMapWithString, matchMapWithRegex, methodNotAllowed, methodNotAllowedHandler
- **Imports:** `context`, `errors`, `fmt`, `net/http`, `net/url`

### mux_httpserver_test.go
- **Functions (3):** TestSchemeMatchers, rw, rw
- **Imports:** `bytes`, `io`, `net/http`, `net/http/httptest`, `testing`

### mux_test.go
- **Functions (81):** GoString, GoString, TestHost, TestPath, TestPathPrefix, TestSchemeHostPath, TestHeaders, method, TestMethods, TestQueries, TestSchemes, TestMatcherFunc, TestBuildVarsFunc, vars, vars, vars, TestSubRouter, TestNamedRoutes, TestNameMultipleCalls, TestStrictSlash, TestUseEncodedPath, TestWalkSingleDepth, route, TestWalkNested, route, TestWalkSubrouters, route, TestWalkErrorRoute, route, TestWalkErrorMatcher, route, TestWalkErrorHandler, route, TestSubrouterErrorHandling, TestPanicOnCapturingGroups, TestRouterInContext, getRouteTemplate, testRoute, testUseEscapedRoute, testTemplate, testMethods, testRegexp, testQueriesRegexp, testQueriesTemplates, Header, Write, WriteHeader, Test301Redirect, TestSkipClean, TestSubrouterHeader, TestNoMatchMethodErrorHandler, TestMultipleDefinitionOfSamePathWithDifferentMethods, TestMultipleDefinitionOfSamePathWithDifferentQueries, TestErrMatchNotFound, methodHandler, TestMethodsSubrouterCatchall, TestMethodsSubrouterStrictSlash, TestMethodsSubrouterPathPrefix, TestMethodsSubrouterSubrouter, TestMethodsSubrouterPathVariable, ExampleSetURLVars, testMethodsSubrouter, TestSubrouterMatching, Test_copyRouteConf, TestMethodNotAllowed, TestMethodNotAllowedSubrouterWithSeveralRoutes, ServeHTTP, TestSubrouterCustomMethodNotAllowed, tt, TestSubrouterNotFound, TestContextMiddleware, TestGetVarNames, getPopulateContextTestCases, TestPopulateContext, BenchmarkPopulateContext, mapToPairs, stringMapEqual, stringHandler, newRequest, newRequestWithHeaders, newRequestHost
- **Imports:** `bufio`, `bytes`, `context`, `errors`, `fmt`

### old_test.go
- **Functions (20):** NewRecorder, Header, Write, WriteHeader, Flush, TestRouteMatchers, scheme, scheme, shouldMatch, TestHeaderMatcher, TestHostMatcher, TestMethodMatcher, TestPathMatcher, TestSchemeMatcher, TestUrlBuilding, TestMatchedRouteName, TestSubRouting, TestVariableNames, TestRedirectSlash, TestNewRegexp
- **Imports:** `bytes`, `net/http`, `testing`

### regexp.go
- **Functions (11):** newRouteRegexp, Match, url, getURLQuery, findFirstQueryKey, matchQueryString, braceIndices, varGroupName, setMatch, getHost, extractVars
- **Imports:** `bytes`, `fmt`, `net/http`, `net/url`, `regexp`

### regexp_test.go
- **Functions (4):** Test_newRouteRegexp_Errors, Test_findFirstQueryKey, Benchmark_findQueryKey, Benchmark_findQueryKeyGoLib
- **Imports:** `net/url`, `reflect`, `strconv`, `strings`, `testing`

### route.go
- **Functions (45):** SkipClean, Match, GetError, BuildOnly, Metadata, GetMetadata, MetadataContains, GetMetadataValue, GetMetadataValueOr, Handler, HandlerFunc, GetHandler, GetHandlerWithMiddlewares, Name, GetName, addMatcher, addRegexpMatcher, Match, Headers, Match, HeadersRegexp, Host, Match, MatcherFunc, Match, Methods, Path, PathPrefix, Queries, Match, Schemes, BuildVarsFunc, Subrouter, URL, URLHost, URLPath, GetPathTemplate, GetPathRegexp, GetQueriesRegexp, GetQueriesTemplates, GetMethods, GetHostTemplate, GetVarNames, prepareVars, buildVars
- **Imports:** `errors`, `fmt`, `net/http`, `net/url`, `regexp`

### route_test.go
- **Functions (5):** BenchmarkNewRouter, BenchmarkNewRouterRegexpFunc, expr, testNewRouter, TestRouteMetadata
- **Imports:** `errors`, `net/http`, `reflect`, `regexp`, `sync`

### test_helpers.go
- **Functions (1):** SetURLVars
- **Imports:** `import "net/http"`

## Data Flow (Cross-File Calls)

### bench_test.go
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

### example_authentication_middleware_test.go
- `Middleware -> HandlerFunc`
- `Middleware -> Get`
- `Middleware -> ServeHTTP`
- `Example_authenticationMiddleware -> NewRouter`
- `Example_authenticationMiddleware -> HandleFunc`
- `Example_authenticationMiddleware -> Use`

### example_cors_method_middleware_test.go
- `ExampleCORSMethodMiddleware -> NewRouter`
- `ExampleCORSMethodMiddleware -> Methods`
- `ExampleCORSMethodMiddleware -> HandleFunc`
- `ExampleCORSMethodMiddleware -> Header`
- `ExampleCORSMethodMiddleware -> Use`
- `ExampleCORSMethodMiddleware -> CORSMethodMiddleware`
- `ExampleCORSMethodMiddleware -> NewRecorder`
- `ExampleCORSMethodMiddleware -> ServeHTTP`
- `ExampleCORSMethodMiddleware -> Get`

### example_route_test.go
- `ExampleRoute_HeadersRegexp -> NewRouter`
- `ExampleRoute_HeadersRegexp -> HeadersRegexp`
- `ExampleRoute_HeadersRegexp -> NewRoute`
- `ExampleRoute_HeadersRegexp -> Match`
- `ExampleRoute_HeadersRegexp_exactMatch -> NewRouter`
- `ExampleRoute_HeadersRegexp_exactMatch -> HeadersRegexp`
- `ExampleRoute_HeadersRegexp_exactMatch -> NewRoute`
- `ExampleRoute_HeadersRegexp_exactMatch -> Match`

### example_route_vars_test.go
- `ExampleRoute_GetVarNames -> NewRouter`
- `ExampleRoute_GetVarNames -> Queries`
- `ExampleRoute_GetVarNames -> Path`
- `ExampleRoute_GetVarNames -> Host`
- `ExampleRoute_GetVarNames -> GetVarNames`
- `ExampleRoute_GetVarNames -> URL`

### middleware.go
- `CORSMethodMiddleware -> HandlerFunc`
- `CORSMethodMiddleware -> Header`
- `CORSMethodMiddleware -> ServeHTTP`
- `next -> HandlerFunc`
- `next -> Header`
- `next -> ServeHTTP`
- `getAllMethodsForRoute -> Match`
- `getAllMethodsForRoute -> GetMethods`

### middleware_test.go
- `Middleware -> HandlerFunc`
- `Middleware -> ServeHTTP`
- `TestMiddlewareAdd -> NewRouter`
- `TestMiddlewareAdd -> Methods`
- `TestMiddlewareAdd -> HandleFunc`
- `TestMiddlewareAdd -> useInterface`
- `TestMiddlewareAdd -> Use`
- `TestMiddleware -> NewRouter`
- `TestMiddleware -> Methods`
- `TestMiddleware -> HandleFunc`
- `TestMiddleware -> useInterface`
- `TestMiddleware -> NewRecorder`
- `TestMiddleware -> newRequest`
- `TestMiddleware -> ServeHTTP`
- `TestMiddleware -> Use`
- `TestMiddlewareSubrouter -> NewRouter`
- `TestMiddlewareSubrouter -> Methods`
- `TestMiddlewareSubrouter -> HandleFunc`
- `TestMiddlewareSubrouter -> Subrouter`
- `TestMiddlewareSubrouter -> PathPrefix`
- `TestMiddlewareSubrouter -> useInterface`
- `TestMiddlewareSubrouter -> NewRecorder`
- `TestMiddlewareSubrouter -> newRequest`
- `TestMiddlewareSubrouter -> ServeHTTP`
- `TestMiddlewareExecution -> Write`
- `TestMiddlewareExecution -> NewRouter`
- `TestMiddlewareExecution -> HandleFunc`
- `TestMiddlewareExecution -> NewRecorder`
- `TestMiddlewareExecution -> newRequest`
- `TestMiddlewareExecution -> ServeHTTP`
- `TestMiddlewareExecution -> Use`
- `TestMiddlewareExecution -> HandlerFunc`
- `TestMiddlewareNotFound -> NewRouter`
- `TestMiddlewareNotFound -> HandleFunc`
- `TestMiddlewareNotFound -> Write`
- `TestMiddlewareNotFound -> Use`
- `TestMiddlewareNotFound -> HandlerFunc`
- `TestMiddlewareNotFound -> ServeHTTP`
- `TestMiddlewareNotFound -> NewRecorder`
- `TestMiddlewareNotFound -> newRequest`
- `rw -> Write`
- `TestMiddlewareMethodMismatch -> NewRouter`
- `TestMiddlewareMethodMismatch -> Methods`
- `TestMiddlewareMethodMismatch -> HandleFunc`
- `TestMiddlewareMethodMismatch -> Write`
- `TestMiddlewareMethodMismatch -> Use`
- `TestMiddlewareMethodMismatch -> HandlerFunc`
- `TestMiddlewareMethodMismatch -> ServeHTTP`
- `TestMiddlewareMethodMismatch -> NewRecorder`
- `TestMiddlewareMethodMismatch -> newRequest`
- `TestMiddlewareNotFoundSubrouter -> NewRouter`
- `TestMiddlewareNotFoundSubrouter -> HandleFunc`
- `TestMiddlewareNotFoundSubrouter -> Write`
- `TestMiddlewareNotFoundSubrouter -> Subrouter`
- `TestMiddlewareNotFoundSubrouter -> PathPrefix`
- `TestMiddlewareNotFoundSubrouter -> Use`
- `TestMiddlewareNotFoundSubrouter -> HandlerFunc`
- `TestMiddlewareNotFoundSubrouter -> ServeHTTP`
- `TestMiddlewareNotFoundSubrouter -> NewRecorder`
- `TestMiddlewareNotFoundSubrouter -> newRequest`
- `TestMiddlewareMethodMismatchSubrouter -> NewRouter`
- `TestMiddlewareMethodMismatchSubrouter -> HandleFunc`
- `TestMiddlewareMethodMismatchSubrouter -> Write`
- `TestMiddlewareMethodMismatchSubrouter -> Subrouter`
- `TestMiddlewareMethodMismatchSubrouter -> PathPrefix`
- `TestMiddlewareMethodMismatchSubrouter -> Methods`
- `TestMiddlewareMethodMismatchSubrouter -> Use`
- `TestMiddlewareMethodMismatchSubrouter -> HandlerFunc`
- `TestMiddlewareMethodMismatchSubrouter -> ServeHTTP`
- `TestMiddlewareMethodMismatchSubrouter -> NewRecorder`
- `TestMiddlewareMethodMismatchSubrouter -> newRequest`
- `TestCORSMethodMiddleware -> Methods`
- `TestCORSMethodMiddleware -> HandleFunc`
- `TestCORSMethodMiddleware -> stringHandler`
- `TestCORSMethodMiddleware -> NewRouter`
- `TestCORSMethodMiddleware -> Use`
- `TestCORSMethodMiddleware -> CORSMethodMiddleware`
- `TestCORSMethodMiddleware -> NewRecorder`
- `TestCORSMethodMiddleware -> newRequest`
- `TestCORSMethodMiddleware -> ServeHTTP`
- `TestCORSMethodMiddleware -> Get`
- `TestCORSMethodMiddleware -> Header`
- `TestCORSMethodMiddlewareSubrouter -> StrictSlash`
- `TestCORSMethodMiddlewareSubrouter -> NewRouter`
- `TestCORSMethodMiddlewareSubrouter -> Subrouter`
- `TestCORSMethodMiddlewareSubrouter -> PathPrefix`
- `TestCORSMethodMiddlewareSubrouter -> Methods`
- `TestCORSMethodMiddlewareSubrouter -> HandleFunc`
- `TestCORSMethodMiddlewareSubrouter -> stringHandler`
- `TestCORSMethodMiddlewareSubrouter -> Use`
- `TestCORSMethodMiddlewareSubrouter -> CORSMethodMiddleware`
- `TestCORSMethodMiddlewareSubrouter -> NewRecorder`
- `TestCORSMethodMiddlewareSubrouter -> newRequest`
- `TestCORSMethodMiddlewareSubrouter -> ServeHTTP`
- `TestCORSMethodMiddlewareSubrouter -> Get`
- `TestCORSMethodMiddlewareSubrouter -> Header`
- `TestMiddlewareOnMultiSubrouter -> NewRouter`
- `TestMiddlewareOnMultiSubrouter -> Subrouter`
- `TestMiddlewareOnMultiSubrouter -> PathPrefix`
- `TestMiddlewareOnMultiSubrouter -> HandlerFunc`
- `TestMiddlewareOnMultiSubrouter -> Write`
- `TestMiddlewareOnMultiSubrouter -> HandleFunc`
- `TestMiddlewareOnMultiSubrouter -> Use`
- `TestMiddlewareOnMultiSubrouter -> ServeHTTP`
- `TestMiddlewareOnMultiSubrouter -> NewRecorder`
- `TestMiddlewareOnMultiSubrouter -> newRequest`

### mux.go
- `Match -> Middleware`
- `ServeHTTP -> Header`
- `ServeHTTP -> WriteHeader`
- `Handle -> Handler`
- `HandleFunc -> HandlerFunc`
- `methodNotAllowed -> WriteHeader`
- `methodNotAllowedHandler -> HandlerFunc`

### mux_httpserver_test.go
- `TestSchemeMatchers -> NewRouter`
- `TestSchemeMatchers -> Schemes`
- `TestSchemeMatchers -> HandleFunc`
- `TestSchemeMatchers -> Write`
- `TestSchemeMatchers -> Get`
- `rw -> Write`

### mux_test.go
- `TestHost -> Host`
- `TestPath -> Path`
- `TestPathPrefix -> PathPrefix`
- `TestSchemeHostPath -> Path`
- `TestSchemeHostPath -> Host`
- `TestSchemeHostPath -> Schemes`
- `TestHeaders -> Headers`
- `TestHeaders -> HeadersRegexp`
- `TestMethods -> Methods`
- `TestQueries -> Queries`
- `TestQueries -> Path`
- `TestQueries -> Host`
- `TestSchemes -> Host`
- `TestSchemes -> Schemes`
- `TestMatcherFunc -> MatcherFunc`
- `TestBuildVarsFunc -> BuildVarsFunc`
- `TestBuildVarsFunc -> Path`
- `TestBuildVarsFunc -> Subrouter`
- `TestBuildVarsFunc -> PathPrefix`
- `TestSubRouter -> Subrouter`
- `TestSubRouter -> Host`
- `TestSubRouter -> PathPrefix`
- `TestSubRouter -> Path`
- `TestSubRouter -> Methods`
- `TestSubRouter -> Schemes`
- `TestSubRouter -> Headers`
- `TestSubRouter -> Queries`
- `TestNamedRoutes -> NewRouter`
- `TestNamedRoutes -> Name`
- `TestNamedRoutes -> NewRoute`
- `TestNamedRoutes -> Subrouter`
- `TestNamedRoutes -> Get`
- `TestNameMultipleCalls -> NewRouter`
- `TestNameMultipleCalls -> Name`
- `TestNameMultipleCalls -> NewRoute`
- `TestNameMultipleCalls -> GetError`
- `TestStrictSlash -> NewRouter`
- `TestStrictSlash -> StrictSlash`
- `TestStrictSlash -> Path`
- `TestStrictSlash -> NewRoute`
- `TestStrictSlash -> Subrouter`
- `TestStrictSlash -> PathPrefix`
- `TestUseEncodedPath -> NewRouter`
- `TestUseEncodedPath -> UseEncodedPath`
- `TestUseEncodedPath -> Path`
- `TestUseEncodedPath -> NewRoute`
- `TestWalkSingleDepth -> NewRouter`
- `TestWalkSingleDepth -> Path`
- `TestWalkSingleDepth -> Handler`
- `TestWalkSingleDepth -> Walk`
- `route -> GetPathTemplate`
- `route -> GetError`
- `TestWalkNested -> NewRouter`
- `TestWalkNested -> Subrouter`
- `TestWalkNested -> Path`
- `TestWalkNested -> PathPrefix`
- `TestWalkNested -> Walk`
- `TestWalkSubrouters -> NewRouter`
- `TestWalkSubrouters -> Subrouter`
- `TestWalkSubrouters -> Path`
- `TestWalkSubrouters -> PathPrefix`
- `TestWalkSubrouters -> Methods`
- `TestWalkSubrouters -> Walk`
- `TestWalkSubrouters -> GetPathTemplate`
- `TestWalkErrorRoute -> NewRouter`
- `TestWalkErrorRoute -> Path`
- `TestWalkErrorRoute -> Walk`
- `TestWalkErrorMatcher -> NewRouter`
- `TestWalkErrorMatcher -> GetError`
- `TestWalkErrorMatcher -> Path`
- `TestWalkErrorMatcher -> Subrouter`
- `TestWalkErrorMatcher -> Walk`
- `TestWalkErrorHandler -> NewRouter`
- `TestWalkErrorHandler -> GetError`
- `TestWalkErrorHandler -> Path`
- `TestWalkErrorHandler -> Subrouter`
- `TestWalkErrorHandler -> Handler`
- `TestWalkErrorHandler -> Walk`
- `TestSubrouterErrorHandling -> NewRouter`
- `TestSubrouterErrorHandling -> HandlerFunc`
- `TestSubrouterErrorHandling -> Subrouter`
- `TestSubrouterErrorHandling -> PathPrefix`
- `TestSubrouterErrorHandling -> NewRecorder`
- `TestPanicOnCapturingGroups -> Path`
- `TestPanicOnCapturingGroups -> NewRoute`
- `TestPanicOnCapturingGroups -> NewRouter`
- `TestRouterInContext -> NewRouter`
- `TestRouterInContext -> Name`
- `TestRouterInContext -> HandleFunc`
- `TestRouterInContext -> CurrentRouter`
- `TestRouterInContext -> Get`
- `TestRouterInContext -> URL`
- `TestRouterInContext -> NewRecorder`
- `TestRouterInContext -> OmitRouterFromContext`
- `getRouteTemplate -> GetHostTemplate`
- `getRouteTemplate -> GetPathTemplate`
- `testRoute -> Match`
- `testRoute -> URL`
- `testRoute -> URLHost`
- `testRoute -> URLPath`
- `testTemplate -> GetPathTemplate`
- `testTemplate -> GetHostTemplate`
- `testMethods -> GetMethods`
- `testRegexp -> GetPathRegexp`
- `testQueriesRegexp -> GetQueriesRegexp`
- `testQueriesTemplates -> GetQueriesTemplates`
- `Test301Redirect -> NewRouter`
- `Test301Redirect -> Name`
- `Test301Redirect -> HandleFunc`
- `TestSkipClean -> NewRouter`
- `TestSkipClean -> SkipClean`
- `TestSkipClean -> Name`
- `TestSkipClean -> HandleFunc`
- `TestSkipClean -> NewRecorder`
- `TestSubrouterHeader -> NewRouter`
- `TestSubrouterHeader -> Subrouter`
- `TestSubrouterHeader -> Headers`
- `TestSubrouterHeader -> Name`
- `TestSubrouterHeader -> HandleFunc`
- `TestSubrouterHeader -> Match`
- `TestSubrouterHeader -> GetName`
- `TestSubrouterHeader -> NewRecorder`
- `TestNoMatchMethodErrorHandler -> NewRouter`
- `TestNoMatchMethodErrorHandler -> Methods`
- `TestNoMatchMethodErrorHandler -> HandleFunc`
- `TestNoMatchMethodErrorHandler -> Match`
- `TestNoMatchMethodErrorHandler -> NewRecorder`
- `TestMultipleDefinitionOfSamePathWithDifferentMethods -> NewRouter`
- `TestMultipleDefinitionOfSamePathWithDifferentMethods -> Methods`
- `TestMultipleDefinitionOfSamePathWithDifferentMethods -> HandleFunc`
- `TestMultipleDefinitionOfSamePathWithDifferentMethods -> Queries`
- `TestMultipleDefinitionOfSamePathWithDifferentMethods -> Match`
- `TestMultipleDefinitionOfSamePathWithDifferentQueries -> NewRouter`
- `TestMultipleDefinitionOfSamePathWithDifferentQueries -> Methods`
- `TestMultipleDefinitionOfSamePathWithDifferentQueries -> Queries`
- `TestMultipleDefinitionOfSamePathWithDifferentQueries -> HandleFunc`
- `TestMultipleDefinitionOfSamePathWithDifferentQueries -> Match`
- `TestErrMatchNotFound -> NewRouter`
- `TestErrMatchNotFound -> HandleFunc`
- `TestErrMatchNotFound -> Subrouter`
- `TestErrMatchNotFound -> PathPrefix`
- `TestErrMatchNotFound -> Match`
- `TestMethodsSubrouterCatchall -> NewRouter`
- `TestMethodsSubrouterCatchall -> HandlerFunc`
- `TestMethodsSubrouterCatchall -> PathPrefix`
- `TestMethodsSubrouterCatchall -> Subrouter`
- `TestMethodsSubrouterCatchall -> Methods`
- `TestMethodsSubrouterCatchall -> HandleFunc`
- `TestMethodsSubrouterStrictSlash -> NewRouter`
- `TestMethodsSubrouterStrictSlash -> Subrouter`
- `TestMethodsSubrouterStrictSlash -> PathPrefix`
- `TestMethodsSubrouterStrictSlash -> HandleFunc`
- `TestMethodsSubrouterStrictSlash -> Methods`
- `TestMethodsSubrouterStrictSlash -> Path`
- `TestMethodsSubrouterStrictSlash -> StrictSlash`
- `TestMethodsSubrouterPathPrefix -> NewRouter`
- `TestMethodsSubrouterPathPrefix -> HandleFunc`
- `TestMethodsSubrouterPathPrefix -> Subrouter`
- `TestMethodsSubrouterPathPrefix -> Methods`
- `TestMethodsSubrouterPathPrefix -> PathPrefix`
- `TestMethodsSubrouterSubrouter -> NewRouter`
- `TestMethodsSubrouterSubrouter -> Subrouter`
- `TestMethodsSubrouterSubrouter -> PathPrefix`
- `TestMethodsSubrouterSubrouter -> HandleFunc`
- `TestMethodsSubrouterSubrouter -> Methods`
- `TestMethodsSubrouterPathVariable -> NewRouter`
- `TestMethodsSubrouterPathVariable -> HandleFunc`
- `TestMethodsSubrouterPathVariable -> Subrouter`
- `TestMethodsSubrouterPathVariable -> Methods`
- `ExampleSetURLVars -> SetURLVars`
- `ExampleSetURLVars -> Vars`
- `testMethodsSubrouter -> NewRecorder`
- `testMethodsSubrouter -> Get`
- `TestSubrouterMatching -> PathPrefix`
- `TestSubrouterMatching -> Subrouter`
- `TestSubrouterMatching -> Path`
- `TestSubrouterMatching -> Host`
- `TestSubrouterMatching -> Queries`
- `TestSubrouterMatching -> Headers`
- `TestSubrouterMatching -> Methods`
- `TestSubrouterMatching -> Schemes`
- `TestSubrouterMatching -> NewRouter`
- `TestSubrouterMatching -> Match`
- `Test_copyRouteConf -> newRouteRegexp`
- `Test_copyRouteConf -> copyRouteConf`
- `TestMethodNotAllowed -> NewRouter`
- `TestMethodNotAllowed -> Methods`
- `TestMethodNotAllowed -> HandleFunc`
- `TestMethodNotAllowed -> NewRecorder`
- `TestMethodNotAllowedSubrouterWithSeveralRoutes -> NewRouter`
- `TestMethodNotAllowedSubrouterWithSeveralRoutes -> Subrouter`
- `TestMethodNotAllowedSubrouterWithSeveralRoutes -> PathPrefix`
- `TestMethodNotAllowedSubrouterWithSeveralRoutes -> Methods`
- `TestMethodNotAllowedSubrouterWithSeveralRoutes -> HandleFunc`
- `TestMethodNotAllowedSubrouterWithSeveralRoutes -> NewRecorder`
- `TestSubrouterCustomMethodNotAllowed -> NewRouter`
- `TestSubrouterCustomMethodNotAllowed -> Methods`
- `TestSubrouterCustomMethodNotAllowed -> HandleFunc`
- `TestSubrouterCustomMethodNotAllowed -> Subrouter`
- `TestSubrouterCustomMethodNotAllowed -> PathPrefix`
- `TestSubrouterCustomMethodNotAllowed -> NewRecorder`
- `tt -> NewRecorder`
- `TestSubrouterNotFound -> NewRouter`
- `TestSubrouterNotFound -> Methods`
- `TestSubrouterNotFound -> HandleFunc`
- `TestSubrouterNotFound -> Subrouter`
- `TestSubrouterNotFound -> Path`
- `TestSubrouterNotFound -> NewRecorder`
- `TestContextMiddleware -> HandlerFunc`
- `TestContextMiddleware -> NewRouter`
- `TestContextMiddleware -> Handle`
- `TestContextMiddleware -> Vars`
- `TestContextMiddleware -> NewRecorder`
- `TestGetVarNames -> NewRouter`
- `TestGetVarNames -> Queries`
- `TestGetVarNames -> Path`
- `TestGetVarNames -> Host`
- `TestGetVarNames -> GetVarNames`
- `TestPopulateContext -> NewRouter`
- `TestPopulateContext -> OmitRouteFromContext`
- `TestPopulateContext -> Vars`
- `TestPopulateContext -> CurrentRoute`
- `TestPopulateContext -> GetName`
- `TestPopulateContext -> HandlerFunc`
- `TestPopulateContext -> Path`
- `TestPopulateContext -> Name`
- `TestPopulateContext -> NewRecorder`
- `BenchmarkPopulateContext -> NewRouter`
- `BenchmarkPopulateContext -> OmitRouteFromContext`
- `BenchmarkPopulateContext -> HandlerFunc`
- `BenchmarkPopulateContext -> Path`
- `BenchmarkPopulateContext -> Name`
- `BenchmarkPopulateContext -> NewRecorder`

### old_test.go
- `TestRouteMatchers -> NewRouter`
- `TestRouteMatchers -> Headers`
- `TestRouteMatchers -> Schemes`
- `TestRouteMatchers -> Methods`
- `TestRouteMatchers -> Queries`
- `TestRouteMatchers -> Path`
- `TestRouteMatchers -> Host`
- `TestRouteMatchers -> NewRoute`
- `TestRouteMatchers -> PathPrefix`
- `TestRouteMatchers -> Match`
- `shouldMatch -> Match`
- `TestHeaderMatcher -> Match`
- `TestHostMatcher -> Match`
- `TestMethodMatcher -> Match`
- `TestPathMatcher -> Match`
- `TestSchemeMatcher -> Match`
- `TestUrlBuilding -> URL`
- `TestUrlBuilding -> NewRouter`
- `TestUrlBuilding -> Name`
- `TestUrlBuilding -> HandleFunc`
- `TestUrlBuilding -> Get`
- `TestMatchedRouteName -> NewRouter`
- `TestMatchedRouteName -> Name`
- `TestMatchedRouteName -> Path`
- `TestMatchedRouteName -> NewRoute`
- `TestMatchedRouteName -> Match`
- `TestMatchedRouteName -> GetName`
- `TestSubRouting -> NewRouter`
- `TestSubRouting -> Subrouter`
- `TestSubRouting -> Host`
- `TestSubRouting -> NewRoute`
- `TestSubRouting -> Name`
- `TestSubRouting -> Path`
- `TestSubRouting -> Match`
- `TestSubRouting -> URL`
- `TestSubRouting -> Get`
- `TestVariableNames -> Path`
- `TestVariableNames -> Host`
- `TestRedirectSlash -> NewRouter`
- `TestRedirectSlash -> StrictSlash`
- `TestRedirectSlash -> NewRoute`
- `TestRedirectSlash -> Path`
- `TestRedirectSlash -> Match`
- `TestRedirectSlash -> ServeHTTP`
- `TestRedirectSlash -> Get`
- `TestNewRegexp -> newRouteRegexp`
- `__module__ -> Host`
- `__module__ -> NewRoute`
- `__module__ -> NewRouter`
- `__module__ -> Path`
- `__module__ -> Schemes`

### regexp.go
- `setMatch -> replaceURLPath`

### regexp_test.go
- `Test_newRouteRegexp_Errors -> newRouteRegexp`
- `Test_findFirstQueryKey -> findFirstQueryKey`
- `Benchmark_findQueryKey -> findFirstQueryKey`

### route.go
- `Match -> setMatch`
- `Match -> matchMapWithString`
- `Match -> matchMapWithRegex`
- `Match -> matchInArray`
- `GetHandlerWithMiddlewares -> Middleware`
- `addRegexpMatcher -> newRouteRegexp`
- `addRegexpMatcher -> uniqueVars`
- `Headers -> mapFromPairsToString`
- `HeadersRegexp -> mapFromPairsToRegex`
- `Subrouter -> copyRouteConf`
- `URL -> url`
- `URLHost -> url`
- `URLPath -> url`
- `prepareVars -> mapFromPairsToString`

### route_test.go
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

### test_helpers.go
- `SetURLVars -> requestWithVars`

## Module Dependencies

**bench_test.go** depends on:
- calls `HandleFunc, OmitRouteFromContext, ServeHTTP` from `mux.go`
- calls `ServeHTTP` from `mux_test.go`
- calls `NewRecorder` from `old_test.go`

**example_authentication_middleware_test.go** depends on:
- `github.com/gorilla/mux`
- calls `Use` from `middleware.go`
- calls `Get, HandleFunc, NewRouter, ServeHTTP` from `mux.go`
- calls `ServeHTTP` from `mux_test.go`
- calls `HandlerFunc` from `route.go`

**example_cors_method_middleware_test.go** depends on:
- `github.com/gorilla/mux`
- calls `CORSMethodMiddleware, Use` from `middleware.go`
- calls `Get, HandleFunc, Methods, NewRouter, ServeHTTP` from `mux.go`
- calls `Header, ServeHTTP` from `mux_test.go`
- calls `Header, NewRecorder` from `old_test.go`
- calls `Methods` from `route.go`

**example_route_test.go** depends on:
- `github.com/gorilla/mux`
- calls `Match, NewRoute, NewRouter` from `mux.go`
- calls `Match` from `regexp.go`
- calls `HeadersRegexp, Match` from `route.go`

**example_route_vars_test.go** depends on:
- `github.com/gorilla/mux`
- calls `Host, NewRouter, Path, Queries` from `mux.go`
- calls `GetVarNames, Host, Path, Queries, URL` from `route.go`

**middleware.go** depends on:
- calls `Match, ServeHTTP` from `mux.go`
- calls `Header, ServeHTTP` from `mux_test.go`
- calls `Header` from `old_test.go`
- calls `Match` from `regexp.go`
- calls `GetMethods, HandlerFunc, Match` from `route.go`

**middleware_test.go** depends on:
- calls `CORSMethodMiddleware, Use, useInterface` from `middleware.go`
- calls `Get, HandleFunc, Methods, NewRouter, PathPrefix, ServeHTTP, StrictSlash` from `mux.go`
- calls `Header, ServeHTTP, Write, newRequest, stringHandler` from `mux_test.go`
- calls `Header, NewRecorder, Write` from `old_test.go`
- calls `HandlerFunc, Methods, PathPrefix, Subrouter` from `route.go`

**mux.go** depends on:
- `regexp`
- calls `Middleware` from `example_authentication_middleware_test.go`
- calls `Middleware` from `middleware.go`
- calls `Middleware` from `middleware_test.go`
- calls `Header, ServeHTTP, WriteHeader` from `mux_test.go`
- calls `Header, WriteHeader` from `old_test.go`
- calls `Match` from `regexp.go`
- calls `BuildVarsFunc, Handler, HandlerFunc, Headers, Host, Match, MatcherFunc, Methods, Name, Path, PathPrefix, Queries, Schemes` from `route.go`

**mux_httpserver_test.go** depends on:
- calls `Get, HandleFunc, NewRouter, Schemes` from `mux.go`
- calls `Write` from `mux_test.go`
- calls `Write` from `old_test.go`
- calls `Schemes` from `route.go`

**mux_test.go** depends on:
- calls `BuildVarsFunc, CurrentRoute, CurrentRouter, Get, Handle, HandleFunc, Headers, Host, Match, MatcherFunc, Methods, Name, NewRoute, NewRouter, OmitRouteFromContext, OmitRouterFromContext, Path, PathPrefix, Queries, Schemes, ServeHTTP, SkipClean, StrictSlash, UseEncodedPath, Vars, Walk, copyRouteConf` from `mux.go`
- calls `NewRecorder, Write, WriteHeader` from `old_test.go`
- calls `Match, newRouteRegexp` from `regexp.go`
- calls `BuildVarsFunc, GetError, GetHostTemplate, GetMethods, GetName, GetPathRegexp, GetPathTemplate, GetQueriesRegexp, GetQueriesTemplates, GetVarNames, Handler, HandlerFunc, Headers, HeadersRegexp, Host, Match, MatcherFunc, Methods, Name, Path, PathPrefix, Queries, Schemes, SkipClean, Subrouter, URL, URLHost, URLPath` from `route.go`
- calls `SetURLVars` from `test_helpers.go`

**old_test.go** depends on:
- calls `Get, HandleFunc, Headers, Host, Match, Methods, Name, NewRoute, NewRouter, Path, PathPrefix, Queries, Schemes, ServeHTTP, StrictSlash` from `mux.go`
- calls `ServeHTTP, Write` from `mux_test.go`
- calls `Match, newRouteRegexp` from `regexp.go`
- calls `GetName, Headers, Host, Match, Methods, Name, Path, PathPrefix, Queries, Schemes, Subrouter, URL` from `route.go`

**regexp.go** depends on:
- calls `replaceURLPath` from `mux.go`

**regexp_test.go** depends on:
- calls `findFirstQueryKey, newRouteRegexp` from `regexp.go`

**route.go** depends on:
- `regexp`
- calls `Middleware` from `example_authentication_middleware_test.go`
- calls `Middleware` from `middleware.go`
- calls `Middleware` from `middleware_test.go`
- calls `Match, copyRouteConf, mapFromPairsToRegex, mapFromPairsToString, matchInArray, matchMapWithRegex, matchMapWithString, uniqueVars` from `mux.go`
- calls `Match, newRouteRegexp, setMatch, url` from `regexp.go`

**route_test.go** depends on:
- `regexp`
- calls `CurrentRoute, Handle, HandleFunc, Host, NewRouter, Queries, ServeHTTP` from `mux.go`
- calls `ServeHTTP, newRequest` from `mux_test.go`
- calls `NewRecorder` from `old_test.go`
- calls `GetMetadata, GetMetadataValue, GetMetadataValueOr, Host, Metadata, Queries` from `route.go`

**test_helpers.go** depends on:
- calls `requestWithVars` from `mux.go`

