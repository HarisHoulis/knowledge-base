---
domain: ai-workflows
subdomain: coding-agents
concept: agent-harness-loop
title: Building a Coding Agent Harness From an Empty Loop
sources:
  - title: "Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM"
    url: "https://www.youtube.com/watch?v=hUCn9ZnXujQ"
    author: "AI Engineer"
    date: "2026-12-03"
---

# Building a Coding Agent Harness From an Empty Loop

Tejas Kumar (IBM) demonstrates constructing a coding agent harness starting from an empty loop rather than adopting an existing framework. The core of the harness is a simple iterative loop that repeatedly invokes the model and executes its requested actions, such as reading files in a project.

The demo shows the agent being asked to read each file (excluding node_modules) one by one, and the speaker checks whether the agent respects a step limit. When the agent reaches 25 steps, the guardrail triggers and halts further execution, confirming that a bounded loop prevents runaway behavior.

The talk emphasizes that guardrails like step limits are a fundamental, easily implemented part of an agent harness, and that the underlying mechanism is a straightforward loop rather than something requiring heavy tooling.

- A coding agent harness can be built from a minimal loop that invokes the model and executes its actions
- Step limits act as guardrails that stop the agent after a fixed number of iterations (e.g., 25 steps)
- The demo agent reads project files sequentially, excluding node_modules
- Guardrails are simple to implement and verifiably work within the loop