---
domain: python-backend
subdomain: asgi-middleware
concept: gzip-compression-middleware
title: asgi-gzip 0.4
sources:
  - title: "asgi-gzip 0.4"
    url: "https://simonwillison.net/2026/Dec/22/asgi-gzip/"
    date: "2026-12-22"
---

# asgi-gzip 0.4

asgi-gzip 0.4 is a release of Simon Willison's asgi-gzip library, which imitates gzip compression support from Starlette. The author notes that the library uses a scraping technique to alert him to changes in Starlette, so the project tracks upstream behavior rather than defining its own.

This release catches up to Starlette's most recent implementation, including running compression tasks for large responses in a thread. The one exception is Pyodide, since that platform doesn't support additional threads.

- asgi-gzip imitates Starlette's gzip compression support and uses a scraping technique to detect changes in Starlette.
- Version 0.4 catches up to Starlette's most recent implementation.
- Large-response compression tasks now run in a thread, except on Pyodide, which does not support additional threads.