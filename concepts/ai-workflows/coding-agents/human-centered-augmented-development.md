---
domain: ai-workflows
subdomain: coding-agents
concept: human-centered-augmented-development
title: Genie Session Recap: Using Google's Antigravity to Search for Beauty
sources:
  - title: "Genie Session Recap: Using Google's Antigravity to Search for Beauty"
    url: "https://newsletter.kentbeck.com/p/genie-session-recap-using-googles"
    author: "Kent Beck"
    date: "Tue, 22 Dec 2026 02:47:32 GMT"
---

# Genie Session Recap: Using Google's Antigravity to Search for Beauty

Kent Beck reflects on a full day of augmented development that left him feeling drained and numb, noting that much of what used to nourish him when programming by hand is gone. He describes the friction of agent work: sometimes the genie is "pure magic," but other times you spend hours arguing over something you could have written by hand in five minutes, while response latency shatters flow and tempts multitasking. His framing question is whether tools could adapt to human needs rather than asking humans to give up their needs so the genie can get its needs met.

In a live Genie Session with nearly 300 participants, Beck chose a need deliberately far from an easy ROI pitch: the need to experience beauty in code. Using Google Antigravity (a December newsletter sponsor), the group examined his sixth iteration of a Rust B+ tree, originally one-shotted with Gemini Neon and tuned to beat the Rust standard library's `BTreeMap`. He picked a B+ tree as a benchmark because its external API is tiny (`get`, `put`, `delete`, range `iterate`) while its internals are full of sharp invariants and cache-line-packed raw memory.

The session used the genie to hunt for both beauty and ugliness. Beauty appeared in quarantining all `unsafe` raw-pointer math into a single `node` module, packing leaf and interior nodes to fit cache lines, fast-path leaf insertions that avoid tracking parent splits when a leaf isn't full, and a 5-word register-sized `RawCursor` wrapped by thin permission types (`LeafCursor`, `LeafCursorMut`, `OwnedLeafCursor`) so subtle boundary cases only have to be right in one place. To reduce ugliness, instead of asking the genie to lecture on aesthetics, the group asked what the ugliest code left in the codebase was; it pointed at nested inline drop-guard soup in `drop_nodes` and `clone_tree`, which was replaced with two small top-level primitives that let Rust's reverse drop order handle sequencing, then committed and pushed.

- Augmented development can be draining: agent latency breaks flow and invites multitasking, and some tasks take longer to argue about than to write by hand.
- The session framed tool design around human needs, specifically the need to experience beauty in code, rather than around ROI.
- Beauty in the Rust B+ tree came from quarantining `unsafe` into one `node` module, cache-line packing, fast-path leaf inserts, and a small `RawCursor` wrapped in thin permission types.
- Asking the genie to identify the ugliest remaining code surfaced nested drop-guard soup in `drop_nodes` and `clone_tree`, which was simplified using Rust's reverse drop order.