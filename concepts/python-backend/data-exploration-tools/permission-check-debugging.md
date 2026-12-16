---
domain: python-backend
subdomain: data-exploration-tools
concept: permission-check-debugging
title: datasette 1.0a49
sources:
  - title: "datasette 1.0a49"
    url: "https://simonwillison.net/2026/Dec/16/datasette/"
    author: "Simon Willison"
    date: "2026-12-16"
---

# datasette 1.0a49

Datasette 1.0a49 introduces column extraction, which lets users select one or more columns in a table and extract them into another table referenced by a foreign key (covered in a linked advent video). The release also adds a new API explorer, available at latest.datasette.io/-/api.

The release improves tracking and debugging of permission checks. Datasette records the 200 most recent permission checks so users with the `permissions-debug` permission can debug permission policies. Because a page may run dozens of checks just to decide whether to show an "edit" button, the interface was noisy.

To address this, Datasette core now marks permission checks as "used" when they gate a real action the user has performed, such as updating or deleting a row. Plugins can use the new `request_permission_checks()` hook to take custom actions against the list of checks used during a request.

- Column extraction moves selected columns into a new table linked by a foreign key.
- A new API explorer is available at latest.datasette.io/-/api.
- Datasette tracks the 200 most recent permission checks for users with `permissions-debug`.
- Checks are marked "used" when they gate real actions, and the `request_permission_checks()` hook lets plugins act on them.