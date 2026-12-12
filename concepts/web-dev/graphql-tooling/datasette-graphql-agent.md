---
domain: web-dev
subdomain: graphql-tooling
concept: datasette-graphql-agent
title: Adding GraphQL support to Datasette, and assembling queries with Datasette Agent
sources:
  - title: "Adding GraphQL support to Datasette, and assembling queries with Datasette Agent (Advent Day 11)"
    url: "https://simonwillison.net/2026/Dec/11/adding-graphql-support-to-datasette/"
    author: "Simon Willison"
    date: "2026-12-11"
---

# Adding GraphQL support to Datasette, and assembling queries with Datasette Agent

The latest release of the datasette-graphql plugin (3.2a0) adds support for Datasette Agent, enabling AI assistance when constructing GraphQL queries against Datasette. The post accompanies a video demonstrating datasette-graphql and Datasette Agent working together. In the demo, the new GPT-6.3 Astra model devises a creative workaround for mistakenly denormalized pelican data.

- datasette-graphql 3.2a0 adds Datasette Agent integration for AI-assisted GraphQL query construction
- The feature is demonstrated in a video showing the plugin and agent in action
- The model handled a denormalized-data mistake with a creative workaround