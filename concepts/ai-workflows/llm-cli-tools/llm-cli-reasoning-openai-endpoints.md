---
domain: ai-workflows
subdomain: llm-cli-tools
concept: llm-cli-reasoning-openai-endpoints
title: LLM CLI: Reasoning Support and OpenAI-Compatible Endpoints
sources:
  - title: "The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)"
    url: "https://simonwillison.net/2026/Dec/7/llm/"
    author: "Simon Willison"
    date: "2026-12-07"
---

# LLM CLI: Reasoning Support and OpenAI-Compatible Endpoints

Simon Willison demonstrates the two biggest features added to his LLM CLI tool in 2026, both shipped in LLM 0.32 in August. The first is reasoning support: LLM now displays reasoning tokens from models as grey text on standard error, and those tokens are logged and exposed through the Python API as well. The second is the `llm openai endpoint` command, which runs prompts against any OpenAI-compatible API endpoint in a single command without prior configuration.

Because the tool can be invoked via `uvx`, users don't even need to install LLM first. The demo runs a prompt against a local `llama-server` instance serving Qwen 4 35B-A3B, asking it to describe a photograph of pelicans, passing the image with `-a` and enabling the Responses API with `--responses`.

The video also covers a feature added to `datasette-llm` the same day: an interface for managing which models are available within LLM and for which purposes.

- LLM 0.32 added reasoning token display (grey text on stderr), logging, and Python API access
- `llm openai endpoint` runs prompts against any OpenAI-compatible API without configuration
- `uvx` allows running LLM without installing it first
- Demo used a local llama-server with Qwen 4 35B-A3B and the `--responses` flag
- datasette-llm gained an interface for managing available models and their purposes