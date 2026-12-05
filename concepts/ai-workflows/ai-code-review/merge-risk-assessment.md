---
domain: ai-workflows
subdomain: ai-code-review
concept: merge-risk-assessment
title: Should This Merge? Automating PR Risk Assessment with AI
sources:
  - title: "Should This Merge? — Itamar Friedman, Qodo"
    url: "https://www.youtube.com/watch?v=u97zh6Rx8to"
    author: "AI Engineer"
    date: "2026-12-04"
---

# Should This Merge? Automating PR Risk Assessment with AI

Itamar Friedman argues that AI code generation has flooded teams with pull requests, worsening review SLAs, and that most AI code review tools only point out what is wrong in the code rather than answering the real bottleneck question: should this PR be merged at all. Automating that decision requires teaching AI to assess merge risk, not just produce findings that still need human verification.

He breaks merge risk into orthogonal dimensions: potential damage (e.g., changes to a shared transaction library are riskier than docs), impact radius (how many user stories or components are implicitly affected), reversibility (one-way vs. two-way doors, with database migrations as a classic one-way door), and complexity, which is distinct from size and challenges both humans and AI.

The output should not be a vague label like "merge risk: medium" but a senior-specialist-level description: an overall risk with a short sentence per dimension, plus supporting material such as a full report, validations, and a cue for the agent on how to lower the risk. He notes PRs remain a useful unit for rollback and recovery even as their volume grows.

- AI code generation creates PR pileups that worsen review SLAs; the killer feature is deciding whether a PR can merge, not just flagging issues.
- Merge risk decomposes into potential damage, impact radius, reversibility (one-way vs. two-way doors), and complexity.
- Complexity is not the same as size; complex changes are hard for both humans and AI to assess.
- Labels alone are insufficient—output a concise senior-specialist-level risk description with per-dimension rationale and supporting evidence.
- Include guidance for agents on how to reduce risk, e.g., moving a merge from medium to low.