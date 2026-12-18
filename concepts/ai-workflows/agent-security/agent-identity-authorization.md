---
domain: ai-workflows
subdomain: agent-security
concept: agent-identity-authorization
title: When Software Becomes a User: Identity and Authorization for Agents in Production
sources:
  - title: "QCon AI NY 2026 - When Software Becomes a User: Identity and Authorization for Agents in Production"
    url: "https://www.infoq.com/news/2026/12/agent-identity-authorization/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Andrew Hoblitzell"
    date: "2026-12-18"
---

# When Software Becomes a User: Identity and Authorization for Agents in Production

At QCon AI New York 2026, Nancy Wang, who leads Cyber Products at OpenAI, opened the conference with a keynote arguing that authorization, not authentication, is the hard problem for agents in production (InfoQ, Andrew Hoblitzell, Dec 2026).

The talk centered on three mechanisms for governing agent permissions. First, task-scoped grants that narrow as they are delegated, so an agent's authority shrinks as work passes down a chain. Second, revocation that services actually check, rather than revocation that exists only on paper. Third, verified loops in which an agent earns each permission with evidence.

Together these points frame agent identity as an ongoing authorization problem: the challenge is not proving who an agent is, but controlling and continuously re-justifying what it is allowed to do.

- Authorization, not authentication, is the hard problem for agents in production
- Task-scoped grants should narrow as they are delegated
- Revocation must be enforced by services that actually check it
- Agents can earn permissions through verified loops backed by evidence