---
domain: ai-workflows
subdomain: personal-agents
concept: personal-agent-architecture
title: Build a Personal Agent with Exa Search
sources:
  - title: "Build a Personal Agent with Exa Search — Jakub Hojsan, Exa"
    url: "https://www.youtube.com/watch?v=ENfIOhcxbWg"
    author: "AI Engineer"
    date: "2026-12-17"
---

# Build a Personal Agent with Exa Search

Jakub Hojsan, one of Exa's first four engineers, walks through how personal agents like Grokbot, Instinct, Muse, and Poke are assembled, and how attendees can build their own locally. Exa is a web search API with an independent index of over 100 billion pages, tracking two trillion URLs and crawling tens of billions of pages per day, and it also acts as a network of external data providers through its Exa Agent product. Its search business grew out of coding agents, with Cursor, Cognition, and OpenCode among its clients.

Hojsan argues that roughly 80% of the personal agent market reduces to a small set of components: memory, model, search, and browser usage — all of which are straightforward to wire together. The workshop's stack combines OpenRouter for model output, Exa for web search, Kernel for browser infrastructure, and Link for messaging, plus a few other hosting services.

The goal is a locally installed agent reachable over iMessage, RCS, or WhatsApp, complete with OG link cards for Exa and regular web links, emoji reactions, and text bubbles. Attendees clone an open source repository (slides included as PDF) and use Node/NVM, Git, and a coding agent such as Codex or Claude Code to follow the instructions.

- Personal agents are largely a composition of memory, model, search, and browser usage — about 80% of the market per Hojsan.
- Exa provides an independent web index (100B+ pages, 2T URLs tracked) plus a network of external data providers via Exa Agent.
- The workshop stack: OpenRouter (models), Exa (search), Kernel (browser), Link (messaging), with iMessage/RCS/WhatsApp as the interface.
- The agent runs locally on your laptop and is built from an open source repo with slides and setup instructions.