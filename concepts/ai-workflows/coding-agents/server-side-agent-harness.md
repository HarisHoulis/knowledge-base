---
domain: ai-workflows
subdomain: coding-agents
concept: server-side-agent-harness
title: Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten
sources:
  - title: "Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten"
    url: "https://www.youtube.com/watch?v=8qaJcrhTraA"
    author: "AI Engineer"
    date: "2026-12-13"
---

# Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten

Francisco Javier Arceo argues that keeping a familiar coding harness does not require surrendering control of inference. He presents the vLLM Agentic API, which connects existing tools to open models while moving conversation state, tool execution, retrieval, and context compaction onto the server. The talk traces requests through both the client and server sides of the agent loop and walks through a live coding fix using Codex against remote inference.

The API is designed around stateful responses and conversations, so persistent state and API contracts live on the server rather than being reconstructed by the client. Server-side tools cover files, retrieval, and file search, while skills, containers, and context management handle longer-running work. Arceo also discusses what survives compaction and how responses and tool calls can be traced end to end.

Looking ahead, he explores two runtimes and cloud agents, then how Kubernetes and disaggregated serving could underpin larger fleets of agents, scaling toward agent swarms while the harness stays in the developer's hands.

- Keeping a coding harness is compatible with owning inference — the vLLM Agentic API links familiar tools to open models.
- Conversation state, tool execution, retrieval, and compaction are handled server-side, with stateful responses and persistent API contracts.
- Server tools include files, retrieval, and file search, alongside skills, containers, and context management.
- Responses and tool calls can be traced, and the talk examines what survives compaction.
- Kubernetes and disaggregated serving are proposed as infrastructure for scaling toward agent swarms.