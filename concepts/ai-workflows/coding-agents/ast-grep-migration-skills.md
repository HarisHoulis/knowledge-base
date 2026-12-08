---
domain: ai-workflows
subdomain: coding-agents
concept: ast-grep-migration-skills
title: One Rule, One Throwaway Skill: Agent Migrations with ast-grep
sources:
  - title: "One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen's Foundry"
    url: "https://www.youtube.com/watch?v=BLXKd0IUqM8"
    author: "AI Engineer"
    date: "2026-12-07"
---

# One Rule, One Throwaway Skill: Agent Migrations with ast-grep

Justin Poehnelt describes migrating a JavaScript monorepo to Effect, a library that models success, error, and dependency (layer) states so side effects and I/O are explicit. His first attempt used a naive prompt asking the agent to read the docs, port the code, and clean it up. The result compiled and passed CI but was a mess: packages had two ways to do the same task, error throwing was dropped and absorbed by fallback layers, and a catch-all service error class abstracted everything to nothing, producing strange zero states the author no longer understood.

- Naive agent migration prompts can produce code that compiles and passes tests while silently destroying error semantics
- Adopt one approach and ban alternatives via static analysis rather than letting legacy patterns persist
- Use ast-grep rules to enumerate every offending location file by file, creating a workable list for subagents
- Split guidance into a throwaway migration skill (before/after/transition) and a separate best-practices skill describing only the target state