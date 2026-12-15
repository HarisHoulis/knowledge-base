---
domain: system-design
subdomain: load-testing
concept: fake-payment-provider
title: Lyft Extends Production Load Testing to Payment Services with Fake Provider
sources:
  - title: "Lyft Extends Production Load Testing to Payment Services with Fake Provider"
    url: "https://www.infoq.com/news/2026/12/lyft-fake-payment-provider/"
    author: "Leela Kumili"
    date: "2026-12-14"
---

# Lyft Extends Production Load Testing to Payment Services with Fake Provider

Lyft built a fake payment provider to simulate processor failures, retries, and payment scenarios, extending its production load testing to payment services. The fake provider lets simulated riders validate new payment workflows without executing real transactions.

The approach relies on token-based scenarios to drive the simulated payment flows, and Lyft plans to add record-and-replay capabilities along with additional payment simulations.

- A fake payment provider simulates processor failures, retries, and payment scenarios for load testing.
- Production load testing now covers payment services, not just other parts of the system.
- Simulated riders can validate new workflows without real transactions.
- Scenarios are token-based, with record-and-replay and more payment simulations planned.