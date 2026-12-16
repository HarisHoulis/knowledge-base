---
domain: ai-workflows
subdomain: agent-portability
concept: ai-assistant-lock-in
title: AI Assistant Lock-In
sources:
  - title: "AI Assistant Lock-In"
    url: "https://www.youtube.com/watch?v=8Hwe0s1oPxo"
    author: "Kent C. Dodds"
    date: "2026-12-15"
---

# AI Assistant Lock-In

Kent C. Dodds argues that AI agent platforms (Claude artifacts, Grok pages, OpenAI sites, and similar) are building "walled gardens": the deeper you go into an ecosystem, the more useful it becomes and the harder it is to leave. He cites a real complaint from a company where someone couldn't share a Claude artifact with a colleague who didn't use Claude, and notes that no vendor makes transitioning between ecosystems convenient.

His proposed remedy is to keep context and artifacts in a common, ecosystem-free place rather than inside any single agent. He describes sharing a package he built with Grokbot with a collaborator (Tanner), who then used OpenAI to produce his own version of the video — a workflow that only works because the underlying material lives outside either vendor's garden. Similarly, keeping context separate means he can "fire" one bot and hire another without losing the conversation history, and can combine any bots he wants.

He frames each bot as an employee and critiques the popular "manager machine" / Jarvis model of a single coordinating agent. That model only works if the manager has full context of everything, which today's agents don't have — so the practical alternative is externalized, portable context that any agent can be brought up to speed on. (The video also includes a sponsor segment for Sentry's agent tracking feature.)

- AI agent ecosystems act as walled gardens: value increases with depth, but exit and cross-tool sharing are deliberately inconvenient.
- Sharing artifacts across vendors (e.g., a Claude artifact to a non-Claude user) breaks down without a neutral storage layer.
- Store context and artifacts outside any single agent so you can switch, combine, or replace bots without losing history.
- The single "Jarvis" manager-agent pattern fails today because agents lack full context; externalized context is the workaround.