# ADR-0013: Agent-triage workflow result handling

## Context

The agent-triage workflow migrated from the retired `anomalyco/opencode/github` action to the V2 CLI. The migration left several issues:

- The `issue_number != ''` condition was repeated on every post-claim step because a step output cannot be read from its own job's `if:`.
- `PAT_AGENT` was used for git push and for the agent's `GH_TOKEN`, although the workflow-scoped `github.token` covers `contents: write` and `issues: write`; a PAT is only required to author the PR and avoid the `GITHUB_TOKEN` PR approval gate.
- `scripts/agent-triage-publish.sh` mixed PR publishing with result classification by reading the `needs-info` label. The workflow also still carried `scripts/agent-triage-postprocess.sh`, which stripped a footer added by the retired action.
- A `needs-info` escalation is a domain outcome (label + comment + zero commits), not a process crash; `opencode run` can exit successfully without implementing the ticket.

## Decisions

- Split the workflow into `find-issue` and `triage-and-implement` jobs. The implement job has one gate: `needs.find-issue.outputs.issue_number != ''`. A failed branch creation skips later normal steps and lets `Mark failed` run.
- Classify results in an assessment step: publish only when `steps.opencode.outcome == 'success'` and commits exist. `needs-info` with zero commits is a clean escalation (exit 0, no PR, label preserved, workflow green), regardless of the process exit outcome. Any other zero-commit case, or commits produced by a failed run, exits non-zero; because `continue-on-error` masks `failure()`, the assessment step explicitly fails the job so `Mark failed` runs.
- Use `github.token` for claim/verify, git push, the agent's `gh` commands, title lookup, and failure bookkeeping. Use `PAT_AGENT` only for `gh pr create`.
- Inline the publish commands and delete `agent-triage-publish.sh`, `agent-triage-postprocess.sh`, and their tests. The postprocess script is obsolete after removing the retired action's footer.
- `Mark failed` preserves labels: it skips zero-commit issues already labeled `needs-info`, and uses `gh issue edit --add-label needs-triage --remove-label in-progress` instead of replacing all labels.
- ADR-0005's workflow-proposal rule remains unchanged: the CLI run still lacks `workflows` permission and proposes workflow diffs instead of pushing them.

## Trade-offs

- `PAT_AGENT` is still required for PR creation to keep `pull_request` CI running without manual approval.
- Green `needs-info` escalation depends on the agent labeling the issue and making no commits.
- Inlining the publish commands removes shell-level unit test coverage for push/PR creation; workflow behavior is covered by CI runs and the remaining shell tests.
- Failures in the `find-issue` job do not trigger `Mark failed`, because the workflow may not own the issue (for example, another run or human changed its labels).
