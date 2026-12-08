---
domain: system-design
subdomain: cloud-platforms
concept: full-stack-managed-platform
title: AWS Relaunches Amplify as a Full-Stack Platform with Postgres and Agent-Driven Deploys
sources:
  - title: "AWS Relaunches Amplify as a Full-Stack Platform with Postgres and Agent-Driven Deploys"
    url: "https://www.infoq.com/news/2026/12/aws-amplify-relaunch-postgres/"
    author: "Steef-Jan Wiggers"
    date: "2026-12-07"
---

# AWS Relaunches Amplify as a Full-Stack Platform with Postgres and Agent-Driven Deploys

AWS has relaunched Amplify as a single bundled service combining web hosting, managed PostgreSQL, authentication, and a PostgREST-compatible Data API, offered on flat monthly plans rather than usage-based billing (InfoQ, Steef-Jan Wiggers). The platform is explicitly designed for both developers and coding agents, adding per-branch databases, local backend environments, and the ability to roll back to any of the last 50 deployments.

The relaunch positions Amplify as an opinionated full-stack offering rather than a thin hosting layer, bundling the database and auth primitives that teams would otherwise assemble themselves. The PostgREST-compatible Data API exposes Postgres directly through a REST interface, reducing the need for custom backend code.

Practitioners have raised concerns about the pause-at-limit model, where services presumably halt when plan limits are reached, and about vendor lock-in given the tightly integrated stack. These trade-offs are central to evaluating whether the convenience of a bundled platform outweighs flexibility and portability.

- Amplify now bundles hosting, managed PostgreSQL, auth, and a PostgREST-compatible Data API on flat monthly plans
- Designed for coding agents as well as developers, with per-branch databases and local backends
- Supports rollback to any of the last 50 deployments
- Practitioners question the pause-at-limit model and vendor lock-in