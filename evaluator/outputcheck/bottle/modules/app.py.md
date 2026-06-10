# app.py

**Path:** `app.py`

**Language:** Python

## Imports
- `from bottle import route, view, response`
- `import bottle`
- `import markdown`
- `import os, sys`
- `import re`
- `import codecs`
- `import glob`
- `import datetime`
- `import cgi`
- `import functools`

## Member Variables

### Page
- **pagedir**
- **cachedir**
- **options**

## Functions

### Page

#### __init__
- **Intent:** __init__ initializes a new Page instance with the given name.
- **Parameters:** self, name
- **Returns:** void
- **Calls:** None
- **Variables:** name, filename, cachename

#### exists
- **Intent:** exists checks if a page exists based on its name.
- **Parameters:** self
- **Returns:** inferred
- **Calls:** exists
- **Variables:** None

#### rawfile
- **Intent:** rawfile opens a file for reading.
- **Parameters:** self
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### raw
- **Intent:** raw reads the content of a file.
- **Parameters:** self
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### cachefile
- **Intent:** cachefile checks and creates a cache filename.
- **Parameters:** self
- **Returns:** inferred
- **Calls:** exists, markdown
- **Variables:** html

#### html
- **Intent:** html reads the HTML content of a file.
- **Parameters:** self
- **Returns:** inferred
- **Calls:** None
- **Variables:** None

#### title
- **Intent:** title extracts the title from the HTML content.
- **Parameters:** self
- **Returns:** inferred
- **Calls:** title
- **Variables:** m

#### preview
- **Intent:** preview generates a preview of the page based on its contents.
- **Parameters:** self
- **Returns:** str
- **Calls:** None
- **Variables:** m

#### blogtime
- **Intent:** blogtime parses a blog entry's timestamp.
- **Parameters:** self
- **Returns:** inferred
- **Calls:** None
- **Variables:** date, name, year, month, day

#### is_blogpost
- **Intent:** is_blogpost determines if the page is a blog post.
- **Parameters:** self
- **Returns:** bool
- **Calls:** None
- **Variables:** None


### Module-level Functions

#### iter_blogposts
- **Intent:** iter_blogposts retrieves all blog posts in a directory.
- **Parameters:** None
- **Returns:** void
- **Calls:** glob
- **Variables:** post, name

#### iter_docs
- **Intent:** iter_docs lists all files in a specified directory.
- **Parameters:** None
- **Returns:** void
- **Calls:** exists
- **Variables:** f, d, i

#### rdcb
- **Intent:** rdcb redirects to a target URL.
- **Parameters:** target, **vars
- **Returns:** void
- **Calls:** None
- **Variables:** None

#### static
- **Intent:** static serves a static file.
- **Parameters:** version, filename='index.html'
- **Returns:** inferred
- **Calls:** iter_docs
- **Variables:** None

#### commit
- **Intent:** commit performs a commit operation.
- **Parameters:** hash
- **Returns:** void
- **Calls:** None
- **Variables:** url

#### download
- **Intent:** download downloads a file.
- **Parameters:** None
- **Returns:** void
- **Calls:** None
- **Variables:** url

#### static
- **Intent:** static serves a static file.
- **Parameters:** filename
- **Returns:** inferred
- **Calls:** iter_docs
- **Variables:** None

#### blogrss
- **Intent:** blogrss generates a RSS feed for blog posts.
- **Parameters:** None
- **Returns:** inferred
- **Calls:** iter_blogposts
- **Variables:** response, content_type, posts

#### bloglist
- **Intent:** bloglist lists all blog posts in chronological order.
- **Parameters:** None
- **Returns:** inferred
- **Calls:** iter_blogposts
- **Variables:** posts

#### page
- **Intent:** page creates a new page instance with the specified name.
- **Parameters:** name='start'
- **Returns:** inferred
- **Calls:** None
- **Variables:** p

## Internal Call Relationships
- `exists -> exists`
- `cachefile -> exists`
- `cachefile -> markdown`
- `title -> title`
- `iter_blogposts -> glob`
- `iter_docs -> exists`
- `static -> iter_docs`
- `blogrss -> iter_blogposts`
- `bloglist -> iter_blogposts`
- `view`

## Entry Points
> These functions are never called from anywhere in the project.

- `cachefile`
- `static`
- `blogrss`
- `bloglist`

## Unused Functions
> Never called from anywhere in the project — potential dead code.

- `__init__` — never called
- `rawfile` — never called
- `raw` — never called
- `html` — never called
- `preview` — never called
- `blogtime` — never called
- `is_blogpost` — never called
- `rdcb` — never called
- `commit` — never called
- `download` — never called
- `page` — never called

## Most Critical Functions
> Ranked by how many other functions depend on them.

- `exists` — called by 3 function(s)
- `iter_blogposts` — called by 2 function(s)
- `markdown` — called by 1 function(s)
- `title` — called by 1 function(s)
- `glob` — called by 1 function(s)

## Recursive Functions
> These functions call themselves directly.

- `exists` — calls itself directly
- `title` — calls itself directly

## Longest Execution Path
- `static → iter_docs → exists`

