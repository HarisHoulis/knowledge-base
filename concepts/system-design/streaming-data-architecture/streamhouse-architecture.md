---
domain: system-design
subdomain: streaming-data-architecture
concept: streamhouse-architecture
title: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution
sources:
  - title: "Presentation: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution"
    url: "https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Giannis Polyzos, Anton Borisov"
    date: "Wed, 30 Dec 2026 11:00:00 GMT"
---

# The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution

Giannis Polyzos and Anton Borisov present Apache Fluss, an open-source streaming storage engine built for the Streamhouse architecture. The central idea is to model streams as queryable tables, so that streaming data can be accessed like a table rather than only consumed as an append-only log.

Fluss is backed by Apache Arrow and RocksDB, with zero-copy tiering to a lakehouse. The authors describe how this design simplifies stateful Flink processing, since state can be handled through the storage layer rather than entirely within the processing job.

The presentation also covers trade-offs and evolution of the approach, highlighting server-side pruning as a way to cut network costs, and positioning the Streamhouse as a way to unify real-time analytics and AI workloads on a single architecture.

- Apache Fluss is an open-source streaming storage engine designed for the Streamhouse architecture
- Streams are modeled as queryable tables backed by Apache Arrow and RocksDB
- Zero-copy lakehouse tiering connects streaming storage to the lakehouse
- Server-side pruning reduces network costs
- The design aims to simplify stateful Flink processing and unify real-time analytics and AI workloads