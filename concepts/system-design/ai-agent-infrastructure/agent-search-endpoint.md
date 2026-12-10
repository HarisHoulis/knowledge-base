---
domain: system-design
subdomain: ai-agent-infrastructure
concept: agent-search-endpoint
title: Cloudflare Lets Websites Expose a Search Endpoint for AI Agents
sources:
  - title: "Cloudflare Lets Websites Expose a Search Endpoint for AI Agents"
    url: "https://www.infoq.com/news/2026/12/cloudflare-search-for-agents/"
    author: "Steef-Jan Wiggers"
    date: "2026-12-10"
---

# Cloudflare Lets Websites Expose a Search Endpoint for AI Agents

Cloudflare introduced Search for Agents, a toggle that indexes a website with AI Search and serves a /.well-known/search endpoint on the site's own domain, allowing AI agents to query content directly instead of crawling page by page (InfoQ, Steef-Jan Wiggers). The endpoint returns Markdown passages and supports the new HTTP QUERY method.

The approach shifts agent content access from page-by-page crawling toward a structured, domain-hosted query interface, keeping the search surface under the site owner's control.

- Search for Agents is a toggle that indexes a site with Cloudflare AI Search
- Serves a /.well-known/search endpoint on the site's own domain
- Agents query content directly rather than crawling page by page
- Endpoint returns Markdown passages and supports the HTTP QUERY method