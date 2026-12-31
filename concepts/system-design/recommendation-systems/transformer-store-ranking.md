---
domain: system-design
subdomain: recommendation-systems
concept: transformer-store-ranking
title: How DoorDash Uses a Transformer to Decide Which Stores We See First
sources:
  - title: "How DoorDash Uses a Transformer to Decide Which Stores We See First"
    url: "https://blog.bytebytego.com/p/how-doordash-uses-a-transformer-to"
    author: "ByteByteGo"
    date: "2026-12-30"
---

# How DoorDash Uses a Transformer to Decide Which Stores We See First

DoorDash's homepage is assembled in five stages: a store retriever shortlists candidates, a store ranker scores them for the customer, a horizontal blender orders stores within each carousel, a vertical ranker compares carousels, and a vertical blender arranges carousel groups while balancing intent with variety and discovery. The engineering focus was the store ranker, whose predictions supply the primary personalization signals (ByteByteGo).

The original ranker was a multi-task deep neural network combining a Deep and Cross Network, to model feature interactions, with a Multi-gate Mixture of Experts, so click and conversion tasks could draw on shared knowledge in different proportions. Its limitation was that customer history arrived largely pre-summarized as counts, recency buckets, and combined numerical features, which lose the order and timing of individual events — for example, two customers with identical pizza and sushi totals but opposite recent trajectories look the same (ByteByteGo).

To fix this, DoorDash rebuilt its attribution system to connect interactions with outcomes across the whole application, then reorganized click and conversion histories into timestamped sequences, capping click histories at 500 interactions for latency while leaving the smaller conversion histories uncapped. Each interaction is embedded from the store, the action, and temporal context, and a transformer's self-attention lets events inform one another — a second sushi order changes how an earlier one is interpreted. The updated representations are pooled (average and maximum, ignoring empty positions) and combined with store, customer, and request features for the existing DCN and MMoE heads (ByteByteGo).

Production constraints shaped the design. Frequency-based hashing of store IDs and shared embedding tables cut the model from roughly 160 million to 10 million parameters, about a 94% reduction, with better offline results. The team also adopted SwiGLU, RMSNorm, and pre-normalization, and used percentile bucketing (about 100 ranges, computed on non-default values) for numerical features that behave differently in production than in training (ByteByteGo).

- Aggregated behavioral features lose event order and timing; sequence representations preserve recency and recurring patterns.
- The transformer is added as a component inside the existing DCN and MMoE ranker rather than replacing it.
- Self-attention weights indicate how much each interaction contributes to an update, not the probability of an outcome.
- Frequency-based hashing and shared embedding tables reduced parameters from about 160 million to 10 million (~94%) while improving offline evaluation.
- Percentile bucketing on non-default values handles skewed numerical features and is applied selectively to control cost.