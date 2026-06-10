# index.d.ts

**Path:** `index.d.ts`

**Language:** TypeScript

## Imports
- `import * as express from 'express';`

## Functions

### Module-level Functions

#### jwtAuthz
- **Intent:** The jwtAuthz function is used to authenticate and authorize requests in an Express application based on the provided scopes. It checks if the incoming JWT token contains the required scopes specified in the expectedScopes parameter. If the token lacks any of these scopes, the request will be rejected with a 401 Unauthorized status code.
- **Parameters:** expectedScopes: jwtAuthz.AuthzScopes, options?: jwtAuthz.AuthzOptions
- **Returns:** : express.Handler
- **Calls:** None
- **Variables:** None


## Exported Functions
> Not called within this file but used by other files in the project.

- `jwtAuthz`

## Most Critical Functions
> Ranked by how many other functions depend on them.


