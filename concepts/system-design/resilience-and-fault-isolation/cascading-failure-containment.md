---
domain: system-design
subdomain: resilience-and-fault-isolation
concept: cascading-failure-containment
title: Grab Redesigns Shared Merchant Data Service to Contain Cascading Failures
sources:
  - title: "Grab Redesigns Shared Merchant Data Service to Contain Cascading Failures"
    url: "https://www.infoq.com/news/2026/12/grab-merchant-data-resilience/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Leela Kumili"
    date: "2026-12-28"
---

# Grab Redesigns Shared Merchant Data Service to Contain Cascading Failures

Grab redesigned its shared Merchant Data Service to contain cache failures and prevent them from cascading into broader outages. The redesign centers on protecting critical read paths rather than treating all traffic equally.

The approach combines admission control, workload isolation, circuit breakers, traffic controls, and client-side caching. Together these mechanisms limit how much load a failing cache can push onto the service and keep essential reads available when dependencies degrade.

By isolating workloads and shedding or controlling traffic at the edges, the service can absorb cache failures locally instead of propagating them to dependent systems.

- Admission control and traffic controls limit load reaching the service when a cache fails.
- Workload isolation keeps critical reads from being starved by other traffic.
- Circuit breakers and client-side caching reduce dependency on the shared cache during degradation.
- The goal is containing cascading failures rather than only recovering after them.