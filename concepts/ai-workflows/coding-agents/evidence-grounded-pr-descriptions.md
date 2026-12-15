---
domain: ai-workflows
subdomain: coding-agents
concept: evidence-grounded-pr-descriptions
title: Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin
sources:
  - title: "Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin"
    url: "https://www.youtube.com/watch?v=8DEN90VhnRo"
    author: "AI Engineer"
    date: "2026-12-15"
---

# Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin

Stephen Chin (Neo4j) and Cassandra Chin present Tracetoon and Relate, tools for making pull request descriptions trustworthy by grounding them in reconstructed agent sessions rather than unverified claims. The talk opens with the problem that a passing test is only useful evidence when it actually applies to the code being submitted, illustrated by a PR story where test claims were stale and command attribution was unclear.

Tracetoon reconstructs agent sessions to produce PR descriptions and comics grounded in real work, running a research-and-review loop that checks claims against what the agent actually did. The speakers discuss command attribution and stale test claims as core failure modes, and compare writing and review strategies that improve PR quality while reducing token costs — including using cheaper models and pairing strong writers with parallel reviewers.

Relate introduces connected evidence: changes, decisions, and checks are linked so that graph neighborhoods can be used to generate focused briefs for review. The talk also covers building evidence deterministically, project benchmarks and token costs, and how Tracetoon, Relate, and contribution rules fit together in practice.

- A passing test is only evidence when it applies to the submitted code; stale test claims and unclear command attribution undermine PR trust.
- Tracetoon reconstructs agent sessions to generate PR descriptions and comics grounded in actual work, via a research-and-review loop.
- Relate connects changes, decisions, and checks so graph neighborhoods can produce focused review briefs.
- Writing and review strategies — cheaper models, strong writers, parallel reviewers — improve PR quality while lowering token costs.
- Evidence can be built deterministically rather than relying on model narration alone.