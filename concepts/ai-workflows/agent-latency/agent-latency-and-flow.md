---
domain: ai-workflows
subdomain: agent-latency
concept: agent-latency-and-flow
title: What Will You Build When AI Is 10x Faster?
sources:
  - title: "What Will You Build When AI Is 10x Faster? — Natalie Serrino, Gimlet Labs"
    url: "https://www.youtube.com/watch?v=5cLSqc4i3WY"
    author: "AI Engineer"
    date: "2026-12-03"
---

# What Will You Build When AI Is 10x Faster?

Natalie Serrino, co-founder of Gimlet Labs, argues that inference speed is a first-class product concern for AI agents, not just a backend metric. She demonstrates an agent editing a slide via Figma: the result is impressive, but the ~2-minute loop (shown sped up 9x) is long enough that she mentally switches tasks before it finishes, breaking her focus. She frames this as a question of whether current agent speed is 'fast enough' even as output quality rises.

She draws a parallel to the early web era, using SquirrelMail simulated at 2000 modem speeds versus 2026 speeds to show how users adapt to and then demand faster experiences. Major companies like Amazon, Yahoo, Google, and Microsoft found that even ~100ms of latency measurably cost users, clicks, and revenue, and that lost users did not fully return once delays were removed.

Serrino ties this to human perception thresholds: ~100ms feels instantaneous, ~1 second is tolerable, but around 10 seconds people start switching to something else. She notes the median coding-agent response time was 63 seconds as of June, well past that threshold, and that expectations keep rising even though different tasks have different speed requirements.

- Agent latency is a product experience problem, not just an infrastructure metric; slow loops break user flow and focus.
- Web-era evidence shows small latency increases (even ~100ms) measurably reduce engagement and revenue, and lost users don't fully return.
- Human perception thresholds: ~100ms feels instant, ~1s tolerable, ~10s triggers task-switching.
- Median coding-agent response time was 63 seconds as of June, far beyond the point where users disengage.
- Faster inference (e.g., multi-chip inference clouds) unlocks new categories of work rather than just speeding up existing ones.