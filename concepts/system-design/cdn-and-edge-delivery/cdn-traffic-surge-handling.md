---
domain: system-design
subdomain: cdn-and-edge-delivery
concept: cdn-traffic-surge-handling
title: Amazon CloudFront Saw a 4x Traffic Surge During GTA VI Launch
sources:
  - title: "Amazon CloudFront Saw a 4x Traffic Surge During GTA VI Launch"
    url: "https://www.infoq.com/news/2026/12/cloudfront-gta-vi-launch/"
    author: "Renato Losio"
    date: "2026-12-13"
---

# Amazon CloudFront Saw a 4x Traffic Surge During GTA VI Launch

AWS reported that CloudFront handled a major share of the 200+ GB Grand Theft Auto VI download at launch, peaking at 122 Tbps across game downloads plus video traffic on Twitch and Amazon IVS (InfoQ, Losio).

Download traffic peaked at 4.1 times CloudFront's normal daily maximum, a roughly 4x surge over baseline demand. The system absorbed this load largely through caching: hit ratios reached 98.4% at edge locations and 99.5% within ISP networks, meaning the vast majority of requests were served without reaching origin infrastructure.

The case illustrates how high cache hit ratios at both the edge and ISP level let a CDN absorb extreme, short-lived spikes from large-file distribution without proportional origin load.

- CloudFront peaked at 122 Tbps combining game downloads with Twitch and Amazon IVS video traffic during the GTA VI launch.
- Download traffic hit 4.1x the normal daily maximum, a roughly 4x surge.
- Cache hit ratios of 98.4% at edge locations and 99.5% within ISP networks absorbed most of the load.
- Large-file game distribution is a canonical CDN surge scenario where edge and ISP caching protect origin capacity.