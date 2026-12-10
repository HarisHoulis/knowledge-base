---
domain: ai-workflows
subdomain: coding-agents
concept: model-routing-token-reduction
title: How Spotify Used Portal to Reduce Claude Code Tokens by 90%
sources:
  - title: "How Spotify Used Portal to Reduce Claude Code Tokens by 90%"
    url: "https://blog.bytebytego.com/p/how-spotify-used-portal-to-reduce"
    author: "ByteByteGo"
    date: "2026-12-09"
---

# How Spotify Used Portal to Reduce Claude Code Tokens by 90%

Coding agents burn thousands of tokens reading files and generating boilerplate before making even small changes, because token usage reflects text volume rather than task difficulty. Spotify addressed this by keeping Claude as the main agent while routing bounded reading and writing work to a cheaper worker model (Gemini 2.5 Flash in their examples), achieving roughly 90% fewer Claude tokens in bulk-reading scenarios.

The mechanism is built on Portal, Spotify's Backstage-based developer portal, using its AiKA modes—named agent configurations specifying instructions, model, and behavior (temperature 0.2) without training a separate model. A bulk-reader mode receives file contents packaged by a local script (wrapped in XML tags) and returns concise, structured findings answering only the asked question, so large source text never enters Claude's context. A code-writer mode takes a specification plus a reference file and returns code without prose, optionally writing directly to disk so Claude never receives the generated lines.

Delegation is made practical through a plugin called Shunt: hooks block full reads of files over a configurable threshold (default 350 lines) and redirect Claude to the bulk-reader workflow, while targeted reads with offset/limit still pass through; scripts handle request construction and Portal invocation; skills explain usage. Reported results on a ~162K-line Java monorepo show one large file dropping from 33,684 to 5,737 Claude tokens, and a source-plus-test pair from 75,990 to 4,148.

The approach has clear limits: summaries are lossy and cannot replace exact source for editing (worker-generated line numbers were unreliable), shallow analysis missed a subtle thread-safety bug Claude caught, and each delegation adds latency. Debugging, architectural decisions, and safety-critical code are excluded from its intended scope, and real savings depend on worker pricing, caching, and call patterns.

- Token usage tracks text volume, not task difficulty—so bounded reading/writing work can be delegated to a cheaper model while Claude handles judgment-heavy work.
- Portal's AiKA modes are named agent configurations (instructions, model, settings) that decouple worker behavior from callers, allowing updates without changing integrations.
- Hooks enforce delegation by blocking full reads of large files (default threshold 350 lines) while permitting targeted offset/limit reads.
- Reported ~90% mean reduction in Claude tokens for bulk reads on a 162K-line Java monorepo, but total model tokens and cost differ from Claude token savings.
- Summaries are lossy: they aid navigation but not precise edits, and delegation is unsuitable for debugging, architecture, or safety-critical code.