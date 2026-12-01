---
domain: ai-workflows
subdomain: agent-optimization
concept: agent-optimization-loop
title: Microsoft Foundry Adds an Optimization Loop for Production Agents
sources:
  - title: "Microsoft Foundry Adds an Optimization Loop for Production Agents"
    url: "https://www.infoq.com/news/2026/11/foundry-agent-optimizer-loop/"
    author: "Steef-Jan Wiggers"
    date: "2026-11-30"
---

# Microsoft Foundry Adds an Optimization Loop for Production Agents

Microsoft has added a continuous improvement capability to Microsoft Foundry that connects production traces, expert annotations, and evaluations to an agent optimizer. The optimizer proposes and ranks changes to an agent's instructions, skills, and model, closing the loop between observing agents in production and improving them (Wiggers, InfoQ).

The Insights component is generally available, while the optimizer and training options remain in preview, indicating the feedback-and-optimization workflow is still maturing. The approach treats agent quality as an ongoing cycle rather than a one-time configuration, using real production data and human expert input as the basis for suggested improvements.

- Foundry links production traces, expert annotations, and evaluations into an agent optimizer
- The optimizer proposes and ranks changes to instructions, skills, and model
- Insights are generally available; optimizer and training options are in preview