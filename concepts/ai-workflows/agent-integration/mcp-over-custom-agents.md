---
domain: ai-workflows
subdomain: agent-integration
concept: mcp-over-custom-agents
title: Nobody Wants to Use Your Agent (And What to Build Instead)
sources:
  - title: "Nobody Wants to Use Your Agent (And What to Build Instead)"
    url: "https://www.youtube.com/watch?v=1ujzgceXeWs"
    author: "Kent C. Dodds"
    date: "2026-12-08"
---

# Nobody Wants to Use Your Agent (And What to Build Instead)

Kent C. Dodds argues that users don't want to adopt a separate agent for every product; they want their own agent—the one that already holds their context—to be able to use your product. He illustrates this with a "meat proxy" scenario: a team member pastes a document into their own agent, gets answers, and manually copies them back, because the AI embedded in the document only sees that page and lacks the surrounding context the user's agent already has. Building yet another chatbot wrapper for your site, he contends, ignores this reality.

His proposed alternative is to expose your service through MCP (Model Context Protocol), which he frames as the emerging standard for agents to communicate with services. Rather than building a competing agent, make your data and actions available so the user's agent can operate on them. He cites others who shipped CLIs and MCP servers instead of agents, or built skills rather than standalone apps, on the reasoning that people already keep Claude or Codex open all day and don't want to open another tool.

Dodds pushes back on the idea that the interface disappears entirely. He sees continued value in interfaces for interactions that are hard to convey through text, pointing to MCP applications and Web MCP for high-interactivity needs like drawing 3D images, and to human-agent collaboration. But he argues many SaaS products aren't valuable from an interface perspective when an agent can manage the settings and data for the user.

He also disputes the objection that agent preference is merely an artifact of subsidies. Even if subsidies vanish, he argues that everyone building their own agents makes the model more expensive, since context can't be shared or cached across separate agents. He acknowledges specialized frameworks can outperform universal ones for narrow tasks like answering support emails, but maintains that the general direction is toward making your product usable by the user's agent rather than competing with it.

- Users want their own context-rich agent to use your product, not to adopt a separate agent you built.
- Expose your service via MCP so the user's agent can act on your data and actions instead of building another chatbot wrapper.
- Interfaces don't vanish—they remain valuable for high-interactivity and human-agent collaboration cases.
- Per-product agents fragment context and defeat caching, making the overall model more expensive than a shared agent.