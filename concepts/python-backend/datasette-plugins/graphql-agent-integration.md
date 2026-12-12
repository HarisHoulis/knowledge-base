---
domain: python-backend
subdomain: datasette-plugins
concept: graphql-agent-integration
title: datasette-graphql 3.2a0: Optional Datasette Agent Integration
sources:
  - title: "datasette-graphql 3.2a0"
    url: "https://simonwillison.net/2026/Dec/11/datasette-graphql/"
    author: "Simon Willison"
    date: "2026-12-11"
---

# datasette-graphql 3.2a0: Optional Datasette Agent Integration

datasette-graphql 3.2a0 is an alpha release of the Datasette plugin that adds GraphQL support. The headline change is optional integration with Datasette Agent: when both plugins are installed together, the agent gains tools to help compose and test GraphQL queries (PR #110).

The feature is demonstrated in the author's latest advent video on adding GraphQL support to Datasette. The integration is opt-in, only activating when datasette-graphql is installed alongside Datasette Agent.

- datasette-graphql 3.2a0 adds optional integration with Datasette Agent
- Installing both plugins gives the agent tools to compose and test GraphQL queries
- The change landed via PR #110 and is demonstrated in an advent video