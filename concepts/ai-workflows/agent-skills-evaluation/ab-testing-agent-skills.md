---
domain: ai-workflows
subdomain: agent-skills-evaluation
concept: ab-testing-agent-skills
title: How Uber Tests Whether Agent Skills Improve Results
sources:
  - title: "How Uber Tests Whether Agent Skills Improve Results"
    url: "https://www.infoq.com/news/2026/12/uber-agent-skills/"
    author: "Eran Stiller"
    date: "2026-12-09"
---

# How Uber Tests Whether Agent Skills Improve Results

Uber Engineering described an approach for validating whether an agent skill actually improves outcomes, rather than assuming it does. The method runs the same prompts with and without the skill in an isolated environment, then has a judge select the better answer without knowing which run used the skill, making the comparison blind.

Beyond the with/without comparison, Uber also tests versions of the skill with parts removed to determine which instructions still contribute value. This ablation-style testing matters because model behavior changes over time, so instructions that once helped may become redundant or harmful.

The core idea is treating agent skills as hypotheses subject to empirical evaluation: controlled, blind comparison plus incremental removal to isolate what actually helps.

- Skills are validated by running identical prompts with and without the skill in an isolated environment
- A judge compares answers blind to which run used the skill, reducing bias
- Ablation testing—removing parts of a skill—identifies which instructions still help
- Periodic re-testing is needed because model changes can alter a skill's effectiveness