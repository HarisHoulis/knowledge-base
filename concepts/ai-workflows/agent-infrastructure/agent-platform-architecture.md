---
domain: ai-workflows
subdomain: agent-infrastructure
concept: agent-platform-architecture
title: Inside Microsoft's AI Agent Platform
sources:
  - title: "Inside Microsoft's AI Agent Platform"
    url: "https://blog.bytebytego.com/p/inside-microsofts-ai-agent-platform"
    author: "ByteByteGo"
    date: "2026-12-15"
---

# Inside Microsoft's AI Agent Platform

Microsoft's agent platform runs over a million sandboxes daily and tracks more than 50 million agents on Agent 365, so the engineering problem shifts from building a single agent to operating agents at scale. ByteByteGo interviews four Microsoft leaders across four layers: code execution and isolation, networking and tool access, databases for agent workloads, and observability with continuous improvement. The core argument is that an agent's harness loops through model-driven tool calls with no human review, so at scale you need platform layers that do what a human would do for one agent: contain it, restrict its tools, persist its work, and correct it when it drifts.

The sandbox layer enforces rules at the OS level rather than via prompting, since prompt rules can be bypassed by mistakes or injection hidden in emails and web pages. Microsoft Execution Containers (MXC) in Windows 11 let developers declare allowed folders and hosts and block everything else, offering a range of isolation levels from process containers to experimental micro VMs, with pre-warmed pools to avoid cold starts. Pavan Davuluri notes no single sandbox fits every agent, and that kernel vulnerabilities make isolation an ongoing security commitment — Microsoft now scans Windows code with AI agents and fixed over 1,100 vulnerabilities in October 2026 alone. Model placement is also a cost lever: a router sends routine tasks to local models on builder PCs and complex ones to cloud frontier models, a pattern Pavan calls hybrid intelligence.

For tool access, Agent Grid places a broker outside the sandbox so all outbound calls pass through inspection services where rules are written once and cannot be seen or altered by the agent. Because sandboxes are short-lived and IP addresses get reused, the network identifies callers via workload identity — short-lived signed certificates issued at startup and exchanged before data flows. Legacy .NET and Java systems remain a bottleneck; Azure Catalyst agents assess, plan, and modernize those apps, cutting inventory work from weeks to hours.

Databases must keep Shireesh Thota's "prime directives" — no data loss, no breach, efficient queries — under agent behavior: bursty, high-frequency reads and writes, plus the need to attribute which agent changed what. Reads scale via replicas; writes are harder. The fourth layer, observability and continuous improvement, closes the loop by watching agents, learning from mistakes, and feeding corrections back.

- Enforce agent safety at the OS and network layers, not in system prompts, because models can be tricked or simply err.
- Pick the lightest isolation that covers the risk (process container vs. micro VM) and use pre-warmed pools to hide cold starts.
- Identify agents with short-lived workload identity certificates rather than IP addresses, since sandboxes are ephemeral and addresses get reused.
- Route tasks to the cheapest model likely to succeed — local models for routine work, cloud frontier models for complex work.
- Agent write patterns are bursty and need per-agent attribution, which stresses traditional system-of-record databases.