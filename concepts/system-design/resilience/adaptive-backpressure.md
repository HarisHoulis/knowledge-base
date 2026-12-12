---
domain: system-design
subdomain: resilience
concept: adaptive-backpressure
title: Canva Adds Adaptive Backpressure to Queue Workers to Limit Dependency Overload
sources:
  - title: "Canva Adds Adaptive Backpressure to Queue Workers to Limit Dependency Overload"
    url: "https://www.infoq.com/news/2026/12/canva-worker-backpressure/"
    author: "Leela Kumili"
    date: "2026-12-11"
---

# Canva Adds Adaptive Backpressure to Queue Workers to Limit Dependency Overload

Canva introduced Worker Backpressure, a mechanism that adjusts queue worker concurrency based on observed processing failures. Rather than relying on an external coordinator, the feature is integrated directly into Canva's shared queue library, so workers autonomously reduce pressure on unhealthy dependencies when failures rise (InfoQ, Leela Kumili).

The approach ties worker concurrency to failure signals: as processing attempts fail, workers scale back their concurrency, easing load on downstream dependencies that are struggling. Because the logic lives in the shared queue library, it applies uniformly across services without additional infrastructure.

Canva reported results from a 32.5-hour sustained overload period: workers completed 63.3 million messages while 1.8 million processing attempts failed, and only 22 messages reached the Dead Letter Queue. The low DLQ count indicates the backpressure mechanism kept failures from cascading into permanent message loss.

- Worker concurrency adapts automatically based on processing failure rates.
- The mechanism is built into Canva's shared queue library, avoiding an external coordinator.
- During a 32.5-hour overload, 63.3 million messages completed and 1.8 million attempts failed.
- Only 22 messages reached the Dead Letter Queue, showing failures were contained.