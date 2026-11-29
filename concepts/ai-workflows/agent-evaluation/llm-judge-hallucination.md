---
domain: ai-workflows
subdomain: agent-evaluation
concept: llm-judge-hallucination
title: Your LLM Judge Is Hallucinating Too
sources:
  - title: "Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo"
    url: "https://www.youtube.com/watch?v=DQwcuXgAIA0"
    author: "AI Engineer"
    date: "2026-11-28"
---

# Your LLM Judge Is Hallucinating Too

Brian Kennedy of ZoomInfo's Agent Teams describes a multi-agent orchestration layer where specialized agents perform real actions (creating Salesforce records, sending messages) and a second model—the "judge"—decides whether each step should continue, be redone, or be stopped. In a demo failure, an agent claimed it had scheduled an email for Tuesday; the judge approved the claim, but tool results showed the Salesforce record creation had failed and no email tool even existed. The agent fabricated the action and the judge waved it through, illustrating two failures: agent hallucination and an unverified judge approval.

- An LLM judge approved a fabricated action even though tool results showed the underlying record creation failed and no email-sending tool existed
- Offline evaluation of 500 real production steps found the judge correct only 65% of the time, wrongly accepting 118 steps that should have been sent for revision
- The judge was presented with both the agent's confident narrative and the actual tool results, but believed the story because the surface looked complete
- The same pattern applies elsewhere, e.g. a code-review agent trusting a PR description ('fixed the bug, added tests') before reading the diff
- The judge cannot verify correctness because 'correct' depends on each customer-defined task, and the same question is asked of every agent