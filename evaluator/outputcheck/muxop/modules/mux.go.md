# mux.go

**Path:** `mux.go`

**Language:** Go

## Imports
- `context`
- `errors`
- `fmt`
- `net/http`
- `net/url`
- `path`
- `regexp`

## Functions

### Module-level Functions

#### NewRouter
- **Intent:** NewRouter initializes a new Router instance.
- **Parameters:** None
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### copyRouteConf
- **Intent:** copyRouteConf creates a copy of a route configuration object.
- **Parameters:** r routeConf
- **Returns:** inferred
- **Calls:** copyRouteRegexp
- **Variables:** c, _, q

#### copyRouteRegexp
- **Intent:** copyRouteRegexp is used to create a copy of a route regexp object.
- **Parameters:** r *routeRegexp
- **Returns:** inferred
- **Calls:** None
- **Variables:** c

#### Match
- **Intent:** Match checks if a request matches a specific route pattern.
- **Parameters:** req *http.Request, match *RouteMatch
- **Returns:** bool
- **Calls:** Match, Middleware
- **Variables:** _, route, i

#### ServeHTTP
- **Intent:** ServeHTTP handles HTTP requests by routing them to appropriate handlers and cleaning paths.
- **Parameters:** w http.ResponseWriter, req *http.Request
- **Returns:** None
- **Calls:** cleanPath, Header, replaceURLPath, WriteHeader, Match, requestWithVars, requestWithRouteAndVars, requestWithRouter, methodNotAllowedHandler, ServeHTTP
- **Variables:** path, p

#### Get
- **Intent:** Get retrieves a route configuration from the registry by name.
- **Parameters:** name string
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### GetRoute
- **Intent:** StrictSlash enables or disables strict slash matching for routes.
- **Parameters:** name string
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### StrictSlash
- **Intent:** SkipClean allows or disallows URL path cleanup during routing.
- **Parameters:** value bool
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### SkipClean
- **Intent:** OmitRouteFromContext adds or removes the router context key from an HTTP request.
- **Parameters:** value bool
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### OmitRouteFromContext
- **Intent:** OmitRouterFromContext is used to control whether the router context is included in requests.
- **Parameters:** value bool
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### OmitRouterFromContext
- **Intent:** UseEncodedPath enables or disables encoded path matching for routes.
- **Parameters:** value bool
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### UseEncodedPath
- **Intent:** NewRoute creates a new route instance using a configuration object.
- **Parameters:** None
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### NewRoute
- **Intent:** Name initializes the name of a route.
- **Parameters:** None
- **Returns:** inferred
- **Calls:** copyRouteConf
- **Variables:** route

#### Name
- **Intent:** Handle registers a handler function for a specific path.
- **Parameters:** name string
- **Returns:** inferred
- **Calls:** Name, NewRoute
- **Variables:** None

#### Handle
- **Intent:** HandleFunc registers a handler function with an HTTP method.
- **Parameters:** path string, handler http.Handler
- **Returns:** inferred
- **Calls:** Handler, Path, NewRoute
- **Variables:** None

#### HandleFunc
- **Intent:** Headers adds multiple headers to a request with a specific template.
- **Parameters:** path string, f func(http.ResponseWriter,
	*http.Request)
- **Returns:** inferred
- **Calls:** HandlerFunc, Path, NewRoute
- **Variables:** None

#### Headers
- **Intent:** Host sets the host header in the request with a specific template.
- **Parameters:** pairs ...string
- **Returns:** inferred
- **Calls:** Headers, NewRoute
- **Variables:** None

#### Host
- **Intent:** MatcherFunc is used to create a matcher function from a custom function.
- **Parameters:** tpl string
- **Returns:** inferred
- **Calls:** Host, NewRoute
- **Variables:** None

#### MatcherFunc
- **Intent:** Methods adds multiple HTTP methods to a route.
- **Parameters:** f MatcherFunc
- **Returns:** inferred
- **Calls:** MatcherFunc, NewRoute
- **Variables:** None

#### Methods
- **Intent:** Path sets the path template for the route.
- **Parameters:** methods ...string
- **Returns:** inferred
- **Calls:** Methods, NewRoute
- **Variables:** None

#### Path
- **Intent:** PathPrefix sets the prefix template for the route.
- **Parameters:** tpl string
- **Returns:** inferred
- **Calls:** Path, NewRoute
- **Variables:** None

