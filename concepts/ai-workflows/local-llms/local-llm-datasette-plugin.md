---
domain: ai-workflows
subdomain: local-llms
concept: local-llm-datasette-plugin
title: Running Local LLMs like Qwen Inside Datasette to Analyze Data and Build Custom Apps
sources:
  - title: "Running local LLMs like Qwen inside Datasette to analyze data and build custom apps (Advent Day 9)"
    url: "https://simonwillison.net/2026/Dec/9/running-local-llms/"
    author: "Simon Willison"
    date: "2026-12-09"
---

# Running Local LLMs like Qwen Inside Datasette to Analyze Data and Build Custom Apps

Simon Willison demonstrates a new Datasette plugin that runs local LLMs via a bundled `llama-server` subprocess, letting users explore data, ask questions, and build custom dashboards entirely offline. The demo runs both Qwen 3.5 4B (2.7 GB) and Qwen 4 35B-A3B (58.8 GB) against a Datasette instance.

The setup uses `uvx` to launch Datasette with the `datasette-apps`, `datasette-llama-server-mac`, and `datasette-agent` plugins, plus the bundled copy of `llama-server`. The example command opens `content.db` with root access and an internal database.

Because the models are local, all functionality works offline once the models are installed. The demo database can be fetched from datasette.io/content.db.

- Local LLMs (Qwen 3.5 4B and Qwen 4 35B-A3B) can run inside Datasette via a bundled `llama-server` subprocess.
- The stack combines `datasette-apps`, `datasette-llama-server-mac`, and `datasette-agent` plugins, launched with `uvx`.
- Everything runs offline once the models are installed locally.
- The demo uses the `content.db` database available from datasette.io.