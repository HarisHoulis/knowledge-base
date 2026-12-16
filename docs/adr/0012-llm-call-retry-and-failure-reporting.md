# ADR-0012: Retry malformed LLM output and report every surviving failure

## Context

ADR-0009 and ADR-0010 fixed empty/truncated LLM output by disabling thinking and raising token caps; their disabled-thinking decision still holds, and ADR-0011 raises the audit cap to 4000. The failures that remain (#728, #738, #780, #800) are malformed JSON with `finish_reason='stop'` — e.g. `Extra data`, `Expecting ',' delimiter` — not budget starvation.

## Decisions

- Retry a call up to 2 times (3 attempts total) with a corrective message containing the parse/validation error, for both classification and audit.
- Retry and report `PARSE` and `VALIDATION` failures per entry; aggregate `REQUEST` failures.
- `NO_API_KEY` is a single run-level configuration failure, not per-entry.
- Report every surviving failure in one aggregated GitHub issue per run, with diagnostics.
- Remove the rate threshold that suppressed failure issues.
- No cross-run dedupe for LLM failure issues (audit escalation dedupe stays).
- No fuzzy JSON extraction — retry with an explicit error instead.

## Trade-offs

- A persistently failing URL will reopen/raise an issue every run; that noise is accepted over silently hiding failures.
- Occasional endpoint glitches may still exhaust the 3 attempts.
- DeepSeek supports only `json_object`, not schema-enforced output, so malformed JSON cannot be eliminated at the API level.

## Future work

Recurrence reporting instead of suppression, and fixture-based evaluation of LLM call handling.
