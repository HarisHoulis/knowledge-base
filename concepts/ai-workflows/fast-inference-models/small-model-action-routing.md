---
domain: ai-workflows
subdomain: fast-inference-models
concept: small-model-action-routing
title: Autocomplete for Actions: System One from the UI to the DB
sources:
  - title: "Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday"
    url: "https://www.youtube.com/watch?v=5hhlNHRVxB4"
    author: "AI Engineer"
    date: "2026-11-28"
---

# Autocomplete for Actions: System One from the UI to the DB

Scott Roberts of Workday describes experimenting with a small, fast model (referred to as "Jev") to handle HR and finance tasks that fall into two buckets: quick actions (checking salary, requesting a day off) and data-heavy investigation. He argues that a typical agent loop calls an LLM at every stage—deciding what to do, launching tools, evaluating results—which is both too much slow, deliberate "System Two" intelligence and the wrong tool for the job, since LLMs are "a hammer looking for a nail."

- Agent loops that call an LLM at every step are slow and expensive; many steps need fast, cheap classification instead
- Small models can route and categorize out of the box without a curated golden dataset or constant retraining, unlike traditional classifiers
- Latency around 20ms enables interactive loops while the user is still typing
- Workday demos move from predicting what a user wants to say to predicting what they want to do—autofilling actions like time-off requests, payslip lookups, and meeting scheduling