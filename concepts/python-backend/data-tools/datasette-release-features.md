---
domain: python-backend
subdomain: data-tools
concept: datasette-release-features
title: Datasette 1.0a48: Filter Autocomplete, API Tokens, Trusted Queries, Drag-and-Drop Import, CORS
sources:
  - title: "datasette 1.0a48"
    url: "https://simonwillison.net/2026/Dec/9/datasette/"
    author: "Simon Willison"
    date: "2026-12-09"
---

# Datasette 1.0a48: Filter Autocomplete, API Tokens, Trusted Queries, Drag-and-Drop Import, CORS

Datasette 1.0a48 is a substantial feature release in the alpha series. It adds a new table filter form with autocomplete search against foreign keys and common values, and a much improved UI for creating restricted API tokens (both demonstrated via linked videos).

Users with the trust-query permission can now create trusted stored queries through the web UI, whereas previously these could only be defined in a static configuration file; trusted queries are executable by anyone even without permission to interact with the underlying tables. Users can also drag and drop one or more CSV/TSV/JSON files onto the database page to start an import, or drop a single file onto a table to insert more data.

Finally, Datasette can now be configured to allow CORS requests from a specific list of domains.

- New table filter form with autocomplete against foreign keys and common values
- Improved UI for creating restricted API tokens
- Trusted stored queries can now be created via the web UI by users with trust-query permission
- Drag-and-drop CSV/TSV/JSON files onto database or table pages to import data
- Configurable CORS allowlist of specific domains