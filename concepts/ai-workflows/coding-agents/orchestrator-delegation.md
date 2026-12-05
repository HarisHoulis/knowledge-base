---
domain: ai-workflows
subdomain: coding-agents
concept: orchestrator-delegation
title: Stop Prompting, Start Delegating: Factory's Work Streams and Orchestrator Model
sources:
  - title: "Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory"
    url: "https://www.youtube.com/watch?v=OU0iA4Xo3Xw"
    author: "AI Engineer"
    date: "2026-12-04"
---

# Stop Prompting, Start Delegating: Factory's Work Streams and Orchestrator Model

Ross Cefalu of Factory presents Work Streams, an evolution of Factory's earlier long-running agent product Missions, aimed at enterprise software development. The core idea is that most work is not a one-time task submitted to an agent; instead, the developer sets direction and lets an agent organize the process, delegate tasks, decide when to spawn sub-agents, and break down PRs. As models grow more capable, this coordination becomes an implementation detail that should be abstracted away from the end developer.

The human developer is not removed from the loop; their role shifts to managing Work Streams, providing guidance, and creating the foundation. Rather than deciding task ordering themselves, they communicate with an orchestrator that acts like a very intelligent engineering manager who delegates work to a team of agents. The orchestrator handles agent queries by default, but developers can step into "founder mode" to work directly with individual agents when they want more involvement.

Factory targets a handful of main scenarios with customizable workflows, with internal use as a primary development partner being the most common. Cefalu describes using a dedicated thread for bug fixing, where an orchestrator holds context about his preferences and priorities, letting him delegate many bugs at once—shifting the bottleneck to handling the resulting volume of PRs. A shared file system gives agents, humans, and the orchestrator a common understanding of the task, and workflows support built-in automation, such as instructing the orchestrator to scan the codebase daily for vulnerabilities.

- Work Streams evolve Factory's Missions product toward long-running, autonomous agent workflows for the full SDLC
- The orchestrator acts as an engineering manager that delegates tasks and decides sub-agent usage, abstracting coordination away from developers
- Humans still manage streams and set direction, with an optional "founder mode" for diving into individual agents
- A shared file system aligns agents, humans, and the orchestrator on task understanding
- Workflows support recurring automation, e.g. daily vulnerability scans of the codebase