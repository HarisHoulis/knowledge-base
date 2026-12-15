---
domain: python-backend
subdomain: sqlite-tooling
concept: table-transform-before-swap-callback
title: sqlite-utils 4.4: before_swap callback for table.transform() and table.extract()
sources:
  - title: "sqlite-utils 4.4"
    url: "https://simonwillison.net/2026/Dec/14/sqlite-utils/"
    author: "Simon Willison"
    date: "2026-12-14"
---

# sqlite-utils 4.4: before_swap callback for table.transform() and table.extract()

sqlite-utils 4.4 adds a `before_swap=` callback parameter to `table.transform()` and `table.extract()`. The callback fires after rows have been copied into the replacement table but before that table takes the place of the original, allowing callers to inspect or modify the replacement table in that window (PR #1064).

The feature was suggested by GPT-6.3 Astra to resolve an edge case in the implementation of column extraction for Datasette, and is documented in the Python API reference under "before-swap".

- `table.transform()` and `table.extract()` accept a new `before_swap=` callback
- The callback runs after row copying but before the replacement table replaces the original
- Enables inspection or modification of the replacement table mid-operation
- Suggested by GPT-6.3 Astra to fix an edge case in Datasette's column extraction