---
domain: ai-workflows
subdomain: agentic-code-review
concept: multi-agent-pr-review
title: Agentic Code Review with Omnigent
sources:
  - title: "Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks"
    url: "https://www.youtube.com/watch?v=TqWEJhxcWzk"
    author: "AI Engineer"
    date: "2026-12-13"
---

# Agentic Code Review with Omnigent

Elise Gonzales (PM) and Bradford Chang (solutions architect) at Databricks present Omnigent, an open-source meta-framework for running agentic code review across multiple tools and models. They frame the problem as a human-attention bottleneck: the Omnigent repo alone received roughly 4,400 merge requests in a single month, making manual review of every PR, bug report, and feature request unrealistic. The proposed shift is to let agents produce first drafts of decisions and only involve people where their judgment genuinely matters.

Omnigent provides a single API over Claude Code, Codex, Pi, and other tools, letting teams combine them with models from different vendors. It adds OS-level sandbox and policy controls plus auditing of every action, so teams can compare what Claude and Codex say about the same review without reconfiguring each tool. Collaboration features let reviewers inspect agent sessions and decisions before committing to anything.

A concrete example: an agent caught a subtle bug in a real Omnigent PR — where forcing a terminal exit could irreversibly lose responses awaiting delivery — before a human engineer had looked at it, allowing the author to fix it prior to review. The speakers argue that running different checks at different stages with different models and tools yields more diverse and better results, and that this lets the project scale changes quickly while staying responsible.

- Agent-generated code has exploded PR volume (~4,400 merge requests in a month for Omnigent), making human-first review infeasible; agents should produce first drafts and humans should focus attention on high-stakes decisions.
- Omnigent is a meta-framework exposing one API across Claude Code, Codex, Pi, and other tools, so multiple models can be combined and compared on the same review.
- OS-level sandbox policies and full action auditing provide control and traceability across all underlying tools.
- Agents can catch subtle, hard-to-spot bugs (e.g., irreversible loss of responses on forced terminal exit) before human review, enabling faster and more responsible merges.
- Session-level collaboration lets humans inspect agent decisions and adjust the process before committing.