---
domain: system-design
subdomain: cloud-databases
concept: disaggregated-postgresql-ai
title: Azure HorizonDB Reaches General Availability with Vector Search and AI Functions Inside PostgreSQL
sources:
  - title: "Azure HorizonDB Reaches General Availability with Vector Search and AI Functions Inside PostgreSQL"
    url: "https://www.infoq.com/news/2026/12/azure-horizondb-postgresql-ga/"
    author: "Steef-Jan Wiggers"
    date: "2026-12-04"
---

# Azure HorizonDB Reaches General Availability with Vector Search and AI Functions Inside PostgreSQL

Microsoft announced general availability of Azure HorizonDB, its PostgreSQL-compatible database built on disaggregated compute and storage, in 13 regions roughly a year after its Ignite 2025 preview (InfoQ). The GA release adds in-database AI functions and hybrid search, positioning vector and AI workloads directly inside the database rather than in a separate service.

Alongside GA, a serverless Fabric HorizonDB offering entered preview, extending the database into Microsoft's Fabric analytics platform. The article notes that several operational features remain missing at GA, indicating the service is still maturing despite reaching production availability.

The core architectural idea is separation of compute and storage, which underpins the PostgreSQL-compatible engine while enabling AI-centric capabilities like vector search and hybrid search within the same database.

- Azure HorizonDB is now generally available in 13 regions, about a year after its Ignite 2025 preview.
- GA adds in-database AI functions plus vector and hybrid search.
- A serverless Fabric HorizonDB variant entered preview.
- Several operational features are still missing at GA.