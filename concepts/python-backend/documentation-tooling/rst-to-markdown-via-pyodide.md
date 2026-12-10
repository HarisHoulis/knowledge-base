---
domain: python-backend
subdomain: documentation-tooling
concept: rst-to-markdown-via-pyodide
title: Datasette Release Notes to Markdown
sources:
  - title: "Datasette release notes to Markdown"
    url: "https://simonwillison.net/2026/Dec/7/datasette-release-notes/"
    author: "Simon Willison"
    date: "2026-12-07"
---

# Datasette Release Notes to Markdown

Simon Willison built a small tool that converts Datasette's changelog from reStructuredText to Markdown so the release notes can be published in parallel through GitHub's releases feature. Datasette maintains its changelog as a changelog.rst file, but Willison prefers to also publish those notes as Markdown via GitHub releases, which requires an rST-to-Markdown conversion step.

Previously he used his Rich text to Markdown tool, copying the rendered release notes in to get Markdown back out, but that still required manual cleanup every time. The new page instead uses Pyodide to run Sphinx against the latest copy of the rST release notes, fetched directly from GitHub, eliminating the manual cleanup.

- Datasette's changelog lives in changelog.rst but is also published as Markdown via GitHub releases
- The tool runs Sphinx in the browser via Pyodide against rST fetched directly from GitHub
- It replaces a prior copy-paste workflow that required manual cleanup each time