# Architecture Overview

## Summary
The app.py file is the main entry point of a Python web application that serves as a blog.

## Component Responsibilities

### app.py
- **Classes:** Page
- **Functions (20):** __init__, exists, rawfile, raw, cachefile, html, title, preview, blogtime, is_blogpost, iter_blogposts, iter_docs, rdcb, static, commit, download, static, blogrss, bloglist, page
- **Fields:** pagedir, cachedir, options
- **Imports:** `from bottle import route, view, response`, `import bottle`, `import markdown`, `import os, sys`, `import re`

## Data Flow (Cross-File Calls)
No cross-file call relationships detected.

## Module Dependencies
No internal module dependencies detected.

