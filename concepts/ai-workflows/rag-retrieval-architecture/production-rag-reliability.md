---
domain: ai-workflows
subdomain: rag-retrieval-architecture
concept: production-rag-reliability
title: Reliable Retrieval for Production AI Systems
sources:
  - title: "Presentation: Reliable Retrieval for Production AI Systems"
    url: "https://www.infoq.com/presentations/production-rag-retrieval-architecture-evals/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Lan Chu"
    date: "2026-12-16"
---

# Reliable Retrieval for Production AI Systems

Lan Chu's InfoQ presentation covers how to move enterprise RAG systems past prototype stage into reliable production deployments, drawing on real-world work at Rabobank. A central theme is the ingestion pipeline: naive OCR is replaced with agentic multimodal parsing so that documents are interpreted rather than just text-extracted, improving the quality of what retrieval can later surface.

Chu also addresses staleness, arguing that non-textual temporal signals must be encoded into the index so retrieval does not return outdated information. Quality is validated through bootstrap statistical evaluations rather than ad-hoc spot checks, and continuous observability is established so the system can be monitored and defended under strict banking governance requirements.

Together these practices frame RAG reliability as an end-to-end engineering problem spanning parsing, temporal metadata, statistical evaluation, and ongoing observability, not just model or prompt selection.

- Replace naive OCR with agentic multimodal parsing to improve ingestion quality
- Encode non-textual temporal signals in the index to prevent retrieval of outdated content
- Use bootstrap statistical evals to validate retrieval quality
- Build continuous observability to satisfy strict banking governance