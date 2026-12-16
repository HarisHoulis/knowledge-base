---
domain: system-design
subdomain: git-hosting-at-scale
concept: git-repository-scaling
title: Scaling Git for Agents: Inside Cloudflare's 40 Million Repository Architecture
sources:
  - title: "Scaling Git for Agents: Inside Cloudflare's 40 Million Repository Architecture"
    url: "https://www.infoq.com/news/2026/12/cloudflare-git/"
    author: "Matt Foster"
    date: "2026-12-16"
---

# Scaling Git for Agents: Inside Cloudflare's 40 Million Repository Architecture

Cloudflare has detailed the engineering behind Artifacts, its Git hosting service, which scaled to more than 40 million repositories after a fivefold increase in just 90 days. The service now handles roughly 1.5 billion operations per month, with growth driven largely by development platforms that create small, short-lived repositories on demand.

The workload profile is shaped by agents and automated platforms rather than human developers: repositories are numerous, small, and ephemeral, which stresses repository creation, storage, and operation throughput rather than the long-lived, large-repo patterns traditional Git hosting is tuned for. Cloudflare's architecture work targets this high-churn, high-volume access pattern at scale.

- Artifacts grew to 40M+ repositories, a fivefold increase in 90 days
- The service handles about 1.5 billion operations per month
- Growth is driven by development platforms creating small, short-lived repositories on demand
- Agent-driven workloads shift Git hosting stress toward repository churn and operation volume