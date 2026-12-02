---
domain: ai-workflows
subdomain: ai-infrastructure
concept: in-house-ai-infra
title: Inside Ramp's AI Transformation
sources:
  - title: "Inside Ramp's AI Transformation"
    url: "https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation"
    author: "Gergely Orosz"
    date: "2026-12-01"
---

# Inside Ramp's AI Transformation

Ramp, a ~2,000-person fintech with ~300 engineers, built its entire AI infrastructure in-house rather than buying it, and is now productizing pieces of it (Ramp Router, Inspect, Glass). The company had a head start from its 2023 acqui-hire of Cohere.io, whose team had spent 18 months building on LLMs before most companies started. Ramp's Applied AI team first built a waterfall fallback router for LLM providers, which gave observability into per-request usage and enabled cost controls; smart routing and cost optimization cut its AI bill by 30%.

Ramp's success with agents rests on quality gates built before AI: static analysis, unit tests, and a 3,500-test end-to-end suite that runs in ~5 minutes with ~0.1% flakiness (using HTTP record/replay inspired by Ruby's VCR). On top of this, the autonomous testing agent Testo reads PR diffs, builds an adversarial test plan, executes it against staging, and reports issues via screenshots and videos—throwing its tests away to avoid overfitting. Ramp also built its own managed agent harness, Laminar, to get durable execution, sandboxed code execution, subagents, multiplayer sessions, lifecycle hooks, internal integrations, and full observability, avoiding provider lock-in.

Seven key decisions drove the transformation: build AI infra in-house; invest in quality gates before going all-in on agents; embrace new software-building characteristics (engineers own code they haven't read, rewrites are cheap); don't mandate tool usage or centralize an AI team initially; automate fixing of broken things (CI issues, production errors, oncall fixes); make development "multiplayer" by default (every Inspect session is public and joinable); and turn non-engineers into builders via Ramplify, Glass, and Dojos. Adoption of Inspect hit 99% of engineers, with coding sessions up sixfold since June. Things that didn't work: local agents, every team building its own harness, and tying AI spend to business outcomes—notably, product releases stayed flat even as engineers commit 6x more code.

- Ramp built its own LLM router, agent harness (Laminar), and coding agent (Inspect) in-house, cutting AI costs 30% and avoiding provider lock-in.
- Pre-existing quality gates—static analysis, unit tests, and a fast 3,500-test E2E suite—were the foundation for safely deploying AI agents.
- Ramp does not mandate AI tools or centralize an AI team; adoption grew organically to 99% of engineers using Inspect.
- Multiplayer-by-default coding sessions and non-engineer builder platforms (Ramplify, Glass, Dojos) reshape how software is built.
- Not everything worked: local agents, per-team harnesses, and tying AI spend to business outcomes failed, and product releases stayed flat despite 6x more code committed.