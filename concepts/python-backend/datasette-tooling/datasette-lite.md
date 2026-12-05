---
domain: python-backend
subdomain: datasette-tooling
concept: datasette-lite
title: Datasette in WebAssembly using Datasette Lite
sources:
  - title: "Datasette in WebAssembly using Datasette Lite (Datasette Advent Day 4)"
    url: "https://simonwillison.net/2026/Dec/4/datasette-lite/"
    author: "Simon Willison"
    date: "2026-12-04"
---

# Datasette in WebAssembly using Datasette Lite

This post is a short video announcement for Datasette Lite, a build of Datasette that runs in the browser via WebAssembly (Pyodide). The author demonstrates it using data from the 2019 Squirrel Census, linking to a live Datasette Lite instance that loads a CSV directly from a GitHub URL and installs the datasette-maplibre plugin to render the squirrels on a map. The example URL shows Datasette Lite's query-string options in action: a csv= parameter for the data source, an install= parameter for plugins, and facet parameters for exploring columns like fur color and eating behavior. For full coverage of supported options, the post points readers to the Datasette Lite documentation on GitHub.

- Datasette Lite runs Datasette in the browser using WebAssembly/Pyodide
- It can load CSV data directly from a URL via a csv= query parameter
- Plugins such as datasette-maplibre can be installed via an install= parameter
- The documentation covers the full set of supported options