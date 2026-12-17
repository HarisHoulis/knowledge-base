#!/usr/bin/env bash
set -euo pipefail

# Publish the work done by an agent-triage run:
#  1. If the agent made no commits and escalated with the needs-info label,
#     exit 0 without touching the branch or issue.
#  2. If the agent made no commits otherwise, exit 1 so the workflow marks failure.
#  3. Otherwise push the branch and open a PR using the issue title and the
#     agent's final response as the PR body.

ISSUE_NUMBER="${ISSUE_NUMBER:?ISSUE_NUMBER is required}"
BRANCH="${BRANCH:?BRANCH is required}"
BODY_FILE="${BODY_FILE:?BODY_FILE is required}"
BASE_BRANCH="main"

log() { echo "[agent-triage] publish: $*" >&2; }

has_commits() {
    [ "$(git rev-list --count "origin/$BASE_BRANCH..HEAD")" -gt 0 ]
}

has_needs_info_label() {
    local labels
    labels=$(gh issue view "$ISSUE_NUMBER" --json labels --jq '[.labels[].name] | join(",")')
    [[ ",$labels," == *",needs-info,"* ]]
}

if ! has_commits; then
    if has_needs_info_label; then
        log "agent escalated with needs-info; nothing to publish."
        exit 0
    fi
    log "agent produced no commits and no needs-info label. Failing."
    exit 1
fi

git push -u origin "$BRANCH"

title=$(gh issue view "$ISSUE_NUMBER" --json title --jq '.title')
gh pr create --base "$BASE_BRANCH" --head "$BRANCH" --title "$title" --body-file "$BODY_FILE"
