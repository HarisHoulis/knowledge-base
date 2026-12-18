---
domain: system-design
subdomain: database-migration
concept: per-entity-routing-migration
title: LinkedIn Uses Database PIN to Preserve Consistency During Live Database Migrations
sources:
  - title: "LinkedIn Uses Database PIN to Preserve Consistency During Live Database Migrations"
    url: "https://www.infoq.com/news/2026/12/linkedin-database-pin-migration/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Leela Kumili"
    date: "2026-12-18"
---

# LinkedIn Uses Database PIN to Preserve Consistency During Live Database Migrations

LinkedIn introduced Database Pin, a per-entity routing mechanism for migrating financial systems from Oracle to MySQL without downtime, according to InfoQ's coverage by Leela Kumili. Rather than switching an entire system at once, the approach routes traffic at the level of individual entities, allowing live traffic to be moved gradually.

The mechanism relies on short-lived records, bidirectional replication, and feature flags to preserve read-after-write consistency while entities are in transit between the two databases. This combination lets the migration proceed incrementally while keeping reads and writes coherent for each entity.

The central idea is that per-entity pinning decouples the pace of migration from the size of the system, so financial workloads can be cut over piece by piece without a downtime window.

- Database Pin routes traffic per entity rather than per system, enabling gradual migration of live traffic from Oracle to MySQL
- Short-lived records, bidirectional replication, and feature flags together preserve read-after-write consistency during the transition
- The approach targets financial systems and aims to migrate without downtime