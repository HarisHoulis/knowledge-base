---
domain: ai-workflows
subdomain: agent-architecture
concept: agent-shapes
title: Agent Shapes: From Long-Horizon to Open-Ended
sources:
  - title: "Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, @deeplearningexplained"
    url: "https://www.youtube.com/watch?v=QMtY2ZVLyUY"
    author: "AI Engineer"
    date: "2026-12-05"
---

# Agent Shapes: From Long-Horizon to Open-Ended

Yacine Mahdid presents a research-oriented literature review of "agent shapes"—structural patterns that modify the standard agent loop (context fed to a model, tool calls, results, all inside a wrapper) to address its core limitations. He identifies three main problems with the basic loop: context grows too long and raw LLM performance degrades notably after roughly 800,000 tokens; long-running tasks produce meaningless results and wasted tokens even in reliable shells; and most shells remain static, requiring manual edits to incorporate lessons learned. His proposed direction is a "cycle around a cycle"—an outer loop surrounding the inner agent loop.

The first shape is compression, which every system performs in some form but with differing approaches—either user-configured or model-guided, the latter leveraging training biases. Done well, compression yields performance gains (he cites costs 27% lower in one example), and NVIDIA's observation that quality compression can substitute for very long contexts. He also references trained compression, such as DataBricks' knowledge-agent work where compression is part of training on long-horizon planning tasks, letting the model keep working past its golden window.

The second shape discussed is context externalization, which he frames as an important development because high-quality long context was previously reserved for a select few. He notes the eight shapes are not an exhaustive review—cut down from about 100 slides—and that they are interconnected, making them hard to fully untangle. The talk also promises three example projects outside typical programming-agent setups, including a manufacturing-world configuration, plus his outlook for 2027.

- The standard agent loop has three limits: context overflow (performance degrades after ~800k tokens), wasted tokens on long tasks, and static shells needing manual updates
- Compression is a universal agent shape; effective compression can reduce costs (e.g., 27% lower) and substitute for very long contexts
- Compression can be trained into the model (e.g., DataBricks knowledge agents) so it continues working beyond its golden context window
- Context externalization is highlighted as a major 2026-era development in agent design
- The future direction is an outer loop around the inner agent loop—a 'cycle around a cycle'