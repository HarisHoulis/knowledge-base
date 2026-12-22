---
domain: ai-workflows
subdomain: agentic-engineering
concept: agentic-engineering-practice
title: Fragments: December 21 — Notes on Agentic Engineering, Careers, and Production Concerns
sources:
  - title: "Fragments: December 21"
    url: "https://martinfowler.com/fragments/2026-12-21.html"
    author: "Martin Fowler"
---

# Fragments: December 21 — Notes on Agentic Engineering, Careers, and Production Concerns

Martin Fowler shares a second batch of notes from the Thoughtworks Future of Software Development Retreat in Rishikesh, covering AI safety, career entry, and what happens when agent-built software reaches production. On safety, he draws a Formula 1 analogy: engines are running full-steam ahead while consequences get little care, and while he is generally wary of regulation, he thinks something is needed given how dangerous these tools can be.

A recurring theme is the changing shape of the IT workforce. Sessions on career entry noted big Indian IT firms announcing they will not hire new graduates, though others are still hiring grads and investing in their skills. Suggested workforce shapes ranged from a column to a diamond to an hour-glass, where new grads comfortable with agents and seniors who know how to steer The Genie are valuable while the middle gets frozen out. Fowler questions whether people are conflating ability and experience, suspecting agents will place a greater premium on judgment and critical thinking. The greatest challenge is the lack of curriculum: since agentic engineering is not yet understood, there is no clear way to train people, with ideas like a teaching hospital model with thoughtful rotation plans and assessing curiosity through what people read, follow, build, and write.

On pushing agent-built software to production, participants described using AI to troubleshoot order management systems with written skills, trusting agents to gather information and recommend steps but not yet to execute them, and using LLMs for housecleaning tasks like documentation updates, log analysis, and code review. LLMs also lower the cost of building deterministic test harnesses for distributed systems, though sharing production data with externally hosted LLMs raises questions. A set of anti-patterns emerged: not trying to read all the code (shifting the bottleneck to review, making tests and formal methods matter more), not reusing harnesses or code (instead asking The Genie to build tailored versions), preferring computational systems over inferential ones where possible, watching for duplicated logic, and not forcing AI on people. Fowler pushes back on the claim that non-determinism is nothing to worry about, arguing that deterministic code with versioning provides a reproducible record that agents going directly from ambiguous specs to execution do not.

The post closes with a pointer to colleagues' post coining Hyper-Agentic Engineering, which holds that agents do all technical execution while people set intent, build the agentic machinery, and stay accountable for outcomes, and with Paul Ford's observation that LLM UIs are following a well-worn path of complexification, from a simple text box to menus full of unclear options.

- Agents shift the bottleneck from writing code to deciding what code should do and proving it works, making tests, formal methods, and harnesses central.
- The workforce may reshape around ability rather than experience, with new grads and seniors valued while the middle is squeezed, but no curriculum for agentic engineering exists yet.
- Reuse is being reconsidered: tailored harnesses and agent-generated code may replace shared libraries, though duplicated logic and maintenance costs remain risks.
- Non-determinism is not equivalent to human non-determinism: deterministic code with versioning gives a reproducible record that ambiguous-spec-to-execution does not.
- Adoption works best when people try AI tools at their own speed rather than having them forced on them.