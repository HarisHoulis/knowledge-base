---
domain: python-backend
subdomain: datasette-plugins
concept: open-data-portal-import
title: Search open data portals and import data into Datasette (Datasette Advent Day 18)
sources:
  - title: "Search open data portals and import data into Datasette (Datasette Advent Day 18)"
    url: "https://simonwillison.net/2026/Dec/18/search-open-data-portals/"
    date: "2026-12-18"
---

# Search open data portals and import data into Datasette (Datasette Advent Day 18)

This Datasette Advent Day 18 post describes two plugins that work together to bring open data into Datasette. The first, datasette-import-from-url, provides a UI for pasting in a URL to CSV, TSV, or JSON data and importing it into a table.

The second, datasette-open-data-search, searches Socrata government open data portals for URLs to data, then pre-populates the import-from-url form to kick off those imports. Together they let a user discover datasets on open data portals and import them without manually copying URLs between tools.

- datasette-import-from-url offers a UI for importing CSV, TSV, and JSON data from a pasted URL into a table.
- datasette-open-data-search searches Socrata government open data portals for data URLs.
- Search results pre-populate the import-from-url form to start imports directly.