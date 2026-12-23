---
domain: python-backend
subdomain: datasette-plugins
concept: malicious-filename-code-execution-fix
title: datasette-export-database 0.3a3
sources:
  - title: "datasette-export-database 0.3a3"
    url: "https://simonwillison.net/2026/Dec/22/datasette-export-database/"
    date: "2026-12-22"
---

# datasette-export-database 0.3a3

A short release note for datasette-export-database 0.3a3, which fixes a bug where exporting a database with a malicious filename could trigger code execution (issue #8). The problem was spotted by Claude Opus 5.6 while the author was integrating the plugin into another project.

- Version 0.3a3 fixes a code-execution bug triggered by exporting a database with a malicious filename.
- The issue was found by Claude Opus 5.6 during integration of the plugin into another project.