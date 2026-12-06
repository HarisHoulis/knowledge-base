---
domain: ai-workflows
subdomain: datasette-plugins
concept: datasette-llm-subcommand
title: datasette-llm 0.2a0 Adds a `datasette llm` Sub-command
sources:
  - title: "datasette-llm 0.2a0"
    url: "https://simonwillison.net/2026/Dec/5/datasette-llm/"
    author: "Simon Willison"
    date: "2026-12-05"
---

# datasette-llm 0.2a0 Adds a `datasette llm` Sub-command

datasette-llm 0.2a0 introduces a `datasette llm` sub-command that exposes all standard LLM CLI commands through Datasette itself. This matters because installing Datasette Agent always pulls in `datasette-llm`, which in turn pulls in LLM, but LLM may not be on the user's `$PATH` when Datasette was installed via Homebrew or `uv tool install datasette` plus the plugin.

With the new sub-command, users can configure an API key directly, for example `datasette llm keys set openai`, instead of needing to invoke LLM separately. The change removes the PATH friction that previously forced users to call LLM directly.

- datasette-llm 0.2a0 adds a `datasette llm` sub-command exposing all standard LLM commands
- API keys can now be set via `datasette llm keys set openai`
- Previously LLM had to be invoked directly, but it wasn't on `$PATH` for Homebrew or `uv tool install` setups
- Datasette Agent always installs datasette-llm, which pulls in LLM