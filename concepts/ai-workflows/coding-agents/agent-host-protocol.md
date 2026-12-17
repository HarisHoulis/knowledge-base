---
domain: ai-workflows
subdomain: coding-agents
concept: agent-host-protocol
title: GitHub Introduces Agent Host Protocol for Cross-Device AI Agent Sessions
sources:
  - title: "Github Introduces Agent Host Protocol for Cross-Device AI Agent Sessions"
    url: "https://www.infoq.com/news/2026/12/github-agent-host-protocol/"
    author: "Leela Kumili"
    date: "2026-12-16"
---

# GitHub Introduces Agent Host Protocol for Cross-Device AI Agent Sessions

GitHub has introduced the open Agent Host Protocol (AHP), which lets AI agent sessions persist and continue across editors, mobile apps, and cloud environments. The protocol is designed so that a session started in one client can be picked up in another without losing context.

AHP uses URI-identified channels to connect clients to an agent session, and a reducer-based state model to synchronize clients and reconcile interrupted or in-flight actions. Reference implementations are available in both TypeScript and Rust, and the protocol is published as an open specification.

- AHP is an open protocol for continuing AI agent sessions across editors, mobile apps, and cloud environments
- Sessions are addressed via URI-identified channels
- Reducer-based state synchronization handles client sync and reconciliation of interrupted actions
- Implementations exist in TypeScript and Rust