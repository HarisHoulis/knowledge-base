---
domain: web-dev
subdomain: static-site-hosting
concept: git-dumb-protocol-static-hosting
title: Publishing Git repos with a static site generator
sources:
  - title: "Publishing Git repos with a static site generator"
    url: "https://simonwillison.net/2026/Dec/27/git-repos-static/"
    date: "2026-12-27"
---

# Publishing Git repos with a static site generator

Simon Willison highlights a piece of work by Alex Chan, who migrated their public projects from GitHub to their own static hosting. The approach relies on Git's "dumb protocol", which supports serving a read-only copy of a repository using static files served over HTTP.

This means a repository can be published without any dynamic server-side Git infrastructure, making it a natural fit for static site generators and plain HTTP file hosting.

- Git's "dumb protocol" allows a read-only repository to be served as static files over HTTP.
- Alex Chan used this to move public projects off GitHub onto their own static hosting.
- Static hosting can serve Git repositories without dynamic server-side Git tooling.