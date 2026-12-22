---
domain: ai-workflows
subdomain: model-releases
concept: claude-5-6-release
title: Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you
sources:
  - title: "Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you"
    url: "https://simonwillison.net/2026/Dec/21/claude-5-6/"
    date: "2026-12-21"
---

# Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you

Anthropic released Claude Sonnet 5.6 and Claude Opus 5.6 at the same prices as their predecessors, which the author describes as apparent major capability upgrades, accompanied by a 2x usage limit and a free reset for subscribers over the holiday period. The release is overshadowed by Anthropic's announcement of new restrictions on how its models can be used; co-founder Sam McCandlish stated that starting with the next Opus model they will block research on LLM pretraining, citing risks from models discovering "compute multipliers" and framing it as a safety measure while noting Anthropic's own research models don't have these limits. The author reads this as being about recursive self-improvement and suggests it is hard not to see it as "pulling up the ladder behind them."

The policy drew backlash, including a new source-available (not Open Source) license called MITNC-1.0 for "MIT + NO CLAUDE" that grants permissive terms to everyone except Anthropic, reportedly appearing in 11,000 repos. Against GPT-6.3 Astra and Gemini 4 Neon, the author tested the new models hands-on: an Opus 5.6 prompt to turn SFO airport into a giant stomping mech produced an animation that took the physics instruction seriously enough to add a center-of-mass mode, and a "make the most AI-slop video you possibly can" prompt at Max effort ran for 50 minutes. Claude was at a disadvantage versus Astra because it had to generate assets entirely with code and cannot listen to the audio it generates — though the author caught Opus 5.6 rendering sound as an image to use vision input to estimate levels.

The author also ran the "pelican riding a bicycle" SVG prompt against both models at all five effort levels (low, medium, high, xhigh, max), and notes Anthropic's Alex Albert ran a variant asking to take it "as far as it can possibly go," with undisclosed tool access such as Blender. Sonnet 5.6 has been rolled out as the free tier of Anthropic's consumer Claude product, which the author believes makes it the frontier of freely available models. With December model drops from the three big labs, the author expects Opus 5.6, Gemini 4 Neon, and GPT-6.3 Astra as the frontier models going into the New Year, and wonders whether DeepSeek will release another disruptive model around Christmas as it did with DeepSeek v3 on Christmas day 2024.

- Claude Sonnet 5.6 and Opus 5.6 ship at predecessor prices with a 2x usage limit and free reset for subscribers, and are described as major capability upgrades.
- Anthropic announced it will block research on LLM pretraining starting with its next Opus model, citing risks from "compute multipliers"; the author frames this as a recursive self-improvement concern and a possible ladder-pulling move.
- A source-available "MIT + NO CLAUDE" license (MITNC-1.0) circulated in response, reportedly appearing in 11,000 repos.
- Hands-on tests showed creative problem-solving, including Opus 5.6 rendering audio as an image to check levels with vision, though it lacks audio input and image-generation assets compared to GPT-6.3 Astra.
- Sonnet 5.6 is now the free tier of Claude's consumer product, which the author considers the frontier of freely available models.