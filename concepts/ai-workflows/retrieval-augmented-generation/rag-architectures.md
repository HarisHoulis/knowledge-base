---
domain: ai-workflows
subdomain: retrieval-augmented-generation
concept: rag-architectures
title: Classic RAG, GraphRAG & Agentic RAG
sources:
  - title: "EP235: Classic RAG, GraphRAG & Agentic RAG"
    url: "https://blog.bytebytego.com/p/ep235-classic-rag-graphrag-and-agentic"
    author: "ByteByteGo"
    date: "2026-12-05"
---

# Classic RAG, GraphRAG & Agentic RAG

This ByteByteGo refresher compares three retrieval-augmented generation architectures. Classic RAG chunks documents into embeddings stored in a vector index; on a user question, the system retrieves relevant information, injects it into the prompt, and the LLM generates an answer from that context. GraphRAG instead organizes knowledge as entities (nodes) and relationships (edges) in a graph database; a graph retriever finds relevant nodes, relationships, or subgraphs, converts that evidence into LLM-usable context, and the model answers from it. Agentic RAG replaces single-shot retrieval with an agent loop: the agent selects tools for the task, collects results, checks whether they are sufficient, and repeats retrieval with an updated search until it has enough evidence to answer.

The piece also frames agentic AI generally as goal-driven rather than prompt-driven: an agent receives a goal, gathers context from APIs, databases, or sensors, drafts a plan splitting the goal into tasks, acts through tools, collects results, evaluates them for errors and gaps, updates the plan, and exits the loop on completion—escalating to a human when blocked by missing permissions, data issues, or approvals.

A related section on agent memory distinguishes short-term memory (the context window holding system prompt, conversation history, tool outputs, and retrieved content for a single call, which resets afterward) from long-term memory (external storage persisting across sessions as episodic, semantic, and procedural memory). LTM is retrieved and injected into the context window via RAG at the start of a call, and key information is written back after a session ends; LTM feeds the context window rather than replacing it.

The author's own takeaway is pragmatic: classic RAG is usually enough to start, and the extra complexity of Agentic RAG pays off when tasks need several rounds of checking, while GraphRAG makes sense when recurring questions depend on relationships between entities.

- Classic RAG retrieves once from a vector index and injects the result into the prompt; GraphRAG retrieves nodes, relationships, or subgraphs from a graph database; Agentic RAG loops—fetching, evaluating sufficiency, and re-searching until it has enough evidence.
- Agentic AI is goal-driven: gather context, draft a plan, act via tools, collect results, evaluate, update the plan, and escalate to a human on blockers.
- Short-term memory is the per-call context window that resets after each call; long-term memory is external storage (episodic, semantic, procedural) retrieved into the window via RAG and written back after sessions.
- Start with classic RAG; add Agentic RAG when tasks need multiple rounds of checking, and GraphRAG when recurring questions hinge on entity relationships.