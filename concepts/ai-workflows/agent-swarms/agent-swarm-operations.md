---
domain: ai-workflows
subdomain: agent-swarms
concept: agent-swarm-operations
title: Running a Company on Agent Swarms: Security, SRE, and GTM Automation
sources:
  - title: "What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio"
    url: "https://www.youtube.com/watch?v=UexsaUJzmjg"
    author: "AI Engineer"
    date: "2026-12-12"
---

# Running a Company on Agent Swarms: Security, SRE, and GTM Automation

Karan Vaidya, co-founder and CTO of Composio, presents a case study of running a company with swarms of agents across security, SRE, go-to-market, and recruiting. He frames the current environment as a security nightmare: hundreds of new CVEs are discovered daily and major companies are breached weekly, so as CTO of a company handling credentials he needs agents watching infrastructure around the clock, even at 3 a.m. Security swarms detect new CVEs and emerging vulnerabilities, assess infrastructure health by checking for similar patterns, and call him when something suspicious appears.

Coding agents work well because the software development lifecycle provides verification and trust: a single repository holds context, tests let agents check their work, git history lets them learn from past decisions, and code review keeps a human in the loop. Extending agents company-wide is harder because work is scattered across hundreds of applications, context is lost in chats and calls, there is almost no verification, and there is no 'undo' like rolling back a commit.

Composio's swarms follow a similar cycle: a trigger (a cron job every 30 minutes or an event such as a deployment), task distribution across surfaces like DataDog logs or CloudTrail, analysis of each surface's context for vulnerabilities, attacks, logs, errors, and failure patterns, and reporting to whoever called them. He advises one agent per surface to avoid conflicts of attention, and stresses that agents' work is ultimately checked by a human, with agents flagging the right person with full context. This requires connectivity and authentication to many apps, minimal granular access control so agents cannot act beyond intent, and a firewall to protect agents themselves, since they are easy to attack.

He cites Mandiant data showing attackers now use agents: exploitation previously came 63 days after a patch release but now occurs seven days before it, 80-90% of attacks are carried out by agents, and attacks happen every four to six hours, so protection must also be agent-driven.

- Coding agents are relatively safe to run autonomously because repos, tests, git history, and code review provide verification and rollback; company-wide work lacks these safeguards.
- Agent swarms follow a trigger-distribute-analyze-report cycle, with one agent per surface (e.g., DataDog, CloudTrail) to avoid divided attention, and a human checks the final output.
- Agents need authenticated connectivity to many apps plus minimal granular access control, and they themselves need protection such as a firewall.
- Per Mandiant data cited, exploitation now occurs seven days before patch release (versus 63 days after previously), 80-90% of attacks are agent-driven, and attacks occur every four to six hours.