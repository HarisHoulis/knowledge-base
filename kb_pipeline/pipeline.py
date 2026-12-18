import hashlib
import json
import logging
import re
import subprocess
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Optional, Protocol, Union

from .audit import AuditFailure, AuditResult, classification_audit, content_audit
from .config import DRAFTS_DIR, KB_PATH, OUT_OF_SCOPE, SOURCES, Source
from .fetcher import (
    ExtractionErrorCallback,
    ExtractionErrorType,
    auth_headers,
    extract_text,
    fetch_article,
    fetch_rss,
    fetch_url_text,
    fetch_youtube,
    transcript_youtube,
    verify_source_auth,
)
from .llm import ClassifyFailure, ClassifyFailureKind, classify_summarize
from .state import load_state, save_state
from .writer import promote_draft, write_draft, write_entry

logger = logging.getLogger(__name__)


MAX_RETRIES = 2


class AuditOutcome(str, Enum):
    """Terminal outcome of an audit-with-retry pass."""

    PROMOTED = "promoted"
    REJECTED = "rejected"
    ESCALATED = "escalated"


PROMOTED = AuditOutcome.PROMOTED
REJECTED = AuditOutcome.REJECTED
ESCALATED = AuditOutcome.ESCALATED


@dataclass(frozen=True)
class ExtractionFailure:
    source_id: str
    title: str
    url: str
    error_type: ExtractionErrorType


@dataclass(frozen=True)
class LLMParseFailureEntry:
    source_id: str
    title: str
    url: str
    kind: str = ClassifyFailureKind.PARSE.value
    detail: str = ""
    attempts: int = 1
    finish_reason: Optional[str] = None
    excerpt: Optional[str] = None


ClassifyResult = Union[dict[str, Any], ClassifyFailure]


class _AuditCallFailureFeedback(str):
    pass


class EscalationFn(Protocol):
    def __call__(
        self,
        url: str,
        entry_path: Path,
        feedback: str,
        *,
        errors: str = ...,
    ) -> None: ...


