---
domain: ai-workflows
subdomain: coding-agents
concept: agent-authored-video-scripts
title: shot-scraper video, to help agents make videos of their work
sources:
  - title: "shot-scraper video, to help agents make videos of their work (Datasette Advent Day 13)"
    url: "https://simonwillison.net/2026/Dec/13/shot-scraper-video/"
    author: "Simon Willison"
    date: "2026-12-13"
---

# shot-scraper video, to help agents make videos of their work

Simon Willison introduces a new `shot-scraper video` command that records a video of a website by driving a sequence of actions described in a YAML file. The YAML format is deliberately designed to be easy for coding agents to write, so an agent can produce a demo video of its own work.

Agents are expected to first read the `shot-scraper video --help` output to learn the syntax, then author the YAML action sequence themselves. The post is part of the Datasette Advent series (Day 13) and is accompanied by a YouTube demo.

- `shot-scraper video` records a website video from a YAML sequence of actions
- The YAML format is designed for agents to author, not just humans
- Agents learn the syntax by reading `shot-scraper video --help` output
- Enables coding agents to produce videos demonstrating their own work