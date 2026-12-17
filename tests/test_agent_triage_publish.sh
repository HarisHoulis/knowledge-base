#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PASS=0
FAIL=0

make_mocks() {
    local mock_dir="$1"
    local calls_file="$2"

    cat > "$mock_dir/git" << 'MOCKEOF'
#!/usr/bin/env bash
echo "git $*" >> "__CALLS_FILE__"
if [ "$1" = "rev-list" ]; then
    printf '%s\n' "${MOCK_COMMIT_COUNT:-0}"
    exit 0
fi
exit 0
MOCKEOF

    cat > "$mock_dir/gh" << 'MOCKEOF'
#!/usr/bin/env bash
echo "gh $*" >> "__CALLS_FILE__"
if [ "$1" = "issue" ] && [ "$2" = "view" ]; then
    case "$*" in
        *"--json labels"*) printf '%s' "${MOCK_LABELS:-}"; exit 0;;
        *"--json title"*) printf '%s' "${MOCK_TITLE:-}"; exit 0;;
    esac
fi
if [ "$1" = "pr" ] && [ "$2" = "create" ]; then
    exit 0
fi
echo "gh: unrecognized invocation: $*" >&2
exit 1
MOCKEOF

    sed -i.bak "s|__CALLS_FILE__|$calls_file|g" "$mock_dir/git" "$mock_dir/gh"
    rm -f "$mock_dir/git.bak" "$mock_dir/gh.bak"
    chmod +x "$mock_dir/git" "$mock_dir/gh"
}

test_no_commits_needs_info_exits_zero() {
    local test_dir mock_dir calls_file rc fail
    test_dir=$(mktemp -d)
    mock_dir="$test_dir/mocks"
    calls_file="$test_dir/calls"
    mkdir -p "$mock_dir"
    make_mocks "$mock_dir" "$calls_file"
    echo "body" > "$test_dir/body.md"

    set +e
    MOCK_COMMIT_COUNT=0 \
    MOCK_LABELS="in-progress,needs-info" \
    ISSUE_NUMBER=37 \
    BRANCH=opencode/schedule-test \
    BODY_FILE="$test_dir/body.md" \
        PATH="$mock_dir:$PATH" \
        bash "$SCRIPT_DIR/scripts/agent-triage-publish.sh" \
        > "$test_dir/stdout" 2> "$test_dir/stderr"
    rc=$?
    set -e

    fail=0
    [ "$rc" -eq 0 ] || { echo "  FAIL: expected exit 0, got $rc"; fail=1; }
    grep -q "git push" "$calls_file" && { echo "  FAIL: git push called for needs-info escalation"; fail=1; }
    grep -q "gh pr create" "$calls_file" && { echo "  FAIL: pr create called for needs-info escalation"; fail=1; }
    grep -q "needs-info" "$test_dir/stderr" || { echo "  FAIL: expected needs-info mention in stderr"; fail=1; }
    rm -rf "$test_dir"
    [ "$fail" -eq 0 ] || return 1
    echo "PASS: needs-info escalation exits cleanly without pushing"
}

test_no_commits_without_needs_info_fails() {
    local test_dir mock_dir calls_file rc fail
    test_dir=$(mktemp -d)
    mock_dir="$test_dir/mocks"
    calls_file="$test_dir/calls"
    mkdir -p "$mock_dir"
    make_mocks "$mock_dir" "$calls_file"
    echo "body" > "$test_dir/body.md"

    set +e
    MOCK_COMMIT_COUNT=0 \
    MOCK_LABELS="in-progress" \
    ISSUE_NUMBER=37 \
    BRANCH=opencode/schedule-test \
    BODY_FILE="$test_dir/body.md" \
        PATH="$mock_dir:$PATH" \
        bash "$SCRIPT_DIR/scripts/agent-triage-publish.sh" \
        > "$test_dir/stdout" 2> "$test_dir/stderr"
    rc=$?
    set -e

    fail=0
    [ "$rc" -eq 1 ] || { echo "  FAIL: expected exit 1 for no commits, got $rc"; fail=1; }
    grep -q "git push" "$calls_file" && { echo "  FAIL: git push called without commits"; fail=1; }
    grep -q "gh pr create" "$calls_file" && { echo "  FAIL: pr create called without commits"; fail=1; }
    rm -rf "$test_dir"
    [ "$fail" -eq 0 ] || return 1
    echo "PASS: no commits without needs-info fails"
}

test_publishes_branch_and_pr() {
    local test_dir mock_dir calls_file rc fail
    test_dir=$(mktemp -d)
    mock_dir="$test_dir/mocks"
    calls_file="$test_dir/calls"
    mkdir -p "$mock_dir"
    make_mocks "$mock_dir" "$calls_file"
    echo "PR body" > "$test_dir/body.md"

    set +e
    MOCK_COMMIT_COUNT=1 \
    MOCK_LABELS="in-progress" \
    MOCK_TITLE="Fix the thing" \
    ISSUE_NUMBER=37 \
    BRANCH=opencode/schedule-test \
    BODY_FILE="$test_dir/body.md" \
        PATH="$mock_dir:$PATH" \
        bash "$SCRIPT_DIR/scripts/agent-triage-publish.sh" \
        > "$test_dir/stdout" 2> "$test_dir/stderr"
    rc=$?
    set -e

    fail=0
    [ "$rc" -eq 0 ] || { echo "  FAIL: expected exit 0, got $rc"; fail=1; }
    grep -q "git push -u origin opencode/schedule-test" "$calls_file" || { echo "  FAIL: expected branch push"; fail=1; }
    grep -q "gh pr create --base main --head opencode/schedule-test --title Fix the thing --body-file $test_dir/body.md" "$calls_file" || { echo "  FAIL: expected gh pr create invocation"; fail=1; }
    rm -rf "$test_dir"
    [ "$fail" -eq 0 ] || return 1
    echo "PASS: publishes branch and opens PR with issue title and body file"
}

echo "=== agent-triage publish tests ==="
test_no_commits_needs_info_exits_zero && PASS=$((PASS+1)) || FAIL=$((FAIL+1))
test_no_commits_without_needs_info_fails && PASS=$((PASS+1)) || FAIL=$((FAIL+1))
test_publishes_branch_and_pr && PASS=$((PASS+1)) || FAIL=$((FAIL+1))
echo "================================"
echo "Results: $PASS passed, $FAIL failed"
[ "$FAIL" -eq 0 ] || exit 1
