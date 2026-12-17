---
domain: ai-workflows
subdomain: agent-skill-evaluation
concept: agentic-skill-evaluation
title: How Uber Evaluates a Million Agentic Skill Calls Every Month
sources:
  - title: "How Uber Evaluates A Million Agentic Skill Calls Every Month"
    url: "https://blog.bytebytego.com/p/how-uber-evaluates-a-million-agentic"
    author: "ByteByteGo"
    date: "2026-12-16"
---

# How Uber Evaluates a Million Agentic Skill Calls Every Month

Uber packages reusable agent workflows as "skills" — directories containing a SKILL.md file with a name, description, and instructions, plus optional scripts and references. The marketplace grew from one skill to more than 5K in about a year, with over a million skill calls per month. Skills load progressively: the ~100-token name/description is exposed first so the agent can decide relevance, the instruction body (kept under 500 lines) loads when the skill runs, and scripts/references load only when a step needs them, keeping context costs down.

Governance is handled through a Git repository with three tiers: domain skills (team-owned, one peer approval plus CI), core skills (widely used, platform-team reviewed on every change), and always-on skills (~100 broadly useful defaults available to everyone). A CLI called aifx distributes skills across agent applications like Claude Code, Codex, and OpenCode, layering company, team, repository, and personal configuration. Discovery is supported by a "find-skills" skill that searches, downloads, and runs a suitable skill, ranked by evaluation results, usage counts, and quality scores.

Evaluation starts from a specification (goal, expected outputs, required/forbidden tool actions, target agents and models) that Skill Workshop "compiles" into SKILL.md and test prompts. A linter checks structure — numbered steps, one objective per step, concrete commands, verification before proceeding, and explicit error recovery — before behavioral evals run. Evals judge both outcome and trajectory, using a recommended mix of ~5% golden cases with mocked tools, ~80% real prompts graded on trajectory, and ~15% author-judged cases, run in clean sandboxes with LLM judges calibrated by human-annotated examples. Tests passing 70–90% of runs are often more informative than tests that always pass.

Usefulness is verified through ablation: replaying real prompts with and without the skill and having a blind judge compare answers, with uncertainty intervals and noise bands to separate real gains from run-to-run variance. For a warehouse-query skill, sessions without it made 13% more tool calls, hit six times as many tool errors, took 31% longer, and lost 87% of comparisons. Cost is tracked via OpenTelemetry hooks emitting skill, version, and invocation-source events (no prompt text or file contents), yielding 12 measures including users, retention, cost, latency, and errors; per-invocation cost is estimated from cumulative session-cost snapshots. Uber reduces overhead by delegating to worker agents on cheaper models (a tracing skill's cost per invocation fell 46%), pre-running scripts at load time, and moving repetitive polling to background agents.

- Skills are progressively loaded SKILL.md packages: ~100-token description for selection, <500-line instruction body, and on-demand scripts/references to control context cost.
- A three-tier marketplace (domain, core, always-on) with Git-based ownership and review scales quality expectations with distribution breadth.
- Evals must measure both outcome and trajectory, mixing golden cases, real prompts, and human-judged cases in clean sandboxes with human-calibrated LLM judges.
- Ablation with blind judging proves a skill's value; some skills become unnecessary as models improve and need continuous justification.
- Cost is measured via OpenTelemetry usage events and session-cost snapshots, with savings from worker agents, load-time scripts, and background polling.