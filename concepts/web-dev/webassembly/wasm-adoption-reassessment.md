---
domain: web-dev
subdomain: webassembly
concept: wasm-adoption-reassessment
title: Quoting Sarah Drasner on Recalculating WebAssembly
sources:
  - title: "Quoting Sarah Drasner"
    url: "https://simonwillison.net/2026/Dec/14/sarah-drasner/"
    author: "Simon Willison"
    date: "2026-12-14"
  - title: "Recalculating How We Use WebAssembly"
    url: "https://sarah.dev/blog/recalculating-how-we-use-webassembly/"
    author: "Sarah Drasner"
---

# Quoting Sarah Drasner on Recalculating WebAssembly

Sarah Drasner argues that AI has shifted the calculus for adopting WebAssembly. On one side, AI absorbs much of the toolchain and FFI/binding friction that previously kept teams from targeting WASM; on the other, it creates a large new demand for fast, portable sandboxes (Simon Willison, 2026-12-14).

She notes that WASM is no longer only relevant to organizations with Google-sized platform teams. Teams building plugin systems, edge compute, multi-client shared logic, or sandboxes for agent-generated code now have a different cost-benefit picture, making it worth revisiting if WASM was written off a couple of years ago.

- AI reduces the toolchain and FFI/binding friction that historically discouraged WASM adoption.
- AI-generated code creates strong demand for fast, portable sandboxes, a natural WASM use case.
- WASM is now viable for smaller teams building plugin systems, edge compute, shared logic, or agent sandboxes.
- Teams that dismissed WASM previously should re-evaluate the tradeoffs.