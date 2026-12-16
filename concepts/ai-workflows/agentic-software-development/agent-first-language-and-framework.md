---
domain: ai-workflows
subdomain: agentic-software-development
concept: agent-first-language-and-framework
title: One dev, a new language, three months: the story of Exact
sources:
  - title: "One dev, a new language, three months: the story of Exact"
    url: "https://newsletter.pragmaticengineer.com/p/exact-deepdive"
    author: "Gergely Orosz"
    date: "2026-12-15"
---

# One dev, a new language, three months: the story of Exact

Charlie Cheever, co-founder and CEO of Expo, built a new programming language (Contract) and a cross-platform framework (Exact) targeting native-equivalent performance on web, iOS, Android, Windows, Mac, and Linux — largely solo in about three months, with help from Expo colleagues. The project challenges the conventional wisdom that agents only work well in languages with extensive training data: Cheever argues a new language can win on performance (explicit dependency awareness across UI, state, OS events, and user actions), full control of the stack, and compiler errors written specifically so agents can learn by trial and error. He also notes that AI collapses the multi-year cost of building a compiler and runtime into months, enabling experimentation that was previously too expensive.

The timeline shows aggressive iteration: weekend experiments in January 2026, a React-based "v1" around June, a from-scratch Rust + Contract rewrite ("Exact 2") in September after realizing the performance bar was SwiftUI and Jetpack Compose rather than React Native, a public pre-alpha release in November, and a further core rewrite ("Exact 3") in December that added a JavaScript engine to replace Hermes. The Exact repo saw over 5,000 commits in November alone, roughly 75% from Cheever.

A central practice is Linked Literate Programming (LLP), a framework built on Knuth's literate programming idea: roughly 2,000 cross-linked markdown files — research notes, RFCs, specs, explainers, plans, and principles — that agents read and act on. In this setup the specs, not the code, are treated as the source of truth, and agents regenerate code from them; Cheever prefers well-described issues over pull requests. Agents run across a deliberately diverse fleet of 19 machines (Mac Studios, Mac Minis, MacBooks, Linux boxes, Windows machines) plus physical iOS and Android devices, connected via Tailscale and SSH, with load balancing delegated to the agents themselves. Orchestrator models split work and pick machines, while other models write and review code.

- A new language can be viable for agents if it offers strong upsides — explicit cross-stack dependency awareness, full stack control, and agent-friendly compiler errors — since agents learn by trial and error.
- AI compresses language and runtime development from years to months, making mid-project full rewrites and ambitious experiments practical for a single developer.
- Linked Literate Programming treats cross-linked markdown specs, RFCs, and research notes as the real source code, with agents generating and regenerating implementation from them.
- Agents are given a heterogeneous fleet of Mac, Linux, and Windows machines plus physical devices, and are trusted to select machines and balance load themselves.
- The project targets native-equivalent performance across six platforms by combining a purpose-built language, heavy Rust use, and per-OS generated runtimes.