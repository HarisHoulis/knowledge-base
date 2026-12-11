---
domain: python-backend
subdomain: dependency-security
concept: unpatched-vulnerabilities
title: Unpatched Critical Vulnerabilities in orjson
sources:
  - title: "Unpatched critical vulnerabilities in orjson"
    url: "https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/"
    author: "Simon Willison"
    date: "2026-12-11"
---

# Unpatched Critical Vulnerabilities in orjson

Trail of Bits disclosed critical vulnerabilities in `orjson`, a Python/C JSON parsing library, and were unable to get the maintainer to release a patched version (Simon Willison, 2026-12-11). Anyone using `orjson` to parse JSON from untrusted sources—a common use case—should act immediately.

Recommended mitigations are to remove the library entirely or switch to the `meteorjson` fork published by Trail of Bits. Because `orjson` is widely depended upon, teams should also audit transitive dependencies: gitranks lists it as the 155th most popular PyPI package with 227 million monthly downloads, and dependents include vLLM, AutoGPT, Streamlit, and DSPy.

- Critical `orjson` vulnerabilities remain unpatched because the maintainer would not release a fix
- Risk is highest when parsing JSON from untrusted sources
- Mitigate by removing `orjson` or migrating to the `meteorjson` fork
- Audit transitive dependencies—`orjson` has ~227M monthly downloads and major dependents like vLLM, Streamlit, and DSPy