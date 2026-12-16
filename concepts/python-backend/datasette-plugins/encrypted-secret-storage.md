---
domain: python-backend
subdomain: datasette-plugins
concept: encrypted-secret-storage
title: datasette-secrets 0.3a1
sources:
  - title: "datasette-secrets 0.3a1"
    url: "https://simonwillison.net/2026/Dec/15/datasette-secrets/"
    author: "Simon Willison"
    date: "2026-12-15"
---

# datasette-secrets 0.3a1

Simon Willison announces the release of datasette-secrets 0.3a1, a Datasette plugin for managing secrets such as API keys directly within a Datasette instance. Secrets are stored as encrypted values in the instance's internal.db database. This release fixes one minor bug and upgrades the plugin's UI.

- datasette-secrets lets you manage API keys and similar secrets inside a Datasette instance
- Secrets are stored as encrypted values in internal.db
- Version 0.3a1 fixes a minor bug and upgrades the UI