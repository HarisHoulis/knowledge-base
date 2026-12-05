---
domain: web-dev
subdomain: graphql-tooling
concept: authenticated-graphql-endpoints
title: datasette-graphql 3.1a0: Authenticated GraphQL Queries and GraphiQL Upgrade
sources:
  - title: "datasette-graphql 3.1a0"
    url: "https://simonwillison.net/2026/Dec/3/datasette-graphql/"
    author: "Simon Willison"
    date: "2026-12-03"
---

# datasette-graphql 3.1a0: Authenticated GraphQL Queries and GraphiQL Upgrade

datasette-graphql 3.1a0 makes GraphQL queries run as the signed-in actor, so they work against instances and tables that require authentication, whether the actor signed in via cookie or API token. The bundled GraphiQL was upgraded from 1.5.1 to 4.1.2, and it now sends queries to the correct endpoint when Datasette runs with a base_url, including in Datasette Lite. The plugin now requires Datasette 1.0a47 or later.

Getting GraphiQL working with Datasette Lite lets the author link to live demos of queries without running a dedicated server, and the README now includes such links. The upgrade stops at GraphiQL 4.1.2 because versions 5 and 6 replace CodeMirror with Monaco, which the author says still lacks a good story for running on mobile phones.

- GraphQL queries now execute as the signed-in actor, supporting cookie and API token authentication
- GraphiQL upgraded from 1.5.1 to 4.1.2 and fixed to target the correct endpoint under base_url, including Datasette Lite
- Requires Datasette 1.0a47 or later
- Held back from GraphiQL 5/6 because Monaco lacks a good mobile story