---
domain: ai-workflows
subdomain: coding-agents
concept: gradual-autonomy-software-factory
title: Earning Autonomy: From Missions to Workstreams
sources:
  - title: "Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory"
    url: "https://www.youtube.com/watch?v=PEkRWqhBbl4"
    author: "AI Engineer"
    date: "2026-12-12"
---

# Earning Autonomy: From Missions to Workstreams

Luke Alvoeiro, who leads core agent development at Factory, argues that the teams getting the most from coding agents are not the ones that hand over the most work on day one, but those that gradually increase autonomy step by step until their setup resembles a real software factory. Factory is a platform for building "droids" and an environment for agent-driven software development, used by hundreds of thousands of developers at companies like Nvidia, T-Mobile, and Adobe. The software factory is a closed loop that takes signals from any source (a Sentry notification, an idea in Slack), converts them into changes, validates them, and learns from what the production environment shows. The process is standardized, not the result.

Factory's platform rests on five principles: it must be transparent, modular, manageable, efficient, and advanced. Contrary to the image of a lights-off building where requirements go in and merge PRs come out, the best factories are built around people: people decide what matters and learn to trust the droids over time, and the droids earn that trust by doing more and higher-quality work. Because each company's factory looks different, Factory sells the tools and building blocks rather than the factory itself.

Alvoeiro traces the evolution from Missions, an early multi-agent product that addressed the human attention bottleneck: you describe a goal, agree on a plan with an orchestrator, approve it, and the system implements for days or weeks. It worked well for clear, verifiable goals like migrations, but users reported three problems: it assumed everything could be planned in advance and offered no interactive communication during implementation; adding competitive review to every execution stage ballooned scope (roughly 60 to over 200 features) and with it token bills and timelines; and context was kept for only one person, so the rest of the team couldn't reuse what was learned.

Rethinking the design, the team landed on an operating-system mental model: running dozens or hundreds of agents at once raises the same problems OSes solved—planning work, safe multitasking, and sharing state. Since long-running agents iterate thousands of times, small inefficiencies (an unnecessary output query, an oversized tool output, a prompt-cache miss) compound. The most important change was programmatic tool calling, or "code mode": instead of calling one tool, waiting for the model, then calling the next, the model writes a small program that executes many tools at once and returns only the relevant data.

- The best coding-agent adopters increase autonomy gradually rather than delegating the most work on day one.
- A software factory is a closed loop: signals from any source become changes, which are validated and fed back from production.
- Missions worked for clear, verifiable goals but failed on interactivity, cost/time (competitive review at every stage inflated scope), and single-person context.
- Running many agents at once recreates OS problems—work planning, safe multitasking, shared state.
- Programmatic tool calling ("code mode") lets the model run many tools in one small program, avoiding per-tool round trips and excess output.