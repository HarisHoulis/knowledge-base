---
domain: ai-workflows
subdomain: llm-releases
concept: multimodal-frontier-model-release
title: GPT-6.3 Astra: Cost-Efficient Frontier Model with Video and Persistent Reasoning
sources:
  - title: "GPT-6.3 Astra"
    url: "https://simonwillison.net/2026/Dec/11/gpt-63-astra/"
    author: "Simon Willison"
    date: "2026-12-11"
---

# GPT-6.3 Astra: Cost-Efficient Frontier Model with Video and Persistent Reasoning

Simon Willison covers OpenAI's release of GPT-6.3 Astra, highlighting its strong self-reported benchmarks: on Terminal-Bench 4.1 it beats both Gemini 4 Neon and Claude Fable 5.2 at one-tenth of Fable's cost per task. Artificial Analysis still rates Fable 5.2 Max a point ahead of Astra Max, but notes that Fable spends roughly 230k more output tokens per task for that lead, while Astra's 2-point gain over GPT-6.2 costs only ~4k extra output tokens per task.

For subscribers, OpenAI is tripling usage limits for ChatGPT Plus, Pro, and Business users versus GPT-6.2 Astra, and speeding up both standard and fast API modes by 25%, making it their fastest frontier model to date. Willison calls the 3x usage boost a big deal and expects to get a lot done with it.

The model is multimodal beyond image inputs: the Responses API accepts audio directly, offers a video understanding tool, and supports persistent reasoning. Video understanding is tool-based—either upload the video to OpenAI or implement client-side execution of the new `video_read_call` tool, which requests frames (e.g. 2fps at 768x432 from 1-3s) and expects four base64-encoded frame images plus `audio/wav` data. Persistent reasoning allows very long prompts, e.g. a `deadline` of "24h" for the model to reach a conclusion.

Willison tested the model's pelican-on-a-bicycle rendering at multiple reasoning levels, praising the illustration style though noting the max setting misplaced a rear leg and pedal in front of the back wheel. He also points to community examples of 3D scenes, including Sharif Shameem's recreated video of San Francisco's Sutro Baths.

- GPT-6.3 Astra beats Gemini 4 Neon and Claude Fable 5.2 on Terminal-Bench 4.1 at one-tenth of Fable's cost per task
- OpenAI triples usage for Plus/Pro/Business users and speeds up API standard and fast modes by 25%
- Video understanding is tool-based, requiring either upload or client-side frame extraction via `video_read_call`
- Persistent reasoning mode supports long-running prompts with deadlines up to 24 hours