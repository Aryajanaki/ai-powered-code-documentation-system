# Architecture Overview

## Summary
index.d.ts defines TypeScript types for the application's HTTP routes and controllers. index.js is the main entry point of the application that initializes Express and handles routing, middleware, and route protection. index.tests.js contains unit tests to ensure the application functions as expected, including testing routes, middleware, and JWT authentication.

## Component Responsibilities

### index.d.ts
- **Functions (1):** jwtAuthz
- **Imports:** `import * as express from 'express';`

### index.js
- **Functions (11):** expectedScopes, req, error, res, err_message, userScopes, scopeKey, userKey, allowed, scope, scope

### index.tests.js
- **Functions (70):** expect, jwtAuthz, it, createResponse, createResponse, params, header, content, status, send, append, assert, expectedScopes, expectedScopes, req, res, done, expectedScopes, req, error, expectedScopes, expectedScopes, req, res, expectedScopes, expectedScopes, req, res, expectedScopes, expectedScopes, req, res, expectedScopes, expectedScopes, req, res, expectedScopes, expectedScopes, req, res, expectedScopes, expectedScopes, req, res, expectedScopes, expectedScopes, req, res, expectedScopes, expectedScopes, req, res, it, done, done, req, done, req, done, req, done, req, done, req, done, req, done, req, done, req

## Data Flow (Cross-File Calls)

### index.js
- `res -> append`
- `res -> send`
- `res -> status`

## Module Dependencies

**index.js** depends on:
- calls `append, error, send, status` from `index.tests.js`

**index.tests.js** depends on:
- calls `jwtAuthz` from `index.d.ts`

