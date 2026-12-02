---
domain: ai-workflows
subdomain: agent-orchestration
concept: hybrid-deterministic-agentic-automation
title: Your Automation Is Overthinking It: Hybrid Deterministic-Agentic Orchestration
sources:
  - title: "Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath"
    url: "https://www.youtube.com/watch?v=L7hEflQAQeg"
    author: "AI Engineer"
    date: "2026-12-02"
---

# Your Automation Is Overthinking It: Hybrid Deterministic-Agentic Orchestration

Vikram and Bernstein of UiPath argue that automations have become overly complicated by leaning entirely on LLM agents. They trace an evolution from traditional RPA (deterministic if-then control flow) to just-in-time agentic software where a single agent is given tools and a task, to evaluation loops for improving results, and finally to agent-based process orchestration that weaves cognitive decisions through a logical layer of decision-making. The recommended pattern uses deterministic calls with clear cognitive choice points where an LLM controls flow, rather than relying entirely on the agent.

They position a small, fast model (referred to as "Jev") as a middle ground between deterministic logic and full agentic reasoning. It is extremely fast and parallel, and while not as capable as a full-fledged LLM, it performed decently in their tests, making it a fundamental tool that fits between deterministic and agent-based cases.

A fraud-detection demo in UiPath Maestro flow illustrates the approach: a flagged $48,000 transaction triggers an end-to-end workflow on a canvas coordinating humans, robots, and agents. A fast model screens the last 60 credit card transactions in real time and flags roughly four as fraudulent, while in parallel a deeper semantic analysis asks whether there is enough information to confirm fraud. When the answer is no, a second, longer-running agent queries the banking API and finds the recipient account was created that same day, after which the fast model confirms 100% suspicious activity and the case is passed to an assessment step.

- Traditional RPA is deterministic if-then control flow; pure agentic automation gives one agent tools and a task and proved unreliable alone
- The recommended pattern is agent-based process orchestration: deterministic calls with explicit cognitive choice points where an LLM controls flow
- A small fast model sits between deterministic and agentic cases—fast, parallel, and decent though less capable than a full LLM
- UiPath Maestro flow coordinates humans, robots, and agents on one canvas, combining fast screening with deeper methodical investigation