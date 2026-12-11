---
domain: python-backend
subdomain: sqlite-tooling
concept: cli-schema-migrations
title: sqlite-utils 4.3: Creating Migrations from the CLI
sources:
  - title: "sqlite-utils 4.3"
    url: "https://simonwillison.net/2026/Dec/10/sqlite-utils/"
    author: "Simon Willison"
    date: "2026-12-10"
---

# sqlite-utils 4.3: Creating Migrations from the CLI

sqlite-utils 4.3 adds the ability to create and update migration files directly from the command line. The feature was inspired by recording an advent calendar video about migrations in sqlite-utils. Using the `-R` (short for `--record`) flag on commands like `create-table` and `add-column`, the specified change is written to a `migrations.py` file instead of being applied to the database. The recorded migrations can then be applied to a database with `sqlite-utils migrate creatures.db`.

- The `-R`/`--record` flag writes schema changes to a `migrations.py` file rather than applying them directly.
- Works with commands such as `create-table` and `add-column`.
- Recorded migrations are applied via `sqlite-utils migrate <database>`.