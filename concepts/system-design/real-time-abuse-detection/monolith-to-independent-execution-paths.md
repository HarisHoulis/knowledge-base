---
domain: system-design
subdomain: real-time-abuse-detection
concept: monolith-to-independent-execution-paths
title: Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns
sources:
  - title: "Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns"
    url: "https://www.infoq.com/news/2026/12/pinterest-guardian-v2-abuse/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Leela Kumili"
    date: "2026-12-21"
---

# Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns

Pinterest has rebuilt Guardian, its real-time abuse detection platform, replacing a monolithic architecture with independent execution paths for analytics, continuous event processing, and historical replay (Leela Kumili, InfoQ). The rebuilt system, Guardian V2, is built on StarRocks, Apache Flink, and Apache Iceberg.

The redesign reduces the indexed dataset column scale from 20K to 1K and brings feature-discovery queries to sub-second latency, according to the report.

- Guardian V2 splits the former monolith into separate execution paths for analytics, continuous event processing, and historical replay
- The platform is built on StarRocks, Apache Flink, and Apache Iceberg
- Indexed dataset column scale dropped from 20K to 1K
- Feature-discovery queries now run at sub-second latency