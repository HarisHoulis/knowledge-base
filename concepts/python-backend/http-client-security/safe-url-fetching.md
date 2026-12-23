---
domain: python-backend
subdomain: http-client-security
concept: safe-url-fetching
title: Fetching and streaming user-provided URLs with safehttpx
sources:
  - title: "Fetching and streaming user-provided URLs with safehttpx"
    url: "https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/"
    date: "2026-12-21"
---

# Fetching and streaming user-provided URLs with safehttpx

Making user-initiated HTTP requests from inside a web application is described as a surprisingly gnarly problem, because the server can be abused as a proxy. The post lists the main attack classes to defend against: server-side request forgery, where an attacker uses your server to reach something they could not otherwise access (such as the AWS EC2 metadata endpoint at http://169.254.169.254/latest/meta-data/); maliciously large responses or tarpit URLs that tie up the client by trickling content back at a deliberately slow speed; and DNS rebinding, where DNS resolved from an attacker's server switches the response to something malicious between the initial check and the final response.

Looking for a Python library that handles this, the author found safehttpx, recently reworked on top of httpx2 by Gradio. The post links to a research report in which Codex + GPT-6.3 Astra evaluated the library.

- User-initiated HTTP requests from a web app require defenses against SSRF, oversized or slow-trickling responses, and DNS rebinding.
- SSRF can let an attacker use your server to reach internal endpoints such as the AWS EC2 metadata address.
- safehttpx, reworked on top of httpx2 by Gradio, is presented as a candidate Python library for this problem.
- The linked research report documents an evaluation of safehttpx performed with Codex + GPT-6.3 Astra.