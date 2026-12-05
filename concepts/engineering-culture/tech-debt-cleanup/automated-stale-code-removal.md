---
domain: engineering-culture
subdomain: tech-debt-cleanup
concept: automated-stale-code-removal
title: Uber AutoClean Removes 1 Million Lines of Stale Code and 16,000 Feature Flags
sources:
  - title: "Uber Autoclean Removes 1 Million Lines of Stale Code and 16,000 Feature Flags"
    url: "https://www.infoq.com/news/2026/12/uber-autoclean-flag-cleanup/"
    author: "Leela Kumili"
    date: "2026-12-04"
---

# Uber AutoClean Removes 1 Million Lines of Stale Code and 16,000 Feature Flags

Uber's AutoClean system has removed more than 16,000 stale feature flags and over 1 million lines of code across its monorepositories. The workflow combines AI agents, PolyglotPiranha structural transformations, CI repair, and independent CodeCourt validation before changes reach owning teams for human review.

The pipeline is notable for its layered design: AI agents drive the cleanup, PolyglotPiranha handles structural code transformations, and a CI repair step fixes breakage introduced by the changes. An independent CodeCourt validation stage acts as a gate before any change is surfaced to the owning teams, who retain final human review authority.

By automating detection and removal of stale flags and dead code, AutoClean addresses the accumulation of technical debt at monorepo scale while keeping human owners in the loop for approval.

- AutoClean removed over 16,000 stale feature flags and 1 million+ lines of code across Uber's monorepositories
- The workflow combines AI agents, PolyglotPiranha structural transformations, and CI repair
- Independent CodeCourt validation gates changes before they reach owning teams
- Human review by owning teams remains the final step before changes land