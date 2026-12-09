---
domain: ai-workflows
subdomain: agent-harnesses
concept: agent-harness-design
title: Build Your Own Agent Harness with Eve and Vercel
sources:
  - title: "Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel"
    url: "https://www.youtube.com/watch?v=8ySD9XA19_Y"
    author: "AI Engineer"
    date: "2026-12-08"
---

# Build Your Own Agent Harness with Eve and Vercel

Owen Kephart, an engineer on Eve at Vercel, describes how Vercel centralized its sprawling internal agent efforts into a single framework. After a "Cambrian explosion of agents" where employees built local automations to avoid organizational blockers, Vercel decided it was pointless for everyone to solve the same problems and built Eve as a shared framework, releasing a public beta in June and an RC 1.0 around Halloween, with the official 1.0 release expected that week.

- Vercel centralized fragmented internal agent projects into one framework (Eve) rather than letting teams duplicate effort.
- Eve's company agent is treated as critical infrastructure, used for data analysis, coding, policy Q&A, incident response, and customer research.
- At its core an agent is just a while loop over instructions, tools, and on-demand skills that calls a model and may trigger tools.
- Eve targets use cases like software factories, in-app agents, agents-as-a-service, and personal agents where users want code control.