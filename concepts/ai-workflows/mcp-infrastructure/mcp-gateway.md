---
domain: ai-workflows
subdomain: mcp-infrastructure
concept: mcp-gateway
title: PayPal MCP Gateway Handles 3.6M Tool Calls Across Nearly 200 Servers
sources:
  - title: "PayPal MCP Gateway Handles 3.6M Tool Calls Across Nearly 200 Servers"
    url: "https://www.infoq.com/news/2026/12/paypal-mcp-gateway-tool/"
    author: "Leela Kumili"
    date: "2026-12-09"
---

# PayPal MCP Gateway Handles 3.6M Tool Calls Across Nearly 200 Servers

PayPal has built an enterprise Model Context Protocol (MCP) gateway that connects nearly 200 servers and 3,318 tools, handling 3.6 million tool calls. The gateway centralizes connectivity, identity, authorization, and discovery while preserving caller permissions, so access control stays consistent across the tool ecosystem.

Client integration is simplified through one-click installation, lowering the friction for teams to adopt MCP-based tooling. To keep AI models from being overwhelmed by thousands of tool definitions, the gateway uses semantic search to reduce the set of tool definitions exposed to models at any given time.

The design reflects a pattern of treating MCP infrastructure as a shared platform concern rather than per-server integration work, with identity and authorization handled centrally at the gateway layer.

- PayPal's MCP gateway connects ~200 servers and 3,318 tools, handling 3.6M tool calls
- Centralizes connectivity, identity, authorization, and discovery while preserving caller permissions
- One-click installation simplifies client integration
- Semantic search reduces the tool definitions exposed to AI models