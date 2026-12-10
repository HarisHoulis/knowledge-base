---
domain: ai-workflows
subdomain: coding-agents
concept: afk-engineering
title: AFK Engineering: From Terminal to Remote Agents
sources:
  - title: "AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind"
    url: "https://www.youtube.com/watch?v=GURwzKssTnk"
    author: "AI Engineer"
    date: "2026-12-09"
---

# AFK Engineering: From Terminal to Remote Agents

Ivan Leo (Google DeepMind) describes how he uses Anti-Gravity, an application built specifically around Gemini models, as an always-on, implementation-driven coding system. Because Anti-Gravity runs Gemini in the same environment the models were trained on, he argues it is a highly productive environment for daily work rather than an attempt to adapt an external tool to the model.

Leo observes that models have become capable enough to work across the entire technology stack: they can read logs and traces, inspect their own environment, run linters, open Chrome, record user interactions, write tests, create mocks, and load historical data for backtesting. Rather than reviewing every line of generated code, he asks the model to test it and provide proof of work—irrefutable evidence that it was tested and every step recorded in a production environment—which gives him more confidence in what he releases.

He argues that when a model's output seems like garbage, it is often not that the model cannot write code, but that its definition of 'good' does not match yours. The key skill is codifying your own taste: identifying what you dislike about different models' output and building those standards into your system and stack so the model does the job the way you want. He recommends investing in the process and workflow, watching for recurring friction (e.g., constantly correcting the model), and building custom tools for different purposes.

Leo jokes that everyone has rediscovered middle management, since he manages 5–10 different models at once, each with sub-agents, with Carbon working for him within 24–36 hours—even booking him a DMV appointment.

- Anti-Gravity is built specifically for Gemini and uses the same environment the models were trained on, yielding a productive daily-work setup.
- Models are now capable enough to work across the full stack—reading logs/traces, running linters, driving Chrome, writing tests and mocks—so ask for proof of work instead of reviewing every line.
- When output seems bad, the mismatch is often the model's definition of 'good' versus yours; codify your taste into your system and stack.
- Invest in the workflow: notice recurring corrections and build custom tools so models match your standards.
- Managing many models and sub-agents in parallel resembles middle management, with agents completing work within 24–36 hours.