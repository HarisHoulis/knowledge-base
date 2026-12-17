---
domain: python-backend
subdomain: datasette-plugins
concept: datasette-enrichments-re2
title: datasette-enrichments-re2 0.2a0
sources:
  - title: "datasette-enrichments-re2 0.2a0"
    url: "https://simonwillison.net/2026/Dec/17/datasette-enrichments-re2/"
    author: "Simon Willison"
    date: "2026-12-17"
---

# datasette-enrichments-re2 0.2a0

Release 0.2a0 of datasette-enrichments-re2, an enrichment plugin that runs regular expression transformations against data stored in SQLite using Google's re2 library. The new version adds hints for Datasette Agent, a preview of the expected edits before applying them, and switches to the author's new re2-pyodide library when running under Pyodide/WebAssembly. That WebAssembly support enables the plugin to run in Datasette Lite, with a linked demo showing a regex enrichment applied to a column.

- Adds hints for Datasette Agent and a preview of expected edits
- Uses the new re2-pyodide library under Pyodide/WebAssembly
- Now runnable in Datasette Lite via a linked demo