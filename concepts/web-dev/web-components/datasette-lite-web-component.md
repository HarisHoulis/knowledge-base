---
domain: web-dev
subdomain: web-components
concept: datasette-lite-web-component
title: The <datasette-lite> Web Component (Datasette Advent Day 20)
sources:
  - title: "The <datasette-lite> Web Component (Datasette Advent Day 20)"
    url: "https://simonwillison.net/2026/Dec/20/datasette-lite-web-component/"
    author: "Simon Willison"
    date: "2026-12-20"
---

# The <datasette-lite> Web Component (Datasette Advent Day 20)

Simon Willison announces a new datasette-lite npm package that packages Datasette Lite as a reusable Web Component, installable via npm or loadable directly from a CDN. Previously, self-hosting Datasette Lite on your own site was an undocumented and convoluted process; the component is presented as the fix for that.

A Datasette Lite Web Component configuration tool provides a UI for configuring Datasette Lite and generates copy-paste HTML that can be dropped into any application to load it from UNPKG and display your own data.

- Datasette Lite is now available as a reusable Web Component via the datasette-lite npm package
- The component can be installed with npm or loaded directly from a CDN
- A configuration tool generates copy-paste HTML for embedding Datasette Lite with your own data via UNPKG
- This replaces a previously undocumented and convoluted self-hosting process