---
domain: python-backend
subdomain: sqlite-tooling
concept: sqlite-migrations
title: sqlite-utils migrations for repeatable SQLite schema changes
sources:
  - title: "sqlite-utils migrations, for repeatably applying schema changes to a SQLite database (Advent Day 10)"
    url: "https://simonwillison.net/2026/Dec/10/sqlite-utils-migrations/"
    author: "Simon Willison"
    date: "2026-12-10"
---

# sqlite-utils migrations for repeatable SQLite schema changes

Simon Willison describes database migrations added to sqlite-utils in version 4 (July) and extended in version 4.3 with CLI commands for creating new migrations. The feature lets users create and modify tables via the CLI while recording those changes in a `migrations.py` file, which can then be applied to other copies of the same database.

The workflow is aimed at repeatably applying schema changes across multiple copies of a SQLite database, with the recorded migration file serving as the reproducible artifact. Willison points to the official migrations documentation for details on the record mechanism.

- sqlite-utils v4 introduced database migrations; v4.3 added CLI commands for creating new migrations
- CLI table changes are recorded into a `migrations.py` file
- Recorded migrations can be applied to other copies of the same database for repeatable schema changes