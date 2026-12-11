---
domain: system-design
subdomain: architecture-as-code
concept: architecture-as-code
title: Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM
sources:
  - title: "Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM"
    url: "https://www.infoq.com/articles/architecture-as-code-finos-calm/"
    author: "Akshar Prabhu Desai"
    date: "2026-12-11"
---

# Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM

FINOS CALM proposes representing software architecture as versioned JSON rather than hand-drawn diagrams that quickly go stale. The architecture model is validated by JSON Schema and Spectral rules, making structural and organizational constraints machine-checkable rather than relying on human review of static images.

The key motivation is the agentic AI era: because the architecture is machine-readable and validated, AI coding agents can check proposed changes against organizational patterns and controls. This turns architecture from documentation into an enforceable, versioned artifact that participates in the development workflow.

Adoption is not frictionless. The article notes current limitations including the effort required to author schemas, experimental tooling, and unresolved conventions for cross-repository references.

- Model architecture as versioned JSON validated by JSON Schema and Spectral rules instead of stale hand-drawn diagrams.
- Machine-readable architecture lets AI coding agents verify changes against organizational patterns and controls.
- Open challenges include schema authoring effort, experimental tooling, and cross-repository reference conventions.