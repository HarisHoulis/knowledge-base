---
domain: ai-workflows
subdomain: ai-assisted-software-development
concept: secure-software-factory
title: Building a Safe Software Factory
sources:
  - title: "Building a Safe Software Factory — Andrew Finch, Sonar"
    url: "https://www.youtube.com/watch?v=c3Zw3I_aowU"
    author: "AI Engineer"
    date: "2026-12-10"
---

# Building a Safe Software Factory

Andrew Finch, a lead software engineer at Sonar working on AI-powered code review, describes how the software development lifecycle is being transformed by AI agents. The classic cycle — input (specs, tickets), planning, coding, PR/CI validation, deployment, and user feedback — is now automated at nearly every step, from monitoring and deployment to incident triage and scheduling. Because coding agents have automated the coding bottleneck, the bottleneck has shifted to verification, prompting Sonar's CEO's observation that there is "a lot of code, but little confidence."

Sonar's answer is multi-layered protection: adding more verification cycles throughout development. Finch highlights four cycles: PR checks, post-deployment verification, maintenance, and a special knowledge cycle. The PR verification cycle is emphasized as the cheapest place to catch problems, since detecting issues before merging is far less costly than after.

Beyond standard tests and AI code review, Finch proposes expanding PR checks to include static analysis, functional validation against the originating ticket, team coding-style compliance, knowledge-base lookups from internal docs and past incidents, cross-repository analysis, cross-PR conflict analysis, security audits for vulnerabilities and secrets, end-to-end browser testing, and risk assessment that computes an impact radius (low/medium/high). These signals feed a "merge gateway" that decides whether a PR can merge, and teams should gate on specific data (review results, vulnerabilities, risk level) rather than merely on tests passing. Teams that capture this data in the PR itself can delegate more trust to automation.

- AI agents have automated coding, shifting the bottleneck to verification and confidence in output quality.
- Sonar proposes four verification cycles: PR checks, post-deployment verification, maintenance, and knowledge.
- PR-stage checks are cheapest and can be expanded beyond tests to functional validation, cross-repo and cross-PR analysis, security audits, E2E testing, and risk scoring.
- A data-driven "merge gateway" should gate merges on concrete signals (review results, vulnerabilities, risk level), not just passing tests.
- Capturing verification data in the PR enables teams to delegate more trust to automation.