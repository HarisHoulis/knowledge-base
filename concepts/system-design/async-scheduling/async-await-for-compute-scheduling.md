---
domain: system-design
subdomain: async-scheduling
concept: async-await-for-compute-scheduling
title: Not Just I/O: Using Async/Await for Computational Scheduling
sources:
  - title: "Presentation: Not Just I/O: Using Async/Await for Computational Scheduling"
    url: "https://www.infoq.com/presentations/async-rust-polars/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Orson Peters"
    date: "2026-12-11"
---

# Not Just I/O: Using Async/Await for Computational Scheduling

Orson Peters presents how Polars applies async/await beyond its conventional I/O role, using it to schedule compute-heavy workloads. The talk challenges standard systems dogma by treating async/await as a general scheduling mechanism rather than an I/O-only tool.

Polars isolates CPU and I/O work into two distinct executors, keeping the two kinds of work from interfering with each other. It implements custom user-space scheduling primitives instead of relying on default runtime behavior.

The design uses morsel-driven parallelism with LIFO task queues to maximize cache locality, yielding predictable, high-throughput data processing.

- Async/await can be repurposed for computational scheduling, not just I/O
- CPU and I/O are isolated into two distinct executors
- Custom user-space scheduling primitives replace off-the-shelf runtime behavior
- Morsel-driven parallelism with LIFO task queues improves cache locality and throughput predictability