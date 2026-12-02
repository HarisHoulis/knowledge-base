---
domain: ai-workflows
subdomain: mobile-ai-architecture
concept: cost-latency-budgets
title: Cost and Latency Budgets for Mobile AI Features: What Runs On-Device and What You Pay For
sources:
  - title: "Cost and Latency Budgets for Mobile AI Features: What Runs On-Device and What You Pay For"
    url: "https://www.infoq.com/articles/mobile-ai-cost-latency-budgets/"
    author: "Omer Dogan"
    date: "2026-12-02"
---

# Cost and Latency Budgets for Mobile AI Features: What Runs On-Device and What You Pay For

Omer Dogan argues that mobile teams historically treated serving cost as negligible and optimized for engagement, but metered AI inference APIs invert this: serving cost becomes dominant and latency shifts outside the team's control. The remedy is to define budgets before choosing an architecture—a cost limit per interaction and a wait limit per response—so the architecture is selected deliberately rather than dictated by constraints discovered late.

The core decision the budgets inform is what runs on-device versus what is paid for via remote inference. By fixing these limits upfront, teams can evaluate trade-offs between local execution and metered API calls against explicit thresholds instead of after-the-fact cost surprises or latency complaints.

- Serving cost, once a rounding error in mobile, becomes dominant with metered AI inference APIs.
- Latency moves outside the team's control when relying on remote inference.
- Set a cost limit per interaction and a wait limit per response before choosing architecture.
- Predefined budgets let teams choose their architecture rather than have it chosen for them.