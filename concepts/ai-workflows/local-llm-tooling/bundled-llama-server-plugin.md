---
domain: ai-workflows
subdomain: local-llm-tooling
concept: bundled-llama-server-plugin
title: datasette-llama-server-mac: Bundling llama-server for One-Command Local LLM Demos
sources:
  - title: "datasette-llama-server-mac 1.1.1a0"
    url: "https://simonwillison.net/2026/Dec/9/datasette-llama-server-mac/"
    author: "Simon Willison"
    date: "2026-12-09"
---

# datasette-llama-server-mac: Bundling llama-server for One-Command Local LLM Demos

datasette-llama-server-mac is a Datasette plugin that bundles a compiled macOS binary of `llama-server` from llama.cpp, letting a single `uvx` command spin up Datasette, Datasette Agent, and a local LLM server together. The author built it primarily to make a clean one-liner possible for a demo video on running local LLMs.

The invocation uses `uvx` with `--with` flags to pull in `datasette-llama-server-mac`, `datasette-apps`, and `datasette-agent`, then launches `datasette --root --internal internal.db`. On a Mac this brings up a Datasette server that runs the bundled `llama-server` binary and provides a UI for installing and running local models.

The plugin is described as a "cheeky little" convenience wrapper rather than a general-purpose tool, aimed at lowering the setup friction for local model experimentation on macOS.

- Bundles the latest compiled macOS `llama-server` binary from llama.cpp inside a Datasette plugin
- Enables a single `uvx --with ...` command to start Datasette + Datasette Agent + llama-server
- Provides a UI for installing and running local models
- Built to support a demo video on running local LLMs