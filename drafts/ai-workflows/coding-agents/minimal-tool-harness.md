---
domain: ai-workflows
subdomain: coding-agents
concept: minimal-tool-harness
title: Deleting 90% of an Agent Harness: The Single-Bash-Tool Coding Agent
sources:
  - title: "I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind"
    url: "https://www.youtube.com/watch?v=AnUH-wLTizU"
    author: "AI Engineer"
    date: "2026-12-07"
---

# Deleting 90% of an Agent Harness: The Single-Bash-Tool Coding Agent

Philipp Schmid (Google DeepMind) describes an experiment in which he rebuilt his coding agent from scratch and reduced its toolset to a single Bash tool, arguing that most of the elaborate harness scaffolding built in 2025 is now unnecessary overhead. He frames this against how agent harnesses evolved: early 2024-era systems were predefined workflows (planner, search, analyze, generate), followed by agents with many small tools, then coding agents with 10-20 specialized tools plus extensive system-prompt rules telling the model what to do and not do.

The key evidence is a comparison of two paths to the same code change. Path A uses specialized file-system tools (file read, file edit calls), taking roughly 10 moves and about 10x the tokens; Path B uses a single built-in Bash script and accomplishes the same change in two moves. Since the model is trained via post-training with a task, tools, environment, and verifier—without being told which tools to use—it learns to be efficient, making heavy tool scaffolding redundant.

The single-tool agent works like any other agent but exposes only Bash, running in a separate clean subshell, with a description for readability and parameters such as a timeout: if a command exceeds a set number of milliseconds, the tool call terminates and the model receives a local file descriptor to inspect later or check whether the process is still running. This supports long-running jobs (start in foreground, move to background, stream logs from the file system) and lets a CLI agent invoke itself via Bash—covering essentially all agent needs with one tool.

- Modern coding agents can operate with a single Bash tool instead of 10-20 specialized tools plus heavy system-prompt rules.
- Specialized file-system tools took ~10 moves and ~10x the tokens versus two Bash moves for the same change.
- Post-training with a verifier teaches models tool efficiency without prescribing which tools to use.
- A timeout parameter plus file-descriptor handoff enables long-running and background jobs within one Bash tool.
- Schmid rebuilds his agent harness from scratch roughly every six months to shed accumulated overhead.