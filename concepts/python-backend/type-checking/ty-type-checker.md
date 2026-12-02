---
domain: python-backend
subdomain: type-checking
concept: ty-type-checker
title: ty 1.0: Astral's Python Type Checker Reaches 1.0
sources:
  - title: "ty 1.0"
    url: "https://simonwillison.net/2026/Dec/1/ty/"
    author: "Simon Willison"
    date: "2026-12-01"
---

# ty 1.0: Astral's Python Type Checker Reaches 1.0

Astral's ty, a Python type checker, has reached version 1.0. According to the announcement quoted by Simon Willison, ty is now the default and most widely-deployed type checker at OpenAI, covering many millions of lines of critical Python code. Internally, migrating to ty produced a median 24x speedup and a 73% reduction in peak memory usage.

ty also ships with built-in support for Django, provided the django-types package is installed alongside it. The news was surfaced via Hacker News.

- ty 1.0 is now OpenAI's default type checker, covering millions of lines of critical Python
- Migration to ty yielded a median 24x speedup and 73% lower peak memory usage at OpenAI
- Built-in Django support requires the django-types package