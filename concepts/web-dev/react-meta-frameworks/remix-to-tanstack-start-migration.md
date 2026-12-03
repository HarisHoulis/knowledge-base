---
domain: web-dev
subdomain: react-meta-frameworks
concept: remix-to-tanstack-start-migration
title: Migrating from Remix to TanStack Start
sources:
  - title: "I Migrated From Remix to TanStack Start"
    url: "https://www.youtube.com/watch?v=ouYp-wz0K0w"
    author: "Kent C. Dodds"
    date: "2026-12-03"
---

# Migrating from Remix to TanStack Start

Kent C. Dodds recounts migrating his application from Remix v3 to TanStack Start after repeated router bugs. Remix v3 ships without a client router, recommending the platform navigation API instead, so Dodds ended up maintaining his own client router that grew to 19 files and roughly 1,200 lines in a single file. Issues included caching community pages inside the shell, endless cycles of updating route loading handlers (caught by Sentry), document title metadata not syncing during navigation, flashing loading states on route changes, and broken forward/backward history transitions. These fixes touched about 38 router-related PRs.

- Remix v3 has no built-in client router, pushing teams to the platform navigation API or a custom router
- Dodds' hand-rolled client router grew to 19 files and ~1,200 lines, requiring ~38 router-related PRs
- Tanner Linsley first tried wiring TanStack Router into Remix, then proposed migrating to TanStack Start
- The migration was large: 394 commits, 2,288 changed files, over 193,000 changed lines
- A signed cookie let the worker switch between the TanStack Start and Remix apps for safe rollout