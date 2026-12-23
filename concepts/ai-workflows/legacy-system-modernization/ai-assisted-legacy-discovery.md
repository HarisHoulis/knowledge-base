---
domain: ai-workflows
subdomain: legacy-system-modernization
concept: ai-assisted-legacy-discovery
title: AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz
sources:
  - title: "AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz"
    url: "https://www.infoq.com/articles/ai-legacy-system-discovery-ofbiz/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Ashok Patidar, David Gagne, Joshua Hoke, Leela Kumili"
    date: "2026-12-22"
---

# AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz

This InfoQ article by Ashok Patidar, David Gagne, Joshua Hoke, and Leela Kumili presents an Apache OFBiz case study on using AI agents to accelerate the discovery phase of legacy modernization. The central claim is that modernization starts with discovery, and AI agents can speed that work up without replacing human judgment.

The approach begins by anchoring scope to business goals rather than to the codebase itself. Rather than having agents read code directly, the authors have agents write repeatable scanners, which makes the discovery process reproducible. This scanning surfaces hidden coupling that is easy to miss, including ECA (event-condition-action) relationships and shared-data coupling between components.

The article then describes extracting a first capability safely, using parallel runs and simple rollbacks to limit risk. Throughout, the emphasis is on pairing agent-generated artifacts with human oversight rather than treating AI output as authoritative.

- Anchor discovery scope to business goals before examining the codebase
- Have AI agents write repeatable scanners instead of reading code directly
- Use scanning to uncover hidden ECA and shared-data coupling
- Extract a first capability safely via parallel runs and simple rollbacks
- AI accelerates discovery but does not replace human judgment