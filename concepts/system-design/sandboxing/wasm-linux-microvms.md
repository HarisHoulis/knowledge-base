---
domain: system-design
subdomain: sandboxing
concept: wasm-linux-microvms
title: unkernel: Linux micro-VMs with syscalls handled by a native WASM kernel
sources:
  - title: "unkernel"
    url: "https://simonwillison.net/2026/Dec/31/unkernel/"
    author: "Simon Willison"
    date: "2026-12-31"
---

# unkernel: Linux micro-VMs with syscalls handled by a native WASM kernel

Simon Willison describes unkernel, a project he compares to his earlier experiments with v86 for running Linux in WebAssembly. Where v86 emulates an entire computer, unkernel offers a smaller and faster mechanism in which syscalls are handled directly by a kernel running as native WASM. The project launched in November but is already attracting a flurry of activity.

Willison notes that unkernel works great in a browser, but he is especially excited about its potential as a robust sandbox for server-side code. The unkernel-rs project provides a Rust and Python package for running Linux 7.x micro-VMs, using Wasmtime as the WebAssembly engine; a uv one-liner running unkernel_rs.Vm().shell("uname -a") returned a Linux unkernel 7.3.4+ aarch64 kernel string.

He came across unkernel while digging into computerplease by Steve Faulkner, which uses unkernel to run extremely cheap full Linux machines inside Cloudflare's Durable Objects.

- unkernel handles syscalls directly in a kernel running as native WASM, making it smaller and faster than full-computer emulation like v86
- It works in the browser and is seen as a promising robust sandbox for server-side code
- unkernel-rs offers Rust and Python packages for Linux 7.x micro-VMs on the Wasmtime engine
- computerplease by Steve Faulkner uses unkernel to run cheap full Linux machines in Cloudflare Durable Objects