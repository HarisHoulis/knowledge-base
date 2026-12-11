---
domain: system-design
subdomain: distributed-data-consistency
concept: consistency-models
title: The Full Spectrum of Data Consistency Models
sources:
  - title: "The Full Spectrum Of Data Consistency Models"
    url: "https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency"
    author: "ByteByteGo"
    date: "2026-12-10"
---

# The Full Spectrum of Data Consistency Models

Replicated data requires a consistency contract that defines what applications are allowed to observe across a system. The article frames consistency along three dimensions: freshness (how far behind a read can be), ordering (which relationships between operations must be preserved), and scope (whether the guarantee covers one item, a client session, a partition, or a transaction). These dimensions show that consistency models don't form a simple ladder—a model can guarantee recent data without guaranteeing forward progress, or preserve a client's history without promising the latest global changes.

Eventual consistency promises only convergence: if updates stop and replicas can exchange them, replicas eventually agree. It permits temporary disagreement without specifying a duration and requires conflict-resolution rules when replicas accept conflicting updates—convergence doesn't mean every intended change survives. Linearizability is the strongest contract, making operations behave like one current copy where each operation takes effect at an instant between request and response, respecting real time. It requires coordination (leaders, quorums) and incurs latency and CAP trade-offs during partitions. Sequential consistency preserves a single shared order respecting each client's own operation order, but not real-time ordering across clients.

Causal consistency preserves ordering only for operations that depend on one another (e.g., a reply must follow the post it responds to), allowing unrelated operations to appear in different orders, at the cost of metadata and dependency tracking. Session guarantees center on one client's experience: read-your-writes, monotonic reads, monotonic writes, and writes-follow-reads. Bounded staleness constrains freshness rather than ordering, limiting how far reads can lag by time or version, and requires the system to wait, reroute, or reject when the bound can't be met.

Choosing guarantees means choosing behavior per operation: a popularity counter may tolerate disagreement, a profile editor needs read-your-writes, a discussion system may need causal ordering, a reporting screen may accept bounded staleness, and decisions depending on completed updates may require linearizability.

- Consistency models are contracts along three dimensions—freshness, ordering, and scope—and do not form a single ladder of strength.
- Eventual consistency guarantees only convergence, leaving conflict resolution and staleness duration to the application.
- Linearizability gives the illusion of one current copy respecting real time, but requires coordination and sacrifices availability during partitions (CAP).
- Causal consistency preserves only dependency ordering, while session guarantees (read-your-writes, monotonic reads/writes, writes-follow-reads) preserve a single client's experience.
- Bounded staleness constrains freshness by time or version and forces action (wait, reroute, reject) when the bound cannot be satisfied.