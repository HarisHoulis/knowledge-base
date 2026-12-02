---
domain: ai-workflows
subdomain: data-agents
concept: context-for-ai-agents
title: The New Job of the Data Team Is Providing Context to AI
sources:
  - title: "The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran"
    url: "https://www.youtube.com/watch?v=sMkeP2FQWbc"
    author: "AI Engineer"
    date: "2026-12-01"
---

# The New Job of the Data Team Is Providing Context to AI

George Fraser (Fivetran) argues that AI agents are now capable of much of the traditional work of data teams — writing SQL queries and creating diagrams — so the data team's job is shifting from business analytics toward providing context to AI. He provocatively claims "business analytics is dead" and that dashboards should now be called "artifacts," since much dashboard work can and should be done by AI, and short-lived dashboards become practical because they are so quick to create. The key requirement is that these artifacts still provide the right answers.

The emerging model, observed over the last six months at companies like Ramp (an agent data analyst over DBT-modeled data in Snowflake), Stripe ("Kai"), DoorDash ("Vera"), and AI labs such as OpenAI and Anthropic, is to connect AI agents to the same data stack already built to serve business intelligence. In this view, AI is the new consumer of the data stack: business systems are replicated into a warehouse or lake, modeled, and now consumed both by BI tools and by autonomous agents answering open-ended questions like "what are your top three ideas for improving pipeline conversion?"

Fraser notes that AI behaves anthropomorphically, so what makes data work well for humans also makes it work well for AI: pulling data from all business systems, consolidating it into a single database for joins, and modeling it specifically to the business. Modeling is essentially an exercise in simplification — presenting a simplified view of complex data held in systems of record.

- AI agents are good at SQL and diagrams, so data teams' new task is connecting AI to context rather than traditional business analytics
- Companies like Ramp, Stripe, DoorDash, OpenAI, and Anthropic connect AI agents to the same data stack used for BI
- AI is the new consumer of the data stack, alongside human-facing BI tools
- What makes data work well for humans (consolidation, joins, business-specific modeling) also works well for AI
- Modeling is an exercise in simplification of complex systems-of-record data