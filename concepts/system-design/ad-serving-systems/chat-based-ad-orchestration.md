---
domain: system-design
subdomain: ad-serving-systems
concept: chat-based-ad-orchestration
title: How OpenAI Built ChatGPT's Ad Stack: An Intro to Chat-Based Ad Systems
sources:
  - title: "How OpenAI Built ChatGPT's Ad Stack: An Intro to Chat-Based Ad Systems"
    url: "https://blog.bytebytego.com/p/how-openai-built-chatgpts-ad-stack"
    author: "ByteByteGo"
    date: "2026-12-14"
---

# How OpenAI Built ChatGPT's Ad Stack: An Intro to Chat-Based Ad Systems

Traditional ad systems are fixed execution graphs: normalize a query, rewrite it to match advertiser keywords, retrieve candidates from an inverted index, filter for eligibility, rank by expected value (bid × predicted click-through rate), and run an auction — all within a fraction of a second, typically using a light model to score and a heavier model to re-score the top few. The pipeline is designed ahead of time by engineers, so if retrieval returns weak candidates the system cannot go back and write a better query unless that retry was hard-coded.

Chatbots break these assumptions. There is no single message that expresses commercial intent; intent builds and shifts across turns, and some turns have no fitting moment for an ad at all. Two requirements follow: the system must distinguish current intent from stale context and spot hypothetical questions, and ad selection must run as a separate process in parallel with response generation so it can never slow down or alter the answer — if the ad isn't ready in time, the response ships without it.

OpenAI's design has three components: a stateful session that carries conversation context across turns, a set of ad tools (retrieval, relevance estimation, click prediction, eligibility, pacing and budgets, auction and pricing), and a post-trained LLM called the orchestrator. The orchestrator reads the session, decides whether a commercial need exists, writes search queries, calls tools, and reasons over the returned ads — retrying with a better query when results are weak. As Karthik Gopalratnam puts it, this turns the ad system's execution graph into an agent orchestration framework: the individual tasks remain traditional tools, but the LLM intelligence lies in how they are assembled.

A key open design question is how long old context should persist. Keeping past queries too long surfaces ads for needs the user has moved past; dropping turns too soon misses needs that still matter. The team found that in chat, earlier topics can remain relevant because people move between topics and return to them, and settled this through thousands of small-group experiments rather than intuition.

- Chat-based ads require a stateful session because commercial intent accumulates and shifts across turns rather than arriving in a single query.
- Ad selection runs on a parallel path from answer generation and must never block or modify the chatbot's response.
- A post-trained LLM orchestrator replaces the fixed execution graph, deciding when to invoke retrieval, scoring, and auction tools and retrying with better queries when candidates are weak.
- Context retention is a tunable tradeoff between showing ads for abandoned needs and missing still-active ones, resolved empirically via thousands of experiments.