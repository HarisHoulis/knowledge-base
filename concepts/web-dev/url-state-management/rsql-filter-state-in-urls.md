---
domain: web-dev
subdomain: url-state-management
concept: rsql-filter-state-in-urls
title: Agoda Simplifies Complex Filter State Management with RSQL in URLs
sources:
  - title: "Agoda Simplifies Complex Filter State Management with RSQL in URLs"
    url: "https://www.infoq.com/news/2026/12/agoda-rsql-filter-state/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Leela Kumili"
    date: "2026-12-30"
---

# Agoda Simplifies Complex Filter State Management with RSQL in URLs

Agoda adopted RSQL-based URL state management in its internal Supply CRM so that complex filtered views can be shared and bookmarked. Rather than serializing an arbitrary filter object, the approach encodes a common filter expression in the URL that both the frontend and backend parse independently.

Because the same expression drives both sides, the frontend can reconstruct the UI state from the URL while the backend translates it into a query. Dynamic query execution is kept safe through application-controlled mappings and SQL parameter binding, which prevent user-supplied filter content from being injected directly into SQL.

The result is a single, human-readable representation of filter state that survives page reloads, links, and bookmarks, without requiring a separate state-transfer mechanism between client and server.

- A common RSQL filter expression is stored in the URL and parsed independently by frontend and backend.
- Complex filtered views become shareable and bookmarkable through URL state.
- Application-controlled mappings plus SQL parameter binding protect dynamic query execution.