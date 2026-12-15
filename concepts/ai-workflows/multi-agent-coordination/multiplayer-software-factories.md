---
domain: ai-workflows
subdomain: multi-agent-coordination
concept: multiplayer-software-factories
title: Multiplayer Software Factories — Patrick Debois, Tessl
sources:
  - title: "Multiplayer Software Factories — Patrick Debois, Tessl"
    url: "https://www.youtube.com/watch?v=jff02Et8VvA"
    author: "AI Engineer"
    date: "2026-12-14"
---

# Multiplayer Software Factories — Patrick Debois, Tessl

Patrick Debois describes how running coding agents across a team turns familiar solo-agent workflows into coordination problems: one main branch and one shared backlog no longer scale when every teammate is driving agents in parallel. The talk maps the shift from solo coding to "multiplayer software factories," framing the core challenges as dividing ownership, isolating context, resolving conflicting intent, and testing combinations of changes.

On the technical side, Debois covers splitting work and ownership, isolating more than just code, negotiating scope and resolving conflicts, and testing the combined intent of changes rather than individual diffs. He points to merge trains and speculative queues as mechanisms for handling concurrent agent output, alongside agent conflicts, CI costs, and the ongoing maintenance burden of the factory itself.

On the human side, he addresses humans and agents working from one shared board, fast feedback loops and human handoffs, shared decisions with smaller reviews, risk management via canaries and recovery, and keeping the team informed. He closes by reframing the role as "factory engineer," and in Q&A discusses deciding what to build, budgets and factory maintenance, and how platforms can reuse familiar concurrency lessons.

- Parallel coding agents turn shared branches and backlogs into coordination problems requiring explicit ownership and context isolation.
- Testing must validate the combined intent of concurrent changes, not just individual diffs — merge trains and speculative queues help.
- Agent conflicts, CI costs, and factory maintenance are recurring operational costs of multiplayer agent workflows.
- Humans and agents share one board; smaller reviews, shared decisions, canaries, and recovery paths manage risk.
- The emerging role is "factory engineer," applying familiar concurrency lessons to agent-driven delivery.