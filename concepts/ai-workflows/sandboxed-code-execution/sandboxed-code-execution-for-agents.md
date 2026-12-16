---
domain: ai-workflows
subdomain: sandboxed-code-execution
concept: sandboxed-code-execution-for-agents
title: Using Fly Sprites as a sandboxed code execution environment for Datasette Agent
sources:
  - title: "Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)"
    url: "https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/"
    author: "Simon Willison"
    date: "2026-12-15"
---

# Using Fly Sprites as a sandboxed code execution environment for Datasette Agent

Simon Willison has been seeking a way to give Datasette Agent sandboxed code execution, so it can handle tasks like importing arbitrary data and running data cleanup operations that can't be expressed as SQL queries alone. The result is a new plugin, datasette-agent-sandbox-sprites, demonstrated in a video for Advent Day 15.

The plugin is the first backend for a planned general abstraction, datasette-agent-sandbox, which would let Datasette Agent run code in different sandbox providers. This first implementation uses Fly Sprites as the execution environment.

Willison notes that Fly.io has sponsored his work in the past, but says he is independently excited about Sprites and was not compensated for the video, adding that he does not do sponsored content.

- Datasette Agent needed sandboxed code execution for data import and cleanup tasks beyond SQL
- datasette-agent-sandbox-sprites is the first backend for a planned datasette-agent-sandbox abstraction
- Fly Sprites serves as the sandbox provider in this implementation
- The work is demoed in an Advent Day 15 video