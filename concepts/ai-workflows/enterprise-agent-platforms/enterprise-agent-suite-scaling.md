---
domain: ai-workflows
subdomain: enterprise-agent-platforms
concept: enterprise-agent-suite-scaling
title: Scaling Enterprise AI: Platform Challenges Beyond MCP
sources:
  - title: "Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix"
    url: "https://www.youtube.com/watch?v=CPFzXqnxIfk"
    author: "AI Engineer"
    date: "2026-11-30"
---

# Scaling Enterprise AI: Platform Challenges Beyond MCP

Utkarsh Shrivastava (Netflix) describes deploying an internal agent suite to over 10,000 employees, arguing that the hard problems lie beneath the AI tool choice itself. Using an iceberg analogy, he notes the tool is just the tip; what matters is the layer below—agent tools, corporate skills, MCP, and human-in-the-loop—and that the technology landscape changes so fast that a chosen tool is outdated by the time a contract is signed. The real investment should go into corporate skills and MCP rather than the agent harness, which is replaceable.

The talk frames the shift from pre-AI enterprise systems (databases, backends, UIs, department-specific workflows) to an agentic suite that unifies data across teams through a single interface, lowering the cost of combining workflows. But this connectivity creates ambiguity: every connector or tool added is another way for an agent to make the wrong choice.

A concrete example illustrates the risk: during Netflix's May 19 live MMA event, a user asked how many people watched the fight and got 12.4 million from an analytics connector; weeks later another user got almost 12 million from a newly added transactional connector. Both were correct—a classic OLAP vs. OLTP distinction—showing that more connectors can yield conflicting-but-valid answers.

The talk also covers three criteria for deciding platform versus domain ownership, and closes with three actions teams can take next week.

- The AI tool is the tip of the iceberg; corporate skills, MCP, and human-in-the-loop are where effort should go, since the agent harness is replaceable.
- Deploying an agent suite to 10,000+ employees surfaces challenges very different from small-scale builds.
- Unifying data across teams via a single agentic interface speeds up workflows but adds ambiguity—each connector is another way for an agent to choose wrong.
- Conflicting answers from different connectors (analytics vs. transactional) can both be correct, reflecting OLAP vs. OLTP semantics.
- Ownership between platform and domain teams should be decided by three explicit criteria.