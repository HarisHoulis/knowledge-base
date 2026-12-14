---
domain: ai-workflows
subdomain: agent-evaluation
concept: agent-evals
title: Free Workshop: How to Evaluate an AI Agent
sources:
  - title: "Free workshop: How to Evaluate an AI Agent (Muse)"
    url: "https://blog.bytebytego.com/p/free-workshop-how-to-evaluate-an"
    author: "ByteByteGo"
    date: "2026-12-13"
---

# Free Workshop: How to Evaluate an AI Agent

ByteByteGo announces a free live workshop on evaluating AI agents, hosted with Manjeet Singh, Sr. Director of PM at Salesforce and creator of the AI Evals in Practice course. The post frames eval-writing as a core engineering and PM skill, noting that Anthropic CPO Mike Krieger calls writing evals "probably the most important thing" they can teach, and that evals now appear in Anthropic, Meta, and Google interview processes despite little formal training being available.

The 45-minute workshop (December 15, 12pm PT, on Zoom) covers three areas: defining what success and failure look like before testing an agent, verifying what the agent actually did rather than what it claimed, and ensuring the grader cannot be fooled by a convincing answer.

The post emphasizes outcome verification as the crux of agent evals: an agent can confidently report a refund went through while the payments table is unchanged. The suggested approach is to have the grader read the database and tool logs before reading any of the agent's answer, so a well-written reply with no supporting rows fails immediately.

- Writing evals is becoming a core skill for engineers and PMs, and is now part of interview processes at Anthropic, Meta, and Google
- Define success and failure criteria before testing an agent
- Grade on what the agent actually did (database state, tool logs) rather than what it said it did
- Design graders that cannot be fooled by a convincing-sounding answer