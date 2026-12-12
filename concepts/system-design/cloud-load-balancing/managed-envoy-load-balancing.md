---
domain: system-design
subdomain: cloud-load-balancing
concept: managed-envoy-load-balancing
title: AWS Launches Elastic Load Balancing for Envoy with Managed Patching and Nitro Isolation
sources:
  - title: "AWS Launches Elastic Load Balancing for Envoy with Managed Patching and Nitro Isolation"
    url: "https://www.infoq.com/news/2026/12/elb-envoy-generally-available/"
    author: "Steef-Jan Wiggers"
    date: "2026-12-12"
---

# AWS Launches Elastic Load Balancing for Envoy with Managed Patching and Nitro Isolation

AWS has made Elastic Load Balancing for Envoy generally available, a new load balancer type that runs open-source Envoy on dedicated Nitro-isolated instances inside the customer's VPC (InfoQ, 2026). The offering targets teams that want Envoy's configuration model and extension ecosystem without operating the underlying infrastructure themselves.

Customers retain their existing Envoy configuration, extensions, and xDS control planes, so migration does not require rewriting routing logic or abandoning custom control-plane tooling. AWS takes over the operational burden of scaling, patching, and release qualification, combining the flexibility of self-managed Envoy with the maintenance model of a managed cloud service.

The Nitro isolation and in-VPC placement address security and network-boundary concerns common to managed load balancers, since traffic and instances remain within the customer's own network environment.

- ELB for Envoy is now generally available and runs open-source Envoy on Nitro-isolated instances in the customer's VPC.
- Teams keep their Envoy configuration, extensions, and xDS control planes.
- AWS handles scaling, patching, and release qualification of the Envoy fleet.