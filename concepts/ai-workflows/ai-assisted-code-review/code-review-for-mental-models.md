---
domain: ai-workflows
subdomain: ai-assisted-code-review
concept: code-review-for-mental-models
title: Fighting Slop: Rethinking Code Review When AI Writes the Code
sources:
  - title: "Fighting Slop — Ankit Jain, Aviator"
    url: "https://www.youtube.com/watch?v=Hs6nyeN5-bw"
    author: "AI Engineer"
    date: "2026-12-04"
---

# Fighting Slop: Rethinking Code Review When AI Writes the Code

Ankit Jain of Aviator describes how his nine-engineer team quadrupled in size and shifted from human-written code with AI help to mostly AI-written code with human help, which broke their existing review practices. Their first attempt, AI reviewers, produced many bot comments; while bots occasionally caught real mistakes, most human comments after adoption shifted from correctness to design decisions. Their second attempt, specification-driven development (checking specs instead of diffs), failed because specs contain assumptions that go stale and, once people stopped reading code, discrepancies went unnoticed — so they returned to code reviews.

Their most useful attempt was a custom 'verification skill' that agents run before a pull request is opened, enriched with codebase-specific context. It produced better results than the generic bot and reduced mistakes, but the team still read diffs after the fact, and insights the agent surfaced were lost with the session.

Jain argues code review is not really about finding errors: citing a 2013 Microsoft study, 44% of respondents said they review for defect-finding but only 14% of comments concerned errors. Review's real purpose is building shared mental models and spreading knowledge across a team. Human review is also unreliable — quality degrades sharply past 400 lines (2006 research) — while AI-generated PRs now have a median above 600 lines, meaning diffs are an increasingly poor place to verify code.

- Code review's primary value is building shared mental models and sharing knowledge, not catching bugs — the defect-finding gap is large in practice.
- AI reviewers help somewhat but mostly add noise; after adoption, human comments shifted toward design decisions rather than correctness.
- Spec-driven review fails because specs go stale and nobody notices drift once people stop reading code.
- Pre-PR agent verification with codebase-specific context beats generic bots, but teams still read diffs and agent insights are lost per session.
- Review effectiveness collapses past ~400 lines while AI-generated PRs average over 600, making diffs a bad verification surface.