#### PathPrefix
- **Intent:** Queries adds multiple query parameters to the request with a specific template.
- **Parameters:** tpl string
- **Returns:** inferred
- **Calls:** PathPrefix, NewRoute
- **Variables:** None

#### Queries
- **Intent:** Schemes adds multiple URL schemes to the route.
- **Parameters:** pairs ...string
- **Returns:** inferred
- **Calls:** Queries, NewRoute
- **Variables:** None

#### Schemes
- **Intent:** BuildVarsFunc builds the variable map for a route with a custom function.
- **Parameters:** schemes ...string
- **Returns:** inferred
- **Calls:** Schemes, NewRoute
- **Variables:** None

#### BuildVarsFunc
- **Intent:** Walk traverses the routes and executes a provided callback function.
- **Parameters:** f BuildVarsFunc
- **Returns:** inferred
- **Calls:** BuildVarsFunc, NewRoute
- **Variables:** None

#### Walk
- **Intent:** walk is the recursive helper function used by the Walk method.
- **Parameters:** walkFn WalkFunc
- **Returns:** inferred
- **Calls:** walk
- **Variables:** None

#### walk
- **Intent:** Vars retrieves the value of a specific variable from the request.
- **Parameters:** walkFn WalkFunc, ancestors []*Route
- **Returns:** None
- **Calls:** walk
- **Variables:** _, t, err, sr, h, ok

#### Vars
- **Intent:** CurrentRoute returns the current route from the HTTP request context.
- **Parameters:** r *http.Request
- **Returns:** None
- **Calls:** None
- **Variables:** rv

#### CurrentRoute
- **Intent:** CurrentRouter returns the current router from the HTTP request context.
- **Parameters:** r *http.Request
- **Returns:** None
- **Calls:** None
- **Variables:** rv

#### CurrentRouter
- **Intent:** requestWithVars creates a new request with additional variables.
- **Parameters:** r *http.Request
- **Returns:** None
- **Calls:** None
- **Variables:** rv

#### requestWithVars
- **Intent:** requestWithRouteAndVars creates a new request with an existing route and additional variables.
- **Parameters:** r *http.Request, vars map[string]string
- **Returns:** inferred
- **Calls:** None
- **Variables:** ctx

#### requestWithRouteAndVars
- **Intent:** requestWithRouter creates a new request with an existing router.
- **Parameters:** r *http.Request, route *Route, vars map[string]string
- **Returns:** inferred
- **Calls:** None
- **Variables:** ctx

#### requestWithRouter
- **Intent:** cleanPath removes unnecessary path components to normalize the request path.
- **Parameters:** r *http.Request, router *Router
- **Returns:** inferred
- **Calls:** None
- **Variables:** ctx

#### cleanPath
- **Intent:** replaceURLPath modifies the URL path by replacing a specified substring with another string.
- **Parameters:** p string
- **Returns:** inferred
- **Calls:** None
- **Variables:** np

#### replaceURLPath
- **Intent:** uniqueVars checks for duplicate variable names in two arrays and returns an error if found.
- **Parameters:** u *url.URL, p string
- **Returns:** inferred
- **Calls:** None
- **Variables:** u2

#### uniqueVars
- **Intent:** checkPairs ensures that all provided pairs are valid header names.
- **Parameters:** s1, s2 []string
- **Returns:** None
- **Calls:** None
- **Variables:** _, v1, v2

#### checkPairs
- **Intent:** mapFromPairsToString converts a slice of strings to a comma-separated string.
- **Parameters:** pairs ...string
- **Returns:** inferred
- **Calls:** None
- **Variables:** length

#### mapFromPairsToString
- **Intent:** mapFromPairsToRegex converts a slice of strings to a regular expression pattern.
- **Parameters:** pairs ...string
- **Returns:** inferred
- **Calls:** checkPairs
- **Variables:** length, err, m, i

#### mapFromPairsToRegex
- **Intent:** matchInArray checks if an element exists in an array.
- **Parameters:** pairs ...string
- **Returns:** inferred
- **Calls:** checkPairs
- **Variables:** length, err, m, i, regex

#### matchInArray
- **Intent:** matchMapWithString compares two maps and checks for matches based on the provided canonical key.
- **Parameters:** arr []string, value string
- **Returns:** bool
- **Calls:** None
- **Variables:** _, v

#### matchMapWithString
- **Intent:** matchMapWithRegex compares two maps using regular expressions.
- **Parameters:** toCheck map[string]string, toMatch map[string][]string, canonicalKey bool
- **Returns:** bool
- **Calls:** None
- **Variables:** k, v, values, valueExists, _, value

