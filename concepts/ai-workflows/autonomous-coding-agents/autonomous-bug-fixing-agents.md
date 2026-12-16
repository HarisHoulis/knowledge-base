---
domain: ai-workflows
subdomain: autonomous-coding-agents
concept: autonomous-bug-fixing-agents
title: Our Agents Shipped 6,000 PRs. Now They Build Features
sources:
  - title: "Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog"
    url: "https://www.youtube.com/watch?v=bQp756z71R0"
    author: "AI Engineer"
    date: "2026-12-15"
---

# Our Agents Shipped 6,000 PRs. Now They Build Features

Alex Lebedev of PostHog's AI research and autopilot teams describes how PostHog built a system of background agents that detect product problems and ship fixes without human intervention. Rather than the usual loop — a metric changes, an agent investigates, opens a PR, and a human reviews and releases — PostHog runs many background agents fed by many different sources so engineers can focus on building new things instead of maintaining the product.

The system draws on multiple detection sources, including error tracking and Replay Vision, a visual encoder PostHog trains in-house to spot issues in user sessions. In the live demo, a deliberately broken button produces DOM exceptions in error tracking, Replay Vision flags the user clicking with no result, and the pipeline produces a report and a PR that the presenter merges and deploys.

Scale claims are large: roughly 6,000 PRs and about 3 million sandboxes across 10,000 organizations, with one user reportedly merging thousands of PRs through autopilot. Lebedev frames the trust model as a discovered side effect: a customer said autopilot lets them merge freely because if something breaks, the autopilot notices and fixes it faster than they could. He notes that half of the resulting products were found by accident, and that the original goal was simply to make existing data work for them.

- PostHog runs many background agents across many signal sources (error tracking, Replay Vision) instead of a single notification-driven agent loop.
- Replay Vision is a self-trained visual encoder that detects issues directly in user session recordings.
- The end-to-end loop — detect, report, open PR, merge, deploy — is demonstrated live on a seeded bug.
- Reported scale: ~6,000 PRs, ~3 million sandboxes, 10,000 organizations, with one user merging thousands of PRs via autopilot.
- A customer's stated benefit: autopilot makes merging safe because it detects and fixes regressions faster than a human can.