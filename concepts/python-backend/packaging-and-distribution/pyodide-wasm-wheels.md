---
domain: python-backend
subdomain: packaging-and-distribution
concept: pyodide-wasm-wheels
title: re2-pyodide v1.1.20261208
sources:
  - title: "re2-pyodide v1.1.20261208"
    url: "https://simonwillison.net/2026/Dec/17/re2-pyodide/"
    author: "Simon Willison"
    date: "2026-12-17"
---

# re2-pyodide v1.1.20261208

Google's re2 library offers a fast, safe regular expression implementation designed to handle untrusted patterns without catastrophic performance edge cases. It is published as wheels on PyPI for nearly every platform, but the Emscripten/Pyodide/WebAssembly build was missing.

Simon Willison shipped his own wheel to PyPI under the name `re2-pyodide` to close that gap, hoping that re2 will eventually ship an official Emscripten build so this package can be retired.

Until then, Pyodide users can install the right package per platform using Python packaging environment markers in `pyproject.toml`, declaring `google-re2` for non-emscripten platforms and `re2-pyodide` when `sys_platform == 'emscripten'`.

- re2 provides safe regex handling for untrusted input without catastrophic backtracking.
- Official re2 wheels exist for most platforms but not Emscripten/Pyodide/WebAssembly.
- The `re2-pyodide` package fills that gap until upstream ships a WASM build.
- Environment markers in `pyproject.toml` let one dependency list resolve to different packages per platform.