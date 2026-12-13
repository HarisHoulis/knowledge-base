---
domain: web-dev
subdomain: authentication
concept: atproto-oauth-login
title: datasette-auth-atproto 0.1
sources:
  - title: "datasette-auth-atproto 0.1"
    url: "https://simonwillison.net/2026/Dec/12/datasette-auth-atproto/"
    author: "Simon Willison"
    date: "2026-12-12"
---

# datasette-auth-atproto 0.1

Simon Willison released datasette-auth-atproto 0.1, a Datasette authentication plugin that lets users sign in to any Datasette instance with a Bluesky account or other compatible AT Protocol identifier. The sign-in flow resembles OpenAI's, using a URL-like handle (e.g. simonwillison.net) as the identity that initiates authentication. The author's favorite aspect is that AT Protocol sign-in requires no setup: unlike OAuth with GitHub or Google, which demands configuring an integration in provider dashboards, installing the plugin is sufficient.

- datasette-auth-atproto 0.1 enables Bluesky/AT Protocol sign-in for any Datasette instance
- Identity is a URL-like handle such as simonwillison.net
- No OAuth app configuration or provider dashboard setup is needed, unlike GitHub or Google OAuth