---
domain: ai-workflows
subdomain: code-review-agents
concept: ci-code-verification-agent
title: Hands-on Gitar: An AI Code Verification Agent for Your CI
sources:
  - title: "Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar"
    url: "https://www.youtube.com/watch?v=d9EXwn1Eshs"
    author: "AI Engineer"
    date: "2026-12-16"
---

# Hands-on Gitar: An AI Code Verification Agent for Your CI

Taylor Luttrell-Williams (Sonar) presents a hands-on workshop on Gitar, an AI agent that verifies code changes inside CI rather than acting as a general-purpose code reviewer. The talk frames the problem that AI coding agents produce code faster than humans can review it, creating review bottlenecks, growing queues, unattended merges, and more production incidents as agents drift from project conventions, coding guidelines, and architecture.

Gitar is positioned as a solution that must be better than human review while keeping pace with the rate of change. Its stated differentiators are a high signal-to-noise ratio that minimizes false positives (improving fix rates and reducing token costs), CI failure diagnostics that separate real crashes from flaky bugs or infrastructure issues, and autonomous creation and testing of fixes — with the user retaining control over how much automation to allow.

The workshop is entirely browser-based: participants install Gitar as a GitHub application (free 14-day Gitar Pro trial) and work through a dedicated workshop repository with open branches. The progression moves from an out-of-the-box Gitar check on a basic pull request, to a project-specific configuration that teaches Gitar the team's rules, and finally to CI failure diagnostics and automated fixes. By the end, attendees have three verified pull requests and a working understanding of validation guidelines, repository rules, and CI failure analysis.

- AI coding agents generate changes faster than humans can review, causing review bottlenecks, growing queues, and more production incidents when agents ignore project conventions and architecture.
- Gitar is an AI agent for verifying code changes in CI, emphasizing a high signal-to-noise ratio and minimal false positives to improve fix rates and cut token costs.
- It diagnoses CI failures by distinguishing real crashes from flaky bugs and infrastructure issues, then creates and tests fixes autonomously while leaving the level of human involvement configurable.
- Setup is a GitHub app installation with a free 14-day Gitar Pro trial; the workshop runs entirely in the browser with no local tooling required.
- The workshop covers three scenarios: an out-of-the-box check, a project-specific configuration encoding team rules, and CI failure diagnostics with automated fixes.