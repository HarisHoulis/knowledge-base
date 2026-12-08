---
domain: ai-workflows
subdomain: llm-tooling
concept: llm-model-permissions
title: datasette-llm 0.3a0 Adds Model Management Permissions
sources:
  - title: "datasette-llm 0.3a0"
    url: "https://simonwillison.net/2026/Dec/7/datasette-llm-2/"
    author: "Simon Willison"
    date: "2026-12-07"
---

# datasette-llm 0.3a0 Adds Model Management Permissions

datasette-llm 0.3a0 introduces a new `manage-llm-models` permission that lets authorized users configure LLM behavior through a web UI at `/-/llm`. Users with this permission can select the default model for each purpose and specify which models are allowed or blocked.

Configuration set in `datasette.yaml` takes priority over changes made through the UI, and UI changes are persisted in Datasette's internal database. The management page also displays a history of who changed what, providing an audit trail for model configuration.

The feature is demonstrated in the author's advent calendar video at the 4m26s mark.

- New `manage-llm-models` permission gates model configuration in the UI
- Users can set per-purpose default models and allow/block lists at `/-/llm`
- `datasette.yaml` settings override UI changes
- UI changes are stored in Datasette's internal database with a change history