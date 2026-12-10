---
domain: ai-workflows
subdomain: managed-agents
concept: gemini-managed-agents
title: AFK Engineering (Part 2): Gemini Managed Agents
sources:
  - title: "AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind"
    url: "https://www.youtube.com/watch?v=8y9S9nh60zQ"
    author: "AI Engineer"
    date: "2026-12-09"
---

# AFK Engineering (Part 2): Gemini Managed Agents

Philipp Schmid of Google DeepMind's Gemini API team introduces Gemini Managed Agents, a service in the Gemini API that provides remote agents with a managed sandbox, giving developers more control than the Antigravity IDE while still leveraging the Antigravity agent interface. A single API call provisions an environment (e.g., Ubuntu with four virtual processors and 16 GB memory) where the agent can execute batch commands and launch MCP servers, with file-based skills and scripts automatically loaded into the agent binding.

The demo builds a GitHub PR agent: a chat UI from the workshop repository connects to a managed Gemini agent with access to the GitHub MCP server, a specialized PR skill, and system instructions, so the agent can pull the latest pull request from a Google repository and provide feedback. Schmid emphasizes that credentials are the hardest part of integrating external services—local environment variables or OAuth logins don't translate to production, and storing credentials in local files is insecure—so the talk covers the Managed Agents API Credentials feature for building secure remote agents.

The walkthrough follows four steps: sending a request to Gemini Managed Agents, adding skills/system instructions/MCP servers, adding credentials securely, and connecting your own agent to the provided UI. Beyond coding, Schmid notes customers use managed agents for knowledge work and image/document processing where multiple model calls benefit from a computing environment, and a server-side loop lets the model decide when to invoke tools.

- Gemini Managed Agents are remote agents in the Gemini API with a managed sandbox (Ubuntu, 4 vCPUs, 16 GB memory) provisioned via a single API call
- Skills, scripts, and MCP servers are file-based and automatically loaded into the agent binding
- Credentials are the critical challenge for production agents; the Managed Agents API Credentials feature avoids insecure local credential storage
- Use cases extend beyond coding to knowledge work and image/document processing requiring multiple model calls