def _create_gh_issue(title: str, body: str, *, what: str = "escalation") -> bool:
    try:
        subprocess.run(
            ["gh", "issue", "create", "--title", title, "--body", body],
            capture_output=True,
            text=True,
            check=True,
            timeout=30,
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        logger.warning("  %s failed: %s", what, e)
        return False


def _report_extraction_failures(failures: list[ExtractionFailure]) -> None:
    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    title = f"Content extraction errors: {day} ({len(failures)} entries)"
    body = "\n".join(
        f"- **{f.source_id}** | {f.title} | {f.url} | `{f.error_type}`"
        for f in failures
    )
    if _create_gh_issue(title, body):
        logger.info("  extraction failures issue created (%d entries)", len(failures))


def _report_llm_failures(failures: list[LLMParseFailureEntry]) -> None:
    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    body = "\n".join(
        f"- **{f.source_id}** | {f.title} | {f.url} | kind={f.kind} | "
        f"error={f.detail} | attempts={f.attempts}"
        + (f" | finish_reason={f.finish_reason}" if f.finish_reason else "")
        + (f" | excerpt={f.excerpt}" if f.excerpt else "")
        for f in failures
    )
    if _create_gh_issue(f"LLM failures: {day} ({len(failures)} entries)", body):
        logger.info("  LLM failures issue created (%d entries)", len(failures))


def _notify_llm_config_failure(detail: str) -> None:
    _file_gh_issue("LLM configuration failure", detail, what="configuration")


def _build_audit_feedback_text(
    audit_results: list[tuple[str, dict[str, Any]]],
) -> str:
    lines: list[str] = []
    for audit_name, result in audit_results:
        issues = result.get("issues", [])
        if issues:
            lines.append(f"[{audit_name}]")
            for issue in issues:
                field = issue.get("field", "?")
                desc = issue.get("description", "?")
                lines.append(f"- {field}: {desc}")
            lines.append("")
    return "\n".join(lines).strip()


def _build_audit_error_text(audit_errors: list[tuple[str, str]]) -> str:
    return "\n".join(f"[{name}] {reason}" for name, reason in audit_errors).strip()


def _partition_audit_results(
    audit_results: list[tuple[str, AuditResult]],
) -> tuple[list[tuple[str, dict[str, Any]]], list[tuple[str, str]]]:
    feedback: list[tuple[str, dict[str, Any]]] = []
    errors: list[tuple[str, str]] = []
    for audit_name, result in audit_results:
        if isinstance(result, AuditFailure):
            errors.append((audit_name, result.reason))
        elif isinstance(result, dict):
            feedback.append((audit_name, result))
        else:
            errors.append((audit_name, f"unexpected audit result: {result!r}"))
    return feedback, errors


def _audit_passed(result: AuditResult) -> bool:
    return isinstance(result, dict) and bool(result.get("pass", False))


def _file_gh_issue(title: str, body: str, *, what: str) -> None:
    if _create_gh_issue(title, body, what=what):
        logger.info("  %s issue created", what)


def _audit_issue_open(url: str) -> bool:
    """Return True when an open ``Audit exhaustion`` issue body already has ``url``."""
    try:
        listing = subprocess.run(
            [
                "gh",
                "issue",
                "list",
                "--search",
                'in:title "Audit exhaustion"',
                "--state",
                "open",
                "--limit",
                "100",
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=30,
        )
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        logger.warning("  open-issue dedupe check failed: %s", e)
        return False

    for line in listing.stdout.splitlines():
        m = re.match(r"#(\d+)\tAudit exhaustion:", line.strip())
        if not m:
            continue
        try:
            view = subprocess.run(
                ["gh", "issue", "view", m.group(1), "--json", "body"],
                capture_output=True,
                text=True,
                check=True,
                timeout=30,
            )
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            logger.warning("  open-issue dedupe check failed: %s", e)
            return False
        try:
            body = json.loads(view.stdout).get("body", "")
        except json.JSONDecodeError:
            continue
        if url in body:
            return True
    return False


def _escalate_failure(
    url: str,
    entry_path: Path,
    feedback: str,
    *,
    errors: str = "",
    issue_open_fn: Callable[[str], bool] = _audit_issue_open,
) -> None:
    entry_block = f"- **Entry path:** `{entry_path}`\n- **URL:** {url}\n\n"
    if isinstance(feedback, _AuditCallFailureFeedback):
        title = f"Audit call failure: {entry_path.name}"
        body = (
            f"## Pipeline halted — audit call failed\n\n{entry_block}"
            f"### Audit error detail\n\n```\n{errors}\n```"
        )
        _file_gh_issue(title, body, what="audit call failure escalation")
        return
    if issue_open_fn(url):
        logger.info(
            "  open Audit exhaustion issue exists for %s; skipping creation", url
        )
        return
    title = f"Audit exhaustion: {entry_path.name}"
    body = (
        f"## Pipeline halted — audit retries exhausted\n\n{entry_block}"
        f"### Combined audit feedback\n\n```\n{feedback}\n```"
    )
    if errors:
        body += f"\n\n### Audit errors\n\n```\n{errors}\n```"
    _file_gh_issue(title, body, what="escalation")


def _notify_auth_failure(source_id: str, env_var: str) -> None:
    title = f"Auth failure: {source_id}"
    body = (
        f"## Pipeline skipped source due to auth failure\n\n"
        f"- **Source:** `{source_id}`\n"
        f"- **Environment variable:** `{env_var}`"
    )
    _file_gh_issue(title, body, what="auth failure notification")


def _notify_or_log_auth_failure(
    src: Source, *, dry_run: bool, notify_fn: Callable[[str, str], None]
) -> None:
    if dry_run:
        logger.info(
            "  (dry run) would file auth issue for %s (%s)",
            src.id,
            src.cookie_env_var,
        )
    else:
        notify_fn(src.id, src.cookie_env_var)


def _extract_youtube_video_id(url: str) -> Optional[str]:
    m = re.search(r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})", url)
    return m.group(1) if m else None


def _remove_draft(draft_path: Path) -> None:
    try:
        draft_path.unlink(missing_ok=True)
    except OSError:
        return
    for parent in [
        draft_path.parent,
        draft_path.parent.parent,
        draft_path.parent.parent.parent,
    ]:
        try:
            if parent != KB_PATH / DRAFTS_DIR and not any(parent.iterdir()):
                parent.rmdir()
        except OSError:
            pass


def _audit_with_retry(
    result: dict[str, Any],
    source_text: str,
    url: str,
    meta: dict[str, Any],
    draft_path: Path,
    *,
    classify_fn: Callable[..., ClassifyResult] = classify_summarize,
    ca_audit_fn: Callable[..., AuditResult] = classification_audit,
    co_audit_fn: Callable[..., AuditResult] = content_audit,
    write_draft_fn: Callable[[dict[str, Any], str], Path] = write_draft,
    promote_fn: Callable[[Path], None] = promote_draft,
    escalation_fn: EscalationFn = _escalate_failure,
) -> AuditOutcome:
    ca_passed = False
    co_passed = False
    combined_feedback: list[tuple[str, dict[str, Any]]] = []
    combined_errors: list[tuple[str, str]] = []

    for retry in range(MAX_RETRIES + 1):
        if retry > 0:
            feedback_text = _build_audit_feedback_text(combined_feedback)
            if feedback_text:
                new_result = classify_fn(
                    source_text, meta, audit_feedback=feedback_text
                )
                if not isinstance(new_result, ClassifyFailure) and new_result:
                    if new_result.get("domain") == OUT_OF_SCOPE:
                        _remove_draft(draft_path)
                        return REJECTED
                    result = new_result
                    new_draft_path = write_draft_fn(result, url)
                    if new_draft_path != draft_path:
                        _remove_draft(draft_path)
                        draft_path = new_draft_path
                    ca_passed = False

        if not ca_passed:
            ca_result = ca_audit_fn(result, source_text, meta=meta)
            ca_passed = _audit_passed(ca_result)
        if not co_passed:
            co_result = co_audit_fn(result, source_text, meta=meta)
            co_passed = _audit_passed(co_result)

        if ca_passed and co_passed:
            promote_fn(draft_path)
            return PROMOTED
        pending: list[tuple[str, AuditResult]] = []
        if not ca_passed:
            pending.append(("Classification", ca_result))
        if not co_passed:
            pending.append(("Content", co_result))
        combined_feedback, combined_errors = _partition_audit_results(pending)
        if combined_errors:
            all_errors = _build_audit_error_text(combined_errors)
            escalation_fn(
                url, draft_path, _AuditCallFailureFeedback(), errors=all_errors
            )
            return ESCALATED
        if retry < MAX_RETRIES:
            logger.info(
                "  retry %d/%d: %d audit(s) failing",
                retry + 1,
                MAX_RETRIES,
                len(combined_feedback),
            )
    logger.warning("  audit exhausted after %d retries for %s", MAX_RETRIES, url)
    all_feedback = _build_audit_feedback_text(combined_feedback)
    escalation_fn(url, draft_path, all_feedback)
    return ESCALATED


def run_pipeline(
    dry_run: bool = False,
    limit: Optional[int] = None,
    audit: bool = False,
    sources: Optional[list[Source]] = None,
    *,
    transcript_fn: Callable[[str], str] = transcript_youtube,
    fetch_url_text_fn: Callable[[str], str] = fetch_url_text,
    fetch_article_fn: Callable[
        [str, dict[str, str], Optional[ExtractionErrorCallback]], str
    ] = fetch_article,
    notify_fn: Callable[[str, str], None] = _notify_auth_failure,
    classify_fn: Callable[..., ClassifyResult] = classify_summarize,
    report_fn: Callable[[list[ExtractionFailure]], None] = _report_extraction_failures,
    llm_report_fn: Callable[[list[LLMParseFailureEntry]], None] = _report_llm_failures,
) -> dict[str, int]:
    sources = sources or SOURCES
    state = load_state()
    processed: set[str] = set(state["processed_hashes"])
    stats = {
        "sources": 0,
        "seen": 0,
        "written": 0,
        "skipped": 0,
        "failed": 0,
        "llm_failed": 0,
    }
    failures: list[ExtractionFailure] = []
    llm_failures: list[LLMParseFailureEntry] = []
    config_failure: Optional[str] = None

    for src in sources:
        logger.info("[%s]", src.id)
        if src.cookie_env_var and not verify_source_auth(src):
            logger.warning(
                "  auth check failed for %s (%s); skipping source",
                src.id,
                src.cookie_env_var,
            )
            _notify_or_log_auth_failure(src, dry_run=dry_run, notify_fn=notify_fn)
            continue
        entries = fetch_rss(src) if src.type == "rss" else fetch_youtube(src)
        logger.info("  %d in feed", len(entries))
        stats["sources"] += 1

        count = 0
        for entry in entries:
            if limit and count >= limit:
                break
            stats["seen"] += 1

            url = entry.get("link", "")
            h = hashlib.sha256(url.encode()).hexdigest()[:16]
            if h in processed:
                stats["skipped"] += 1
                continue

            text = ""
            failure_type: Optional[ExtractionErrorType] = None

            def record_failure_type(ftype: ExtractionErrorType) -> None:
                nonlocal failure_type
                failure_type = ftype

            if src.type == "youtube":
                video_id = _extract_youtube_video_id(url)
                if video_id:
                    text = transcript_fn(video_id)
            elif src.cookie_env_var:
                headers = auth_headers(src)
                text = fetch_article_fn(url, headers, record_failure_type)
                if not text:
                    if failure_type is not None:
                        failures.append(
                            ExtractionFailure(
                                src.id,
                                entry.get("title", ""),
                                url,
                                failure_type,
                            )
                        )
                        logger.warning(
                            "  auth article extract %s for %s (%s): %s",
                            failure_type,
                            src.id,
                            src.cookie_env_var,
                            url,
                        )
                    else:
                        logger.warning(
                            "  auth fetch failed for %s (%s): %s",
                            src.id,
                            src.cookie_env_var,
                            url,
                        )
                    break

            if not text and not src.cookie_env_var:
                content = ""
                if entry.get("content"):
                    content = entry["content"][0].get("value", "")
                if not content:
                    content = entry.get("summary", "")
                if not content:
                    logger.info(
                        "  skipping (no content): %s", entry.get("title", "")[:60]
                    )
                    stats["skipped"] += 1
                    continue
                text = extract_text(content, on_error=record_failure_type)

            if (
                (not text or len(text) < 200)
                and src.type != "youtube"
                and not src.cookie_env_var
            ):
                link_url = entry.get("link", "")
                if link_url:
                    logger.info("  link fallback for: %s", entry.get("title", "")[:60])
                    fetched = fetch_url_text_fn(link_url)
                    if fetched:
                        text = fetched
                    else:
                        logger.info(
                            "  link fallback failed for: %s",
                            entry.get("title", "")[:60],
                        )

            if not text or len(text) < 200:
                if not text and failure_type is not None:
                    failures.append(
                        ExtractionFailure(
                            src.id, entry.get("title", ""), url, failure_type
                        )
                    )
                logger.info("  skipping (too short): %s", entry.get("title", "")[:60])
                stats["skipped"] += 1
                continue

            title = entry.get("title", "")
            result = classify_fn(text, entry)
            if isinstance(result, ClassifyFailure):
                if result.kind is ClassifyFailureKind.NO_API_KEY:
                    stats["skipped"] += 1
                    config_failure = config_failure or result.detail or "no API key"
                    logger.info("  skipping (LLM %s): %s", result.kind.value, url)
                    continue
                stats["llm_failed"] += 1
                llm_failures.append(
                    LLMParseFailureEntry(
                        src.id,
                        title,
                        url,
                        result.kind.value,
                        result.detail,
                        result.attempts,
                        result.finish_reason,
                        result.excerpt,
                    )
                )
                logger.warning("  [!] LLM %s: %s %s", result.kind.value, title, url)
                continue

            if result.get("domain") == OUT_OF_SCOPE:
                logger.info(
                    "  skipping (out-of-scope): %s", entry.get("title", "")[:60]
                )
                stats["skipped"] += 1
                if not dry_run:
                    processed.add(h)
                count += 1
                continue

            if dry_run:
                logger.info(
                    "  would write: %s/%s/%s.md",
                    result.get("domain"),
                    result.get("subdomain"),
                    result.get("concept"),
                )
                if audit:
                    logger.info(
                        "  would audit and promote to concepts/%s/%s/%s.md",
                        result.get("domain"),
                        result.get("subdomain"),
                        result.get("concept"),
                    )
            elif audit:
                draft_path = write_draft(result, url)
                outcome = _audit_with_retry(result, text, url, entry, draft_path)
                if outcome == REJECTED:
                    logger.info("  rejected (out-of-scope): %s", url)
                elif outcome == ESCALATED:
                    logger.warning("  audit exhausted for %s", url)
            else:
                write_entry(result, url)

            if not dry_run:
                processed.add(h)

            stats["written"] += 1
            count += 1
            time.sleep(0.5)

    if not dry_run:
        state["processed_hashes"] = list(processed)
        save_state(state)

    stats["failed"] = len(failures)
    if not dry_run:
        if failures:
            report_fn(failures)
        if llm_failures:
            llm_report_fn(llm_failures)
        if config_failure is not None:
            _notify_llm_config_failure(config_failure)

    return stats
