---
domain: python-backend
subdomain: datasette-plugins
concept: datasette-files
title: Datasette Files (Datasette Advent Day 21)
sources:
  - title: "Datasette Files (Datasette Advent Day 21)"
    url: "https://simonwillison.net/2026/Dec/21/datasette-files/"
    date: "2026-12-21"
---

# Datasette Files (Datasette Advent Day 21)

This post introduces Datasette Files, the day 21 entry in the Datasette Advent series, linking to a video walkthrough. The plugin adds file storage to Datasette, with file content kept in a BLOB table, on the filesystem, or in object storage via plugins such as datasette-files-s3.

Files can be attached to existing rows, or a table can be populated automatically with a row for every file in an uploaded batch. The post notes that the feature can be previewed in the browser using Datasette Lite, with a link that installs datasette-files and opens the files view.

- Datasette Files stores file content in a BLOB table, on the filesystem, or in object storage through plugins like datasette-files-s3
- Files can be attached to existing rows or used to auto-populate a table with one row per uploaded file
- The feature can be previewed in the browser via Datasette Lite