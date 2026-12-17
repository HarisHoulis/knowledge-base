---
domain: ai-workflows
subdomain: coding-agents
concept: agent-applications
title: Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS
sources:
  - title: "Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS"
    url: "https://www.youtube.com/watch?v=5jxA7FRxFso"
    author: "AI Engineer"
    date: "2026-12-16"
---

# Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS

Arundeep Nagaraj and Dan Kiuna of AWS's Kiro Customer Success team present a workshop on building a first Kiro Crew application. Kiro Crew is described as "all your AI agents in one place" — chat sessions, agents, memory, skills, timers, and approvals in a single app — released as open source in August with roughly 5,000 GitHub stars. It originated internally at Amazon, where a group of engineers built a Kiro Crew shell on top of Kiro CLI, the terminal agent, and AWS decided to release it externally rather than "waste any time."

The core argument is that chat is not the right interface for all work. When agents are constantly working through hundreds of tasks, users are reduced to repeatedly asking whether work is done; list views suit long task lists, queues suit ticket queues, boards suit multi-stage work, and pipelines suit sequential steps. Kiro Crew calls these tailored interfaces "applications," and ships several out of the box, including a chat app, a task manager, and a board-style "backlog factory" that shows tasks moving between stages, becoming ready to merge, and requesting attention.

An application extends the agent plugin concept: a plugin is skills plus MCP servers packaged for agents, while an application adds cron jobs, memory, calls to the harness API, and an interface package that renders the app. The analogy offered is that Kiro Crew is the operating system, applications are the apps, and the app store is how you discover them. The workshop's goal is for attendees to leave having built an agent-based software factory that triages incoming GitHub issues and turns them into fully tested, production-ready fixes — motivated by the team's own repository receiving about 195 requests per day, which no individual or team could handle manually. Bugs are reproduced, fixed, and merged via PR, while feature requests go through a triage process to decide prioritization.

- Kiro Crew bundles agents, chat sessions, memory, skills, timers, and approvals into one open-source app built on Kiro CLI
- Chat is not a universal agent interface; lists, queues, boards, and pipelines fit different kinds of work, and Kiro Crew calls these tailored interfaces "applications"
- An application goes beyond a plugin (skills + MCP servers) by adding cron jobs, memory, harness API calls, and an interface package
- The lab builds an agent-based software factory that triages GitHub issues into tested, production-ready fixes, motivated by ~195 daily requests on the team's own repo