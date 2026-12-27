---
domain: ai-workflows
subdomain: coding-agents
concept: technical-debt-with-coding-agents
title: Coding Agents Lower Tolerance for Technical Debt
sources:
  - title: "You Can't Force People to Fix Things: An Interview with Colin Percival"
    url: "https://simonwillison.net/2026/Dec/27/hn-51072289/"
    date: "2026-12-27"
---

# Coding Agents Lower Tolerance for Technical Debt

In a comment on a Hacker News discussion of "You Can't Force People to Fix Things: An Interview with Colin Percival," Simon Willison describes how leaning heavily into coding agents has sharply reduced his tolerance for technical debt. He notes that accumulating debt used to be a development-time trade-off: a short-term advantage in exchange for paying it down later.

With agents, that calculus changes. Tasks like restructuring a method into a new class and updating tests, docs, and all call sites become a single prompt that can run as a side quest, with the resulting work reviewed a few minutes later. Because the cost of cleanup drops so much, deferring it no longer looks like a good trade.

- Technical debt was traditionally a time trade-off: short-term speed for later repayment.
- Coding agents turn refactoring plus test and doc updates into a single prompt run as a side quest.
- Lower cleanup cost means less reason to defer fixes, so tolerance for technical debt drops.