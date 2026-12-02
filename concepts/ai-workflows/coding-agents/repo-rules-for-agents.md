---
domain: ai-workflows
subdomain: coding-agents
concept: repo-rules-for-agents
title: Refreshing Stale Code Intelligence
sources:
  - title: "Presentation: Refreshing Stale Code Intelligence"
    url: "https://www.infoq.com/presentations/ai-coding-agents-repo-rules/"
    author: "Jeff Smith"
    date: "2026-12-02"
---

# Refreshing Stale Code Intelligence

Jeff Smith's presentation addresses the "intelligence gap" in agentic code generation: AI coding agents rely on retrieval (RAG) over existing code and documentation, but RAG cannot retrieve undocumented tribal knowledge that lives only in engineers' heads. As a result, agents operate on a stale or incomplete picture of a codebase's real constraints.

Smith backs this up with concrete data on PR review fatigue—the cost of reviewing agent-generated changes that violate unwritten architectural rules—and introduces repo fingerprinting as a way to characterize a codebase's structure and conventions. The framing shifts the problem from "give the model more context" to "capture the constraints the model can't infer."

For engineering leaders, the talk offers practical workflows: extract architectural constraints explicitly, treat context as a finite budget and prioritize what goes into it, and encode durable codebase rules that are enforced consistently across the SDLC rather than re-explained per prompt.

- RAG cannot surface undocumented tribal knowledge, leaving an intelligence gap in agentic code generation
- PR review fatigue is a measurable cost of agents violating unwritten architectural rules
- Repo fingerprinting helps characterize a codebase's structure and conventions for agents
- Context should be treated as a finite budget with explicit prioritization
- Durable codebase rules should be enforced across the SDLC, not re-stated per prompt