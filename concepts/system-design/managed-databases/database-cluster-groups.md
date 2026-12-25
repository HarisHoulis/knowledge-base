---
domain: system-design
subdomain: managed-databases
concept: database-cluster-groups
title: AWS Previews Database Cluster Groups for Aurora MySQL and PostgreSQL
sources:
  - title: "AWS Previews Database Cluster Groups for Aurora MySQL and PostgreSQL"
    url: "https://www.infoq.com/news/2026/12/aurora-database-cluster-groups/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Renato Losio"
    date: "2026-12-25"
---

# AWS Previews Database Cluster Groups for Aurora MySQL and PostgreSQL

AWS has introduced Database Cluster Groups in preview for Aurora MySQL and PostgreSQL, a feature that lets multiple independent database clusters be managed together as a single group. Rather than treating each cluster separately, the grouping coordinates operational activities across them.

According to the announcement, the feature covers upgrades, maintenance, telemetry, and backups, including point-in-time recovery across clusters. This addresses a common pain point for teams running several Aurora clusters, where routine operations must otherwise be repeated cluster by cluster.

- Database Cluster Groups are in preview for Aurora MySQL and PostgreSQL.
- Multiple independent clusters can be managed as one logical group.
- Coordinated operations include upgrades, maintenance, telemetry, and backups.
- Point-in-time recovery is supported across clusters in a group.