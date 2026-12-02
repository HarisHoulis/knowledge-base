---
domain: system-design
subdomain: marketplace-architecture
concept: modular-ads-marketplace
title: Uber Redesigns Ads Marketplace with Modular Architecture and Isolated Fleets
sources:
  - title: "Uber Redesigns Ads Marketplace with Modular Architecture and Isolated Fleets"
    url: "https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/"
    author: "Leela Kumili"
    date: "2026-12-02"
---

# Uber Redesigns Ads Marketplace with Modular Architecture and Isolated Fleets

Uber redesigned its ads marketplace to support multiple ad formats, supply sources, and buying models across Eats, Rider, and offsite channels (Kumili, InfoQ). The new architecture separates supply, orchestration, and demand providers into distinct layers, so the core marketplace no longer needs to know product-specific context.

To keep product context out of the core, the design relies on AdSpec and request extensions. This lets new formats and buying models plug in without changing the central marketplace logic.

Uber also added provider failure isolation and separate production fleets, so a failing provider cannot cascade into the rest of the system. The separate fleets still share a single codebase, balancing isolation with maintainability.

- Separates supply, orchestration, and demand providers into distinct architectural layers
- Uses AdSpec and request extensions to keep product context out of the core marketplace
- Adds provider failure isolation to prevent cascading failures
- Runs separate production fleets while retaining a shared codebase