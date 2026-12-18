---
domain: python-backend
subdomain: datasette-plugins
concept: datasette-actor-from-request-hook
title: datasette-unsafe-root-for-all 0.1a0
sources:
  - title: "datasette-unsafe-root-for-all 0.1a0"
    url: "https://simonwillison.net/2026/Dec/18/datasette-unsafe-root-for-all/"
    date: "2026-12-18"
---

# datasette-unsafe-root-for-all 0.1a0

This release announces datasette-unsafe-root-for-all 0.1a0, a minimal Datasette plugin whose entire implementation is a single hookimpl function, actor_from_request, that returns {"id": "root"} for every request. The author describes it as a tool for local development servers, where granting a root session to all requests is useful for testing new plugins.

The plugin is intended to be run alongside Datasette via uvx, as shown in the example command `uvx --with datasette-unsafe-root-for-all datasette`. The name signals its deliberately unsafe nature: it should be used for local testing rather than as a general-purpose authentication mechanism.

- The plugin is a single actor_from_request hook that always returns a root actor.
- It is meant for local development and testing new plugins.
- It can be loaded with uvx via --with datasette-unsafe-root-for-all.