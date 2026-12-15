---
domain: python-backend
subdomain: sqlite-data-tooling
concept: extract-columns-refactoring
title: Refactoring tables in Datasette with "extract columns" (Datasette Advent Day 14)
sources:
  - title: "Refactoring tables in Datasette with "extract columns" (Datasette Advent Day 14)"
    url: "https://simonwillison.net/2026/Dec/14/refactoring-tables/"
    author: "Simon Willison"
    date: "2026-12-14"
---

# Refactoring tables in Datasette with "extract columns" (Datasette Advent Day 14)

Simon Willison's Datasette Advent Day 14 post introduces an "extract columns" feature that adds a user interface on top of the sqlite-utils extract mechanism. The feature lets users refactor a table by pulling repeated column values out into a separate lookup table, a common data-cleaning step.

The post frames this as part of an ongoing effort to evolve Datasette with more data-cleaning features, noting that building Datasette UI over existing sqlite-utils functionality is "becoming a bit of a trend" for the project. The announcement is accompanied by a video walkthrough hosted on datasette.io.

- Datasette gains an "extract columns" UI for refactoring tables by moving repeated values into a separate table.
- The feature wraps the existing sqlite-utils extract mechanism rather than introducing new core logic.
- Wrapping sqlite-utils capabilities in Datasette UI is described as an emerging pattern for the project.
- The feature is positioned as part of a broader push to add data-cleaning tools to Datasette.