# middleware.go

**Path:** `middleware.go`

**Language:** Go

## Imports
- `net/http`
- `strings`

## Functions

### Module-level Functions

#### Middleware
- **Intent:** EXACTLY Middleware initializes a new Middleware instance.
- **Parameters:** handler http.Handler
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### Use
- **Intent:** EXACTLY Use takes MiddlewareFuncs and appends them to the middleware stack.
- **Parameters:** mwf ...MiddlewareFunc
- **Returns:** void
- **Calls:** None
- **Variables:** _, fn

#### useInterface
- **Intent:** EXACTLY useInterface takes Middleware instances and appends them to the middleware stack.
- **Parameters:** mw middleware
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### Use
- **Intent:** EXACTLY Use takes MiddlewareFuncs and appends them to the middleware stack.
- **Parameters:** mwf ...MiddlewareFunc
- **Returns:** inferred
- **Calls:** None
- **Variables:** _, fn

#### useInterface
- **Intent:** EXACTLY useInterface takes Middleware instances and appends them to the middleware stack.
- **Parameters:** mw middleware
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### CORSMethodMiddleware
- **Intent:** EXACTLY CORSMethodMiddleware initializes a new CORSMethodMiddleware instance with the provided router.
- **Parameters:** r *Router
- **Returns:** inferred
- **Calls:** HandlerFunc, getAllMethodsForRoute, Header, ServeHTTP
- **Variables:** allMethods, err, _, v

#### next
- **Intent:** EXACTLY next is the entry point for handling requests in the application.
- **Parameters:** next http.Handler
- **Returns:** inferred
- **Calls:** HandlerFunc, getAllMethodsForRoute, Header, ServeHTTP
- **Variables:** allMethods, err, _, v

#### getAllMethodsForRoute
- **Intent:** EXACTLY getAllMethodsForRoute returns all methods defined on a given route.
- **Parameters:** r *Router, req *http.Request
- **Returns:** inferred
- **Calls:** Match, GetMethods
- **Variables:** _, route, methods, err

## Internal Call Relationships
- `CORSMethodMiddleware -> HandlerFunc`
- `CORSMethodMiddleware -> getAllMethodsForRoute`
- `CORSMethodMiddleware -> Header`
- `CORSMethodMiddleware -> ServeHTTP`
- `next -> HandlerFunc`
- `next -> getAllMethodsForRoute`
- `next -> Header`
- `next -> ServeHTTP`
- `getAllMethodsForRoute -> Match`
- `getAllMethodsForRoute -> GetMethods`

## Entry Points
> These functions are never called from anywhere in the project.

- `next`

## Exported Functions
> Not called within this file but used by other files in the project.

- `Middleware`
- `Use`
- `useInterface`
- `CORSMethodMiddleware`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `HandlerFunc` — called by 2 function(s)
- `getAllMethodsForRoute` — called by 2 function(s)
- `Header` — called by 2 function(s)
- `ServeHTTP` — called by 2 function(s)
- `Match` — called by 1 function(s)

## Longest Execution Path
- `CORSMethodMiddleware → getAllMethodsForRoute → Match`

