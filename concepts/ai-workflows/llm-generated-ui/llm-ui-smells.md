---
domain: ai-workflows
subdomain: llm-generated-ui
concept: llm-ui-smells
title: LLM UI Smells & How to Avoid Them
sources:
  - title: "LLM UI Smells & How to Avoid Them"
    url: "https://simonwillison.net/2026/Dec/7/llm-ui-smells/"
    author: "Simon Willison"
    date: "2026-12-07"
---

# LLM UI Smells & How to Avoid Them

Simon Willison highlights a Gist by Taylor Finley cataloguing recurring visual and copy "tells" that reveal LLM-generated UI design, analogous to the well-known cliches of LLM-generated text. As developers increasingly use tools like Claude for UI design, these patterns become recognizable.

Specific smells include monospace ALL-CAPS "eyebrow" sub-headings, context leakage in copy (e.g. adding "All files processed locally in your browser" to any file-input tool), "fingernail" cards with colored curved top borders and card inception, and performative marketing copy that makes every screen read like an insecure startup landing page.

The Gist is designed to be pasted into an agent to run an audit pass over a project. Willison tried it on one of his own projects and it caught an issue he hadn't yet removed.

- LLM-generated UI has recognizable tells, similar to LLM text cliches
- Common smells include ALL-CAPS monospace eyebrows, fingernail cards, and performative marketing copy
- Models leak context into copy, e.g. claiming local file processing for any file input
- The Gist can be pasted into an agent to audit a project for these patterns