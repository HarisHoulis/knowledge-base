---
domain: ai-workflows
subdomain: agent-browsers
concept: kitesurf-browser-engine
title: Cloudflare Open-Sources Kitesurf Browser Engine for AI Agents
sources:
  - title: "Cloudflare Open-Sources Its Kitesurf Browser Engine for AI Agents"
    url: "https://www.infoq.com/news/2026/12/cloudflare-kitesurf-open-source/"
    author: "Steef-Jan Wiggers"
    date: "2026-12-02"
---

# Cloudflare Open-Sources Kitesurf Browser Engine for AI Agents

Cloudflare has released Kitesurf, its browser engine built for AI agents, on GitHub under the Apache 2.0 license, three months after first promising to do so. The engine is written in Rust and WebAssembly and speaks the Chrome DevTools Protocol, positioning it as an agent-oriented alternative to conventional browser automation stacks.

Kitesurf runs locally via Wrangler and can be deployed to a Workers Paid plan. Notably, it ships with no authentication of its own, which shapes how it is expected to be operated and secured.

Community reaction on Reddit raised a pointed question: whether a browser from a company known for bot-blocking will be able to get past bot detection. The source does not report an answer to that concern.

- Kitesurf is open-sourced under Apache 2.0, delivered three months after Cloudflare's original promise.
- It is a Rust-and-WebAssembly engine that implements the Chrome DevTools Protocol.
- It runs locally with Wrangler and deploys to a Workers Paid plan with no built-in authentication.
- Agent builders question whether a bot-blocking company's browser can evade bot detection.