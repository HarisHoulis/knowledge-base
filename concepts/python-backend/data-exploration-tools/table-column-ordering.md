---
domain: python-backend
subdomain: data-exploration-tools
concept: table-column-ordering
title: Datasette 1.0a47: Relationship Columns, Drag-to-Reorder, and Label Templates
sources:
  - title: "datasette 1.0a47"
    url: "https://simonwillison.net/2026/Dec/2/datasette/"
    author: "Simon Willison"
    date: "2026-12-02"
---

# Datasette 1.0a47: Relationship Columns, Drag-to-Reorder, and Label Templates

Datasette 1.0a47 adds several UI improvements to how tables and their relationships are presented. Incoming many-to-one rows are now represented on the table page the same way many-to-many rows were in Datasette 1.046, and relationship columns can now be interleaved with regular table content in the column order rather than always appearing at the end.

Column ordering is now more interactive: on desktop, columns can be dragged relative to each other instead of using a separate ordering modal. The chosen order is reflected in the URL and also saved to localStorage, so returning to a table remembers the user's preferences.

Related rows are displayed using a label, with Datasette defaulting to a `name` or `column` table. This release introduces configurable label templates like `{first_name} {last_name}`, which pull label data from more than one column, and the template can now be set through the UI so users can customize how tables appear as related rows.

- Incoming many-to-one rows are now shown on the table page like many-to-many rows from 1.046
- Relationship columns can be mixed into the regular column order instead of always trailing
- Desktop users can drag columns to reorder them, with order persisted in the URL and localStorage
- Label templates such as `{first_name} {last_name}` combine multiple columns for related-row labels
- Label templates can be configured through the UI