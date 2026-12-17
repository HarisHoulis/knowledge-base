---
domain: system-design
subdomain: distributed-work-patterns
concept: fanout-fanin
title: FanOut and FanIn: Two Shapes of Distribution
sources:
  - title: "FanOut and FanIn: Two Shapes of Distribution"
    url: "https://blog.bytebytego.com/p/fanout-and-fanin-two-shapes-of-distribution"
    author: "ByteByteGo"
    date: "2026-12-17"
---

# FanOut and FanIn: Two Shapes of Distribution

ByteByteGo frames distributed systems not just by their components but by how work moves between them: fanout spreads work from one source to many destinations, while fan-in converges work from many sources onto a shared destination or processing stage. Fanout covers broadcasting (e.g., an ArticlePublished event consumed by indexing, notification, and analytics services, routed via a broker fanout exchange), workload partitioning (splitting 10K images across workers), and request expansion (a dashboard build triggering separate account, activity, and recommendation calls). Each variant carries different costs — broadcasting adds deliveries, partitioning adds scheduling overhead, expansion adds dependencies and downstream calls.

Scatter-gather combines both shapes: a coordinator fans a query out to shards and then fans results back in, merging and ranking them. The coordinator must define an explicit result contract — which inputs are required, which may be omitted, and how incompleteness is represented — because a missing shard or timed-out provider does not mean "no results." Fanout also multiplies work: 1K requests/sec each making 20 calls becomes ~20K calls/sec before retries, and mandatory branches compound tail latency and failure probability (50 independent calls at 99% success each all succeed only ~60% of the time). Retrying an entire operation can amplify load during overload.

Fan-in becomes aggregation when inputs must be combined into a meaningful result, requiring three decisions: how to identify related inputs, when enough input has arrived, and how to combine them. This demands duplicate detection (ten messages ≠ ten distinct results), handling of continuous streams via windows and late-arriving events, and durable state for partial results with cleanup of abandoned groups. Fan-in also concentrates load: 200 devices at 60 measurements/sec produce 12K/sec against a 10K/sec pipeline, growing a backlog of 2,000/sec. Queues only buy time; oldest-item age matters more than queue length, and hot keys can overload a single partition in an otherwise large cluster.

Control mechanisms include bounding concurrency per request and across requests, propagating a single end-to-end deadline with cancellation, retrying within a budget with caps and jitter, backpressure from receivers, isolating branches via separate queues or pools, and marking optional results as degradable. The conclusion argues for reshaping work before adding machines: route requests more precisely to avoid unnecessary fanout, partition fan-in by customer/report/device, and aggregate in stages — taking care that partial results preserve enough information (e.g., send sum and count rather than local averages).

- Fanout (broadcast, partition, request expansion) and fan-in (aggregation) are complementary shapes; scatter-gather combines them and requires an explicit result contract for partial or missing inputs.
- Fanout multiplies traffic and tail latency: mandatory branches compound failure probability and retries can amplify overload, though redundant replicas can improve reliability.
- Fan-in concentrates load and state; aggregators need duplicate detection, completion rules, windowing for streams, and cleanup of abandoned partial results.
- Queues only absorb bursts — sustained arrival rates above processing capacity require more capacity, reduced intake, or explicit rejection.
- Prefer reshaping work (precise routing, partitioned aggregation, staged aggregation) over adding machines, and bound concurrency, deadlines, retries, and backpressure.