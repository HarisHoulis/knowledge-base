---
domain: ai-workflows
subdomain: coding-agents
concept: agent-workflow-hygiene
title: Forget AGI: Practical Hygiene for Coding Agents
sources:
  - title: "Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer"
    url: "https://www.youtube.com/watch?v=-ZQHi-OiED0"
    author: "AI Engineer"
    date: "2026-12-11"
---

# Forget AGI: Practical Hygiene for Coding Agents

Lucas Meijer argues that engineers using coding agents often over-engineer, chasing complex 'astronaut architect' setups instead of solving the problems they have today. The result, once agents are adopted across a team, is a codebase that becomes a mess of accumulated changes, and the instinct is to look for an elaborate solution rather than simple discipline.

His core remedy is a static follow-up prompt run after every implementation task: ask the agent to review its entire body of work, identify missed simplification opportunities, reuse code that makes sense to share, remove dead code, find remnants of previous attempts, and surface shortcuts taken. Executing this one consistent request after each task has a dramatic impact, he says, on keeping the codebase from degrading.

He also watches diff statistics as a sanity check against intuition: a change that is far larger than expected for a simple task is a red flag worth inspecting, and he prefers splitting plus/minus counts between production code and tests since large test additions are more acceptable than large implementation additions. On review, he notes no one seems happy with their workflow, and warns that agents asked to find problems will always find them, often producing far-fetched edge cases. He prefers starting reviews with fresh, empty context rather than the same agent that wrote the code, and asks review agents to supply proof (e.g., an integration test or Playwright script) for each conclusion.

He also flags the vague term 'competitive' review, which may mean using a different vendor's model (e.g., reviewing Opus output with GPT) or simply slowing the agent down.

- Run a fixed follow-up prompt after each agent task to simplify, deduplicate, and remove dead code and shortcuts.
- Use diff statistics as a red flag: changes far larger than intuition suggests warrant closer inspection, with production and test code counted separately.
- Start reviews with fresh context instead of reusing the implementing agent, which tends to stay on its prior trajectory.
- Require review agents to provide proof (tests or scripts) for each claimed problem, since agents asked to find problems will invent niche ones.
- Solve the problems you have today rather than building elaborate agent architectures.