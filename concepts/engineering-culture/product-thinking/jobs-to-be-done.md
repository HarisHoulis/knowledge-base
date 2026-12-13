---
domain: engineering-culture
subdomain: product-thinking
concept: jobs-to-be-done
title: Stop Taking Tickets, Start Applying Jobs Theory
sources:
  - title: "Stop Taking Tickets, Start Applying Jobs Theory"
    url: "https://www.youtube.com/watch?v=vAzvoOkA70c"
    author: "Kent C. Dodds"
    date: "2026-06-16"
---

# Stop Taking Tickets, Start Applying Jobs Theory

Kent C. Dodds argues that backlogs are fundamentally flawed because they are lists of solutions someone else chose, rather than statements of what the user is actually trying to accomplish. The core question engineers should ask is not just "what is the problem" but "where is the user trying to go and what progress are they trying to make" [source].

He draws on Clay Christensen's Jobs Theory (also called "tasks to be completed"): people "hire" products to make progress in a specific situation, and they can fire them or hire them repeatedly. The distinction between a "big hire" (buying the bridge) and "small hire" (crossing it) matters — if the solution breaks down mid-journey, the user finds another bridge [source].

Dodds notes that AI agents have made creating solutions cheap and fast, which shifts the risk: the expensive mistake is no longer bad code but building the wrong thing, moving quickly in the wrong direction. Applying jobs theory helps decide not only whether to build something but how to build it, by framing each feature as a job description that guides later design and architectural decisions [source].

He illustrates the failure mode with Wayne's story of an Australian real estate system built to handle the entire population logging in simultaneously — a year of microservices work costing 1.2 million AUD — that nobody used, because real users were just browsing listings on a regular Tuesday [source].

- Backlogs list pre-chosen solutions; engineers should instead ask what progress the user is trying to make.
- Jobs Theory: users hire products to make progress in a specific situation, and can fire or re-hire them.
- AI makes solution creation cheap, so the costly error is building the wrong thing fast, not writing bad code.
- Framing a feature as a job description (three key questions) guides both whether and how to build it.
- Ignoring the real job led to a 1.2M AUD system nobody used, built for a scenario that never happens.