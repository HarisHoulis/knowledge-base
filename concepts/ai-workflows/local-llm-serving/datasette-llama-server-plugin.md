---
domain: ai-workflows
subdomain: local-llm-serving
concept: datasette-llama-server-plugin
title: datasette-llama-server 0.1a0
sources:
  - title: "datasette-llama-server 0.1a0"
    url: "https://simonwillison.net/2026/Dec/9/datasette-llama-server/"
    author: "Simon Willison"
    date: "2026-12-09"
---

# datasette-llama-server 0.1a0

datasette-llama-server 0.1a0 is a new Datasette plugin that manages a llama-server subprocess from within Datasette. It builds on the llama-server binary from the llama.cpp project, which can serve any GGUF model from Hugging Face with an OpenAI-compatible API (both chat completion and responses variations) and a JavaScript UI (source).

The plugin leverages llama-server's HTTP API endpoints for loading new models and checking server status. Once installed, Datasette gains a page for managing the llama-server subprocess, including selecting which models are loaded and installing new ones from Hugging Face (source).

A full demo of the plugin is available in the latest Datasette Advent calendar video (source).

- llama-server serves any GGUF model from Hugging Face with an OpenAI-compatible API and a JavaScript UI
- The plugin uses llama-server's HTTP endpoints for model loading and status checks
- Datasette gains a page to manage the llama-server subprocess, select models, and install new ones from Hugging Face