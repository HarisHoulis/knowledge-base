---
domain: ai-workflows
subdomain: ai-native-engineering-orgs
concept: ai-native-engineering-operations
title: How Ramp Builds with AI: Coding Agents, Model Routing, and AI-Native Engineering
sources:
  - title: "How Ramp builds with AI"
    url: "https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai"
    author: "Gergely Orosz"
    date: "2026-12-02"
---

# How Ramp Builds with AI: Coding Agents, Model Routing, and AI-Native Engineering

This Pragmatic Engineer podcast episode with Ramp CTO Rahul Sengottuvelu and Head of Applied AI Veeral Patel details how a finance company rebuilt its engineering around AI. Ramp's CTO merges 100-300 PRs per month, many from Inspect automations, and new engineers no longer set up local dev environments—they work in Inspect's cloud-based environment via web, CLI, or Slack (Orosz, 2026).

On infrastructure, Ramp mixes buying tokens from major labs with running its own inference for smaller models (embeddings, re-rankers, small LLMs on SGLang or vLLM) using managed GPU providers and spare cloud GPU capacity. It exploits OpenAI and Anthropic flex tiers, which are roughly half price at night and weekends, switching automatically. Cost control focuses on the long tail: a small share of users/features/models drives most spend, so a few targeted interventions beat many small tweaks—OpenAI's Luna is about 50x cheaper per task than Astra.

Code review is agent-driven: Review Buddy does AI review and Stamp Buddy decides if a human is needed, both being Inspect sessions with different setups. Thoroughness trades off against token cost—agent debates can cost tens of thousands of dollars per PR. Ramp is experimenting with low-risk PRs reaching production without human involvement, and some frontend fixes ship with AI-narrated before-and-after videos. Ramp has stopped fine-tuning models, viewing it as a bet against model scaling improvements, except rarely for high-volume cases with a durable edge.

Organizationally, Ramp has no engineering manager role and has always used a player/coach model with leads who still code. Performance reviews prioritize business and customer impact over PR counts. Non-engineers contribute code and share agent sessions, and hiring looks for engineers who can push back against a model.

- Ramp's CTO merges 100-300 PRs/month, largely via the Inspect coding agent, and new engineers skip local setup entirely.
- Ramp mixes purchased tokens with self-hosted inference for small models, and auto-switches to half-price flex tiers at night and weekends.
- AI spend follows a long tail, so a few targeted optimizations (e.g., routing to models ~50x cheaper per task) beat many small tweaks.
- Agent code review (Review Buddy, Stamp Buddy) trades thoroughness against token cost; low-risk PRs to production without humans are being experimented with.
- Ramp stopped fine-tuning as a bet against model scaling improvements, and has no engineering manager role—leads still code and reviews reward business impact.