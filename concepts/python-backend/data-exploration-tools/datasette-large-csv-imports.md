---
domain: python-backend
subdomain: data-exploration-tools
concept: datasette-large-csv-imports
title: Datasette 1.0a46: Large CSV Imports and Incoming Foreign Key Rows
sources:
  - title: "datasette 1.0a46"
    url: "https://simonwillison.net/2026/Dec/1/datasette-2/"
    date: "2026-12-01"
---

# Datasette 1.0a46: Large CSV Imports and Incoming Foreign Key Rows

Datasette 1.0a46 introduces large CSV imports as its headline feature, demonstrated in the first video of a new advent calendar series running up to Christmas. This makes it easier to load sizable CSV datasets directly into Datasette.

The release also enhances row pages so they list incoming many-to-one foreign key rows, following a format similar to the existing many-to-many related-rows feature. The post illustrates this with the legislators database page for Alexandria Ocasio-Cortez, where related rows appear at the bottom of the page.

- Large CSV imports are the major new feature in 1.0a46, shown in the first advent calendar video.
- Row pages now display incoming many-to-one foreign key rows.
- The related-rows format mirrors the existing many-to-many feature.