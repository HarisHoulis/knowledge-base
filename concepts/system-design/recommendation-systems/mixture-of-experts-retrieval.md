---
domain: system-design
subdomain: recommendation-systems
concept: mixture-of-experts-retrieval
title: How Meta's Andromeda Evaluates More Than a Billion Ads per Second
sources:
  - title: "How Meta's Andromeda Evaluates More Than a Billion Ads per Second"
    url: "https://blog.bytebytego.com/p/how-metas-andromeda-evaluates-more"
    author: "ByteByteGo"
    date: "Mon, 28 Dec 2026 16:30:59 GMT"
---

# How Meta's Andromeda Evaluates More Than a Billion Ads per Second

Meta's ad system splits the problem into stages: a retrieval stage narrows tens of millions of eligible ads down to a few thousand candidates, and a ranking stage applies more sophisticated models to that smaller pool. Because ranking can only consider what retrieval surfaces, retrieval quality (recall) is critical — small improvements there can significantly boost the overall system (ByteByteGo).

The 2024 version of Andromeda introduced deep neural retrieval models, hierarchical indexing trained jointly with the retrieval models, and hardware optimizations using NVIDIA's Grace Hopper Superchip, enabling roughly a 10K-times increase in retrieval model capacity while keeping inference costs manageable. But generative AI ad tools have helped advertisers create hundreds of millions of new ads, pushing the system from tens of millions of evaluations per second per GPU toward billions, while also demanding better model accuracy within the same latency budget.

The latest architecture borrows Mixture-of-Experts from large language models. Instead of a single user tower in a two-tower setup, Andromeda uses an ensemble of specialized user towers as experts covering sequential ad engagement, user cohort representations, and LLM-derived semantic features. The ad tower now combines ad content with real-time serving context, and an ad-aware MoE router uses attention-based gating to pick which user experts are most relevant for a given ad — so long-term interests can dominate for one ad while recent activity dominates for another.

A recurring theme is that moving data is more expensive than processing it, which shaped the hierarchical indexing and hardware choices. The article frames the work as an engineering-principles story: improving model quality and computational efficiency simultaneously while holding latency constant.

- Retrieval quality (recall) bounds what the ranking stage can ever achieve, so retrieval improvements compound across the whole ad system.
- Hierarchical indexing, trained jointly with retrieval models, let Meta scale retrieval model capacity ~10K times while keeping inference costs manageable.
- Generative AI ad creation drove the need to go from tens of millions to billions of ad evaluations per second without exceeding the latency budget.
- The new architecture replaces a single user tower with MoE user experts (sequential engagement, cohort, LLM semantic features) selected by an ad-aware attention router.
- Moving data, not computing on it, is the dominant cost, which motivated the indexing and hardware design.