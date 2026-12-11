---
domain: system-design
subdomain: kubernetes-platform
concept: self-managed-kubernetes-bare-metal
title: LinkedIn Runs Self-Managed Kubernetes Across 500,000 Bare-Metal Servers
sources:
  - title: "LinkedIn Runs Self-Managed Kubernetes Across 500,000 Bare-Metal Servers"
    url: "https://www.infoq.com/news/2026/12/linkedin-kubernetes-bare-metal/"
    author: "Mark Silvester"
    date: "2026-12-10"
---

# LinkedIn Runs Self-Managed Kubernetes Across 500,000 Bare-Metal Servers

LinkedIn has described its self-managed Kubernetes platform, which spans more than 500,000 bare-metal servers (InfoQ). Rather than relying on a managed cloud offering, the company operates Kubernetes directly on its own hardware at large scale.

A central element of the platform is a workload-aware maintenance protocol that coordinates node disruption with application availability (InfoQ). This lets the platform schedule maintenance actions in a way that accounts for how applications are affected, rather than treating node disruption as an application-agnostic operation.

The source is a brief news summary; it does not detail the protocol's mechanics, the scheduling or orchestration internals, or the operational results observed.

- LinkedIn operates a self-managed Kubernetes platform across over 500,000 bare-metal servers.
- A workload-aware maintenance protocol aligns node disruption with application availability.
- The platform runs on owned bare-metal infrastructure rather than a managed cloud service.