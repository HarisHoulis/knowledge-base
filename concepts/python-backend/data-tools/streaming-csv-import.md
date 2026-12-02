---
domain: python-backend
subdomain: data-tools
concept: streaming-csv-import
title: Large CSV Imports in Datasette
sources:
  - title: "Large CSV imports in Datasette (Datasette Advent Day 1)"
    url: "https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/"
    author: "Simon Willison"
    date: "2026-12-01"
---

# Large CSV Imports in Datasette

Datasette 1.0a46 introduced large CSV imports, allowing CSV or TSV files of any size to be loaded into a Datasette table via the browser upload tool. Rather than uploading the whole file at once, the files are streamed and parsed in the browser and then sent to the Datasette insert API in batches, which keeps memory usage manageable for very large files.

In the accompanying video, 26,000 rows of iNaturalist observation data are imported in just a few seconds. The demo then shows faceting for analyzing the imported data, along with a new UI for selecting and reordering table columns.

- Datasette 1.0a46 added large CSV imports for files of any size
- Files are streamed and parsed in the browser, then sent to the insert API in batches
- A 26,000-row iNaturalist dataset imported in a few seconds
- The demo also covers faceting and a new column selection/reordering UI