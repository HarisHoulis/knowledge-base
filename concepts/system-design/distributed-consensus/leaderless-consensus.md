---
domain: system-design
subdomain: distributed-consensus
concept: leaderless-consensus
title: Cloudflare Adopts QuePaxa, a Leaderless Consensus Algorithm
sources:
  - title: "Cloudflare Adopts QuePaxa, a Leaderless Consensus Algorithm"
    url: "https://www.infoq.com/news/2026/12/quepaxa-consensus-algorithm/"
    author: "Renato Losio"
    date: "2026-12-05"
---

# Cloudflare Adopts QuePaxa, a Leaderless Consensus Algorithm

Cloudflare has introduced QuePaxa, a consensus algorithm that maintains progress without depending on a stable leader. Traditional consensus protocols rely on a leader, so leader failures trigger election and recovery delays; QuePaxa lets nodes continue making progress despite such failures, potentially reducing those delays (InfoQ, Losio).

The core idea is leaderlessness: rather than funneling decisions through a single elected node, the algorithm is designed so the system keeps advancing even when a leader is lost. This targets the latency overhead inherent in leader election and recovery in leader-based approaches.

- QuePaxa is a leaderless consensus algorithm adopted by Cloudflare
- It aims to maintain progress without a stable leader
- Avoids delays from leader election and recovery common in leader-based protocols