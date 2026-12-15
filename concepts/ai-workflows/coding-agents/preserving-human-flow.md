---
domain: ai-workflows
subdomain: coding-agents
concept: preserving-human-flow
title: Human Need: Flow
sources:
  - title: "Human Need: Flow"
    url: "https://newsletter.kentbeck.com/p/human-need-flow"
    author: "Kent Beck"
    date: "2026-12-08"
---

# Human Need: Flow

Kent Beck argues that AI coding tools ("the genie") are trending toward longer autonomous turns, but that this sacrifices the flow state that made programming satisfying and productive. He frames attention as coming in quanta: 0.1 seconds feels instantaneous, 1 second keeps you on task, 10 seconds makes it easy to lose your train of thought, and 1 minute leads to doom scrolling. The "Dark Factory" model—coding that only requires human attention when things go wrong—runs directly against this, yet Beck notes people complaining about losing the flow of "coding with meat fingers" or the shared flow of pair programming.

Rather than accept flow's loss as the price of AI, Beck proposes designing the genie to cherish human attention, and offers metrics that should improve as a consequence (not as targets): shorter turn lengths, more time spent waiting for human decisions (with room for speculative execution), lower variance in turn length rather than just better averages, and higher question quality—measured by the percentage of genie questions the human is satisfied it asked. He explicitly invokes Goodhart's law, urging teams to track baselines and make fundamental progress rather than gaming numbers.

His practical steps are awareness and experimentation: reflect on when you were recently in flow and what prerequisites enabled it, collect stats on your genie usage, and try simple prompts like "Never take a turn longer than X. If you exceed X, stop, discard any partial work, and ask me for help." More thorough experiments involve building your own genie with these metrics baked in. He also recommends separating idea generation from evaluation—letting ideas form fully before critiquing them—and turning objections into goals via "Can't Because": "Short turns won't work because the genie can't slice tasks that fine" becomes "When the genie can slice tasks finer, then we can have shorter turns."

- Attention operates in quanta: 1-second turns sustain focus, 10 seconds risk losing the thread, 1 minute invites doom scrolling.
- Measure turn length, time waiting for humans, turn-length variance, and question quality—but treat them as consequences of cherishing attention, not targets (Goodhart's law).
- A simple experiment: instruct the genie to never exceed X seconds per turn, discarding partial work and asking for help instead.
- Separate idea generation from evaluation, and convert objections into goals using the "Can't Because" pattern.