# ADR-0011: Audit gate fails only on material factual errors

## Context

Issues #703–#803 exposed audit exhaustion caused by the gate itself:

- **Source-parity mismatch** — the summarizer received feed metadata (title, author, etc.) but the auditor did not, so the auditor flagged valid context as fabrication.
- **Conflicting objectives** — the summarizer was told to be concise, the auditor was told to be exhaustive; any omitted detail read as a failure.
- **Real fabrications** — the LLM added names/facts from outside the source or treated transcription noise as content.
- **Audit parse errors** — malformed verdicts exhausted the loop (address in ADR-0012).
- **Two loop bugs** — a regenerated draft was not persisted, and a reclassified result was not re-audited.

## Decision

- Pass the same source metadata to both classification and audit calls.
- The content audit fails only on material factual errors: hallucination, material distortion, or omission of the central point. Ignore paraphrase, minor omissions, and transcription artifacts.
- Harden `SYSTEM_PROMPT` grounding: no outside names or facts.
- Persist the regenerated draft and re-audit a reclassified result.
- Treat `AuditFailure` as terminal (no silent pass).
- Raise audit `max_tokens` to 4000.

## Trade-offs

- A same-model, same-family verifier remains a weak gate with correlated blind spots; the audit reduces errors rather than proving truth.
- Fewer false failures means some minor inaccuracies may pass.

## Future work

Evaluate the audit gate against labelled fixtures, and consider a disjoint-family or NLI/entailment verifier per `docs/research/llm-summary-reliability-and-audit.md`.
