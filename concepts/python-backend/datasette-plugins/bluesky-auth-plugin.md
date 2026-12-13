---
domain: python-backend
subdomain: datasette-plugins
concept: bluesky-auth-plugin
title: Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions
sources:
  - title: "Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions (Advent Day 12)"
    url: "https://simonwillison.net/2026/Dec/12/sign-in-with-bluesky/"
    author: "Simon Willison"
    date: "2026-12-12"
---

# Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions

This post introduces a new Datasette authentication plugin that lets users sign in with Bluesky. Unlike datasette-auth-github, the plugin does not require configuring an OAuth provider with a third-party service—installing it makes it work straight away. The post also serves as an introduction to Datasette's broader approach to authentication and permissions, linking to the full documentation on that topic.

- A new Datasette plugin enables sign-in with Bluesky.
- Unlike datasette-auth-github, it needs no third-party OAuth provider configuration and works immediately after installation.
- The post doubles as an introduction to Datasette's authentication and permissions model, with links to full documentation.