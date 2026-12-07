---
domain: ai-workflows
subdomain: inference-engineering
concept: coding-agent-inference-optimization
title: Inference Engineering for Coding Agents
sources:
  - title: "Inference Engineering for Coding Agents — Philip Kiely, Baseten"
    url: "https://www.youtube.com/watch?v=u-Gy1PQ4dYw"
    author: "AI Engineer"
    date: "2026-12-06"
---

# Inference Engineering for Coding Agents

Philip Kiely of Baseten argues that before optimizing low-level inference details, teams should first route requests to the right model, since the field moves so fast that techniques like turbo-quantization and DFlash are quickly superseded (e.g., DFlash replaced by DSpark). Most routers for coding agents use only two or three models (an advanced and a fast model, sometimes a medium one), as seen in Claude Code and Codex, rather than trying to select from the full Pareto front of models.

Routing is framed as a decision problem: estimate the probability of success minus the cost, where cost is the actual cost of completing the task (tokens consumed times price), not just price per million tokens. Because estimating task difficulty is hard even for humans, routers are trained on traces of programming tasks—ideally from your own agent's dataset, otherwise generalized public benchmark data.

The talk also covers speculation (with an update on DSpark), KV cache management, affinity of subagent sessions, and kernel optimization—noting that speeding up kernels alone is not always enough to improve output.

- Optimize routing before low-level inference work so you don't save 5% where 50% is available
- Most coding-agent routers use two or three models rather than a large model landscape
- Route by expected value: probability of success minus actual task cost, not price per token
- Train routers on agent traces, ideally your own data, otherwise public benchmarks
- Kernel optimization alone is not always sufficient to speed up output