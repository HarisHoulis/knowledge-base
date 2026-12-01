---
domain: ai-workflows
subdomain: llm-search-grounding
concept: decoupled-search-grounding
title: DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning
sources:
  - title: "DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning"
    url: "https://www.infoq.com/news/2026/11/doordash-decoupled-search/"
    author: "Leela Kumili"
    date: "2026-11-30"
---

# DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning

DoorDash introduced Decoupled Search Grounding, an MCP-compatible gateway that separates web retrieval from LLM reasoning, according to InfoQ's report by Leela Kumili. Rather than letting the model's native search grounding handle retrieval, the gateway externalizes that step so search can be managed independently of the reasoning model.

The gateway supports interchangeable search providers, exact and semantic caching, configurable retrieval depth, and provider fallbacks. These features let DoorDash tune retrieval behavior and reuse cached results instead of paying for redundant searches.

In production query-intent evaluations, the approach reduced search costs by more than 98% while maintaining accuracy comparable to native search grounding. The key takeaway is that decoupling retrieval from reasoning can deliver large cost savings without sacrificing quality.

- Decoupled Search Grounding is an MCP-compatible gateway that separates web retrieval from LLM reasoning
- Supports interchangeable search providers, exact and semantic caching, configurable retrieval depth, and provider fallbacks
- Reduced search costs by more than 98% in production query-intent evaluations
- Maintained accuracy comparable to native search grounding