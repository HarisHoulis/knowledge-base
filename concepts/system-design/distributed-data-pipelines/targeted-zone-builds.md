---
domain: system-design
subdomain: distributed-data-pipelines
concept: targeted-zone-builds
title: Cloudflare Cuts DNS Build Delay and Memory Use with Targeted Zone Builds
sources:
  - title: "Cloudflare Cuts DNS Build Delay and Memory Use with Targeted Zone Builds"
    url: "https://www.infoq.com/news/2026/12/cloudflare-targeted-dns-builds/"
    author: "Mark Silvester"
    date: "2026-12-14"
---

# Cloudflare Cuts DNS Build Delay and Memory Use with Targeted Zone Builds

Cloudflare extended its DNS Zone Builder so that some zone-setting changes no longer require rebuilding an entire zone. A planner identifies which records or shared metadata need updating, and a unified scheduler merges queued work for the same zone. Cloudflare reported peak working-set memory falling 85%, from 79 GiB to 12 GiB, with average use dropping from 49 GiB to 7 GiB.

The Zone Builder prepares data for Cloudflare's authoritative DNS servers and writes it to Quicksilver, its distributed key-value store. Per-record builds arrived in 2022, but zone settings could still trigger full rebuilds — for instance, enabling Universal SSL can change CAA records at the zone apex without affecting the rest of the zone. Engineer Alex Fattouche framed the bottleneck as not the number of events: the event producer now identifies changed fields and includes old and new values, and the planner picks the smallest safe build. Before executing, the builder re-reads current settings and publication state, since both may have changed while the event was queued.

The scheduler merges queued work per zone but tracks Kafka acknowledgements separately: builds may finish out of order, yet the committed offset advances only once all earlier messages on the partition are done, so a restart can replay completed work. As Fattouche wrote, "We deliberately choose repeated work over losing a change." Validation included byte-for-byte comparison of targeted versus full builds on the same database state, a mirror processing production events into a separate Quicksilver environment with 20% of zones sampled, and a zone-name-based rollout so two schedulers never write the same shared metadata key.

Over a 24-hour measurement, 92.95% of builds avoided a full rebuild (including record-only work and purges), and full builds fell by roughly 40%. In a side-by-side comparison on identical events, the largest p99 delay spike dropped from 14.6 minutes to 1.21 minutes; later tuning of rebuild intervals and replica-lag buffering brought the median from about 7.7 to 3.3 seconds. Both figures stop at the Quicksilver write, before global distribution. Full builds were retained because they reconstruct desired state without knowing what changed and are cheap for small zones; above a fixed record-count threshold a full build cannot fit in memory, so the system rebuilds the apex, shared metadata, and names identified by queued events instead.

- Targeted builds use changed-field metadata from the event producer to compute the smallest safe rebuild, re-reading current state before execution.
- The scheduler merges per-zone work but commits Kafka offsets only after all earlier partition messages finish, favoring repeated work over lost changes.
- Peak working-set memory dropped 85% (79 GiB to 12 GiB) and 92.95% of builds avoided full rebuilds over 24 hours.
- Largest p99 delay spike fell from 14.6 minutes to 1.21 minutes; median build time went from ~7.7s to 3.3s.
- Full builds remain for small zones and as a correctness fallback; zones above a record-count threshold use targeted rebuilds because full builds cannot fit in memory.