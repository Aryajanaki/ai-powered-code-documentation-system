# regexp.go

**Path:** `regexp.go`

**Language:** Go

## Imports
- `bytes`
- `fmt`
- `net/http`
- `net/url`
- `regexp`
- `strconv`
- `strings`

## Functions

### Module-level Functions

#### newRouteRegexp
- **Intent:** The newRouteRegexp function takes a string tpl, a regular expression type typ, and route regexp options as input, and returns an inferred regular expression based on the provided template and options. It utilizes various helper functions such as braceIndices, varGroupName, HasSuffix, len, make, WriteByte, Index, Errorf, WriteString, QuoteMeta, RegexpCompileFunc, SplitN, String, NumSubexp, panic, Sprintf, and Contains to compile the regular expression from the template. The function is designed to be used for parsing and validating URL patterns in a web application, handling brace indices and variable group names efficiently.
- **Parameters:** tpl string, typ regexpType, options routeRegexpOptions
- **Returns:** inferred
- **Calls:** braceIndices, varGroupName
- **Variables:** idxs, errBraces, template, defaultPattern, endSlash, varsN, varsR, i, raw, tag, groupName, queryVal, patternStr, reg, errCompile

#### Match
- **Intent:** The Match function in Go is designed to analyze an HTTP request and determine if it matches a specified route. It takes a pointer to an http.Request object and a pointer to a RouteMatch object as parameters. The function returns an inferred match or a boolean indicating that no match was found. The function makes calls to helper functions like getHost, matchQueryString, Index, MatchString, and EscapedPath to process the request and route information.
- **Parameters:** req *http.Request, match *RouteMatch
- **Returns:** inferred
- **Calls:** getHost, matchQueryString
- **Variables:** host, i, path

#### url
- **Intent:** The url function in Go is a tool for building and parsing URLs. It can take a map of parameters to encode into the URL, and it also supports query escaping and string formatting. It returns a slice of inferred values or an error if there's a problem with the input.
- **Parameters:** values map[string]string
- **Returns:** inferred
- **Calls:** None
- **Variables:** urlValues, k, v, value, ok, rv

#### getURLQuery
- **Intent:** The getURLQuery function takes an HTTP request and extracts a query string value for a specific key. It uses the findFirstQueryKey function to find the first occurrence of the key, then splits the query string into individual parts using the SplitN function from the Go standard library. The extracted value is stored in the variable val, and it is returned by the function as a string.
- **Parameters:** req *http.Request
- **Returns:** str
- **Calls:** findFirstQueryKey
- **Variables:** templateKey, val, ok

#### findFirstQueryKey
- **Intent:** The findFirstQueryKey function searches for the first occurrence of a specified key in a given raw query string and returns it as a string.
- **Parameters:** rawQuery, key string
- **Returns:** str
- **Calls:** None
- **Variables:** query, foundKey, i, keyString, err, valueString

#### matchQueryString
- **Intent:** The matchQueryString function takes an HTTP request and checks if the specified query string parameter exists, returning a boolean value indicating whether it does.
- **Parameters:** req *http.Request
- **Returns:** inferred
- **Calls:** getURLQuery
- **Variables:** None

#### braceIndices
- **Intent:** The braceIndices function identifies the starting indices of braces within a given string s.
- **Parameters:** s string
- **Returns:** inferred
- **Calls:** None
- **Variables:** i

#### varGroupName
- **Intent:** The function varGroupName takes an integer index as a parameter and returns a string. It uses the Itoa function to convert the integer into its corresponding string representation, although this is not explicitly mentioned in the documentation. The file containing this function has a large size, indicating it could be complex or contain numerous lines of code.
- **Parameters:** idx int
- **Returns:** str
- **Calls:** None
- **Variables:** None

#### setMatch
- **Intent:** The setMatch function takes an HTTP request (req), a route match object (m), and a route object (r) as parameters. It then processes these inputs to determine the match status of the route based on various factors such as host, variable extraction, URL path replacement, and query parameter handling. The function calls several other functions like getHost, extractVars, replaceURLPath, and getURLQuery to facilitate this process.
- **Parameters:** req *http.Request, m *RouteMatch, r *Route
- **Returns:** void
- **Calls:** getHost, extractVars, replaceURLPath, getURLQuery
- **Variables:** host, i, matches, path, p1, p2, p, u, _, q, queryURL

#### getHost
- **Intent:** The getHost function takes an HTTP request (*http.Request) as input and returns the host name or IP address that the client sent its request from, inferred from the request's URL.
- **Parameters:** r *http.Request
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### extractVars
- **Intent:** The extractVars function takes an input string, a list of matched indices in the string, a list of variable names, and an output map to store the extracted variables. It iterates through the matches, extracts the corresponding substrings from the input string based on the matched indices, and maps them to their respective variable names. The resulting map is returned as the output.
- **Parameters:** input string, matches []int, names []string, output map[string]string
- **Returns:** inferred
- **Calls:** None
- **Variables:** i, name

## Internal Call Relationships
- `newRouteRegexp -> braceIndices`
- `newRouteRegexp -> varGroupName`
- `Match -> getHost`
- `Match -> matchQueryString`
- `getURLQuery -> findFirstQueryKey`
- `matchQueryString -> getURLQuery`
- `setMatch -> getHost`
- `setMatch -> extractVars`
- `setMatch -> replaceURLPath`
- `setMatch -> getURLQuery`

## Exported Functions
> Not called within this file but used by other files in the project.

- `url`
- `newRouteRegexp`
- `Match`
- `setMatch`

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `getHost` — called by 2 function(s)
- `getURLQuery` — called by 2 function(s)
- `braceIndices` — called by 1 function(s)
- `varGroupName` — called by 1 function(s)
- `matchQueryString` — called by 1 function(s)

## Longest Execution Path
- `Match → matchQueryString → getURLQuery → findFirstQueryKey`

