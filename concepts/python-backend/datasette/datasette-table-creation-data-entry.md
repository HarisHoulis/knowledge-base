---
domain: python-backend
subdomain: datasette
concept: datasette-table-creation-data-entry
title: Creating Tables and Data Entry in Datasette
sources:
  - title: "Creating tables and data entry in Datasette (Datasette Advent Day 3)"
    url: "https://simonwillison.net/2026/Dec/3/creating-tables-and-data-entry/"
    author: "Simon Willison"
    date: "2026-12-03"
---

# Creating Tables and Data Entry in Datasette

This post accompanies a video (Datasette Advent Day 3) demonstrating how to create tables and enter data in Datasette. The author launches Datasette without a prior install using a single `uvx` command: `uvx --pre datasette sightings.db --create --root`.

Each flag serves a purpose: `--pre` pulls the latest Datasette alpha, `--create` creates the `sightings.db` database if it does not already exist, and `--root` prints a URL in the terminal that can be used to sign in as root. Root access is what grants the permissions required to create and alter tables and insert data.

The post is a short pointer to the video rather than a written walkthrough, so the detailed steps live in the linked YouTube recording.

- Datasette can be run without installation via `uvx --pre datasette ...`
- `--create` initializes the target database file if missing
- `--root` provides a terminal URL for root sign-in, needed to create/alter tables and insert data
- `--pre` selects the latest Datasette alpha release