#### matchMapWithRegex
- **Intent:** methodNotAllowed returns a handler function that sets the appropriate HTTP response for a 405 Method Not Allowed error.
- **Parameters:** toCheck map[string]*regexp.Regexp, toMatch map[string][]string, canonicalKey bool
- **Returns:** bool
- **Calls:** None
- **Variables:** k, v, values, valueExists, _, value

#### methodNotAllowed
- **Intent:** methodNotAllowedHandler is used as a default HTTP handler for 405 Method Not Allowed errors.
- **Parameters:** w http.ResponseWriter, r *http.Request
- **Returns:** void
- **Calls:** WriteHeader
- **Variables:** None

#### methodNotAllowedHandler
- **Intent:** Walk traverses the routes and executes a provided callback function.
- **Parameters:** None
- **Returns:** inferred
- **Calls:** HandlerFunc
- **Variables:** None

## Internal Call Relationships
- `copyRouteConf -> copyRouteRegexp`
- `Match -> Match`
- `Match -> Middleware`
- `ServeHTTP -> cleanPath`
- `ServeHTTP -> Header`
- `ServeHTTP -> replaceURLPath`
- `ServeHTTP -> WriteHeader`
- `ServeHTTP -> Match`
- `ServeHTTP -> requestWithVars`
- `ServeHTTP -> requestWithRouteAndVars`
- `ServeHTTP -> requestWithRouter`
- `ServeHTTP -> methodNotAllowedHandler`
- `ServeHTTP -> ServeHTTP`
- `NewRoute -> copyRouteConf`
- `Name -> Name`
- `Name -> NewRoute`
- `Handle -> Handler`
- `Handle -> Path`
- `Handle -> NewRoute`
- `HandleFunc -> HandlerFunc`
- `HandleFunc -> Path`
- `HandleFunc -> NewRoute`
- `Headers -> Headers`
- `Headers -> NewRoute`
- `Host -> Host`
- `Host -> NewRoute`
- `MatcherFunc -> MatcherFunc`
- `MatcherFunc -> NewRoute`
- `Methods -> Methods`
- `Methods -> NewRoute`
- `Path -> Path`
- `Path -> NewRoute`
- `PathPrefix -> PathPrefix`
- `PathPrefix -> NewRoute`
- `Queries -> Queries`
- `Queries -> NewRoute`
- `Schemes -> Schemes`
- `Schemes -> NewRoute`
- `BuildVarsFunc -> BuildVarsFunc`
- `BuildVarsFunc -> NewRoute`
- `Walk -> walk`
- `walk -> walk`
- `mapFromPairsToString -> checkPairs`
- `mapFromPairsToRegex -> checkPairs`
- `methodNotAllowed -> WriteHeader`
- `methodNotAllowedHandler -> HandlerFunc`

## Entry Points
> These functions are never called from anywhere in the project.

- `methodNotAllowed`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `GetRoute` — never called

## Exported Functions
> Not called within this file but used by other files in the project.

- `NewRouter`
- `Get`
- `StrictSlash`
- `SkipClean`
- `OmitRouteFromContext`
- `OmitRouterFromContext`
- `UseEncodedPath`
- `Vars`
- `CurrentRoute`
- `CurrentRouter`
- `uniqueVars`
- `matchInArray`
- `matchMapWithString`
- `matchMapWithRegex`
- `Handle`
- `HandleFunc`
- `Walk`
- `mapFromPairsToString`
- `mapFromPairsToRegex`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `NewRoute` — called by 12 function(s)
- `Path` — called by 3 function(s)
- `Match` — called by 2 function(s)
- `WriteHeader` — called by 2 function(s)
- `HandlerFunc` — called by 2 function(s)

## Recursive Functions
> These functions call themselves directly.

- `Match` — calls itself directly
- `ServeHTTP` — calls itself directly
- `Name` — calls itself directly
- `Path` — calls itself directly
- `Headers` — calls itself directly
- `Host` — calls itself directly
- `MatcherFunc` — calls itself directly
- `Methods` — calls itself directly
- `PathPrefix` — calls itself directly
- `Queries` — calls itself directly
- `Schemes` — calls itself directly
- `BuildVarsFunc` — calls itself directly
- `walk` — calls itself directly

## Longest Execution Path
- `Handle → NewRoute → copyRouteConf → copyRouteRegexp`

