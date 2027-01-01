---
domain: ai-workflows
subdomain: model-releases
concept: training-compute-transparency
title: Grok 5 and River-1-Base: Two Year-End Model Releases with Unusual Training Transparency
sources:
  - title: "Grok 5 and River-1-Base"
    url: "https://simonwillison.net/2026/Dec/31/grok-5-river-1/"
    date: "2026-12-31"
---

# Grok 5 and River-1-Base: Two Year-End Model Releases with Unusual Training Transparency

On the last day of 2026, two labs released models with notably detailed disclosures about training compute. SpaceX Super Intelligence (renamed from SpaceXSI earlier in the year) announced Grok 5, which its internal benchmarks rank highly, claiming it "exceeds all publicly available models" on real-world SpaceX and Tesla engineering benchmarks. Artificial Analysis scored it equal to Gemini 4 Neon, just behind OpenAI and Anthropic's best models, with a score of 60 — 25 points above SpaceX's previous strongest model, Grok 4.7. The model is in closed beta and the author had not been able to access it.

The SpaceXSI announcement went further than closed frontier labs usually do, describing Grok 5 as a 1.8 trillion parameter looped transformer trained on 100 trillion tokens, the first model using a new C++ stack, trained on 220,000 NVIDIA GPUs in 11 days. It also discussed power usage: each GB300 NVL72 rack is rated for 136 kilowatts, and during Grok 5's training the median rack ran at 86% of rated power, with the next model already running at 91%.

Also released the same day was River-1-Base from newcomer River, whose CEO and co-founder is Igor Babuschkin, previously a co-founder of xAI. It is described as a "2.66T-parameter open-weight model (52.8B active, 1M context)", built end-to-end by a team of 4 in about 60 days on NVIDIA GB300 GPUs. The run consumed roughly 1.38M GB300 GPU-hours, or about $7.5M all-in at an example $5.45/hr market rate (~$6M at steady-state speed). At 2.66T parameters it works out to 5.32 TB on Hugging Face, released under an open weight license requiring any downstream model to clearly carry "River" in its name. The author had not tried River-1 either, waiting for it to appear on OpenRouter, ideally as an instruct-tuned variant.

The post closes by noting it is refreshing to finish the year with transparency about model training compute from both a proprietary and an open weight lab.

- Grok 5 is a 1.8T-parameter looped transformer trained on 100T tokens on 220,000 NVIDIA GPUs in 11 days, with disclosed rack power utilization (86% median, 91% for the next model).
- Artificial Analysis scored Grok 5 at 60, equal to Gemini 4 Neon and 25 points above Grok 4.7, though the author could not access the closed beta.
- River-1-Base is a 2.66T-parameter open-weight model (52.8B active, 1M context) built by a team of 4 in ~60 days for roughly 1.38M GB300 GPU-hours (~$7.5M all-in).
- River's open weight license requires downstream models to carry "River" in their name.
- Both releases are notable for unusually detailed disclosure of training compute and power usage.