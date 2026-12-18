import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional
from unittest.mock import MagicMock

import pytest

from kb_pipeline.audit import AuditFailure, AuditResult
from kb_pipeline.config import SOURCES, Source
from kb_pipeline.llm import ClassifyFailure, ClassifyFailureKind

SAMPLE_TEXT = "some source text"
SAMPLE_URL = "https://example.com/article"
SAMPLE_META: dict[str, Any] = {"title": "Test", "link": SAMPLE_URL}
SAMPLE_DRAFT = Path("/tmp/drafts/test.md")
SAMPLE_RESULT: dict[str, Any] = {
    "domain": "a",
    "subdomain": "b",
    "concept": "c",
    "summary": "test",
    "key_points": [],
}


def stub_audit_pass(
    data: Any, source_text: str, *, meta: Optional[dict[str, Any]] = None
) -> AuditResult:
    return {"pass": True}


def stub_audit_fail(
    data: Any, source_text: str, *, meta: Optional[dict[str, Any]] = None
) -> AuditResult:
    return {
        "pass": False,
        "issues": [{"field": "summary", "description": "test issue"}],
    }


def stub_audit_error(
    data: Any, source_text: str, *, meta: Optional[dict[str, Any]] = None
) -> AuditResult:
    return AuditFailure("audit call broke")


def stub_audit_none(
    data: Any, source_text: str, *, meta: Optional[dict[str, Any]] = None
) -> Any:
    return None


def stub_classify_ok(
    text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
) -> dict[str, Any]:
    return dict(SAMPLE_RESULT)


def stub_classify_fail(
    text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
) -> ClassifyFailure:
    return ClassifyFailure(ClassifyFailureKind.PARSE, "parse failed")


def stub_classify_request_fail(
    text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
) -> ClassifyFailure:
    return ClassifyFailure(ClassifyFailureKind.REQUEST, "connection reset")


def stub_classify_validation_fail(
    text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
) -> ClassifyFailure:
    return ClassifyFailure(
        ClassifyFailureKind.VALIDATION,
        "missing 'domain'",
        attempts=3,
        finish_reason="stop",
        usage={"completion_tokens": 12},
        excerpt='{"subdomain": "b"}',
    )


def stub_classify_no_key(
    text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
) -> ClassifyFailure:
    return ClassifyFailure(ClassifyFailureKind.NO_API_KEY, "LLM_API_KEY not set")


def make_one_failure_classify() -> Any:
    calls = 0

    def one_failure_classify(
        text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
    ) -> Any:
        nonlocal calls
        calls += 1
        if calls == 1:
            return ClassifyFailure(ClassifyFailureKind.PARSE, "parse failed")
        return dict(SAMPLE_RESULT)

    return one_failure_classify


class CountedAuditStub:
    def __init__(self, *results: AuditResult) -> None:
        self.results = list(results)
        self.call_count = 0

    def __call__(
        self,
        data: Any,
        source_text: str,
        *,
        meta: Optional[dict[str, Any]] = None,
    ) -> AuditResult:
        idx = (
            self.call_count
            if self.call_count < len(self.results)
            else len(self.results) - 1
        )
        self.call_count += 1
        return self.results[idx]


class TrackingClassify:
    def __init__(self, result: Optional[dict[str, Any]] = None) -> None:
        self.calls: list[Optional[str]] = []
        self._result = result if result is not None else dict(SAMPLE_RESULT)

    def __call__(
        self,
        text: str,
        meta: dict[str, Any],
        audit_feedback: Optional[str] = None,
    ) -> dict[str, Any]:
        self.calls.append(audit_feedback)
        return self._result


def make_escalation_stub() -> tuple[list[tuple[str, Path, str, str]], Any]:
    calls: list[tuple[str, Path, str, str]] = []

    def stub(url: str, entry_path: Path, feedback: str, errors: str = "") -> None:
        calls.append((url, entry_path, feedback, errors))

    return calls, stub


def make_promote_stub() -> tuple[list[Path], Any]:
    calls: list[Path] = []

    def stub(draft_path: Path) -> None:
        calls.append(draft_path)

    return calls, stub


def make_write_stub(
    path: Path = SAMPLE_DRAFT,
) -> tuple[list[tuple[dict[str, Any], str]], Any]:
    calls: list[tuple[dict[str, Any], str]] = []

    def stub(result: dict[str, Any], url: str) -> Path:
        calls.append((result, url))
        return path

    return calls, stub


def make_changed_draft_paths(
    tmp_path: Path,
) -> tuple[Path, Path, dict[str, Any]]:
    old_draft = tmp_path / "drafts" / "b" / "c.md"
    old_draft.parent.mkdir(parents=True)
    old_draft.write_text("old draft")
    new_draft = tmp_path / "drafts" / "x" / "y.md"
    new_draft.parent.mkdir(parents=True)
    new_result = dict(SAMPLE_RESULT, domain="x", subdomain="y", concept="z")
    return old_draft, new_draft, new_result


@dataclass
class ChangedDraftRetry:
    outcome: Any
    new_result: dict[str, Any]
    writes: list[tuple[dict[str, Any], str]]
    promote_calls: list[Path]
    esc_calls: list[tuple[str, Path, str, str]]
    old_draft: Path
    new_draft: Path


def run_changed_draft_retry(
    tmp_path: Path,
    *,
    ca_audit_fn: Callable[..., AuditResult],
    co_audit_fn: Callable[..., AuditResult],
) -> ChangedDraftRetry:
    from kb_pipeline.pipeline import _audit_with_retry

    old_draft, new_draft, new_result = make_changed_draft_paths(tmp_path)
    writes, write_fn = make_write_stub(new_draft)
    promote_calls, promote_fn = make_promote_stub()
    esc_calls, esc_fn = make_escalation_stub()
    outcome = _audit_with_retry(
        SAMPLE_RESULT,
        SAMPLE_TEXT,
        SAMPLE_URL,
        SAMPLE_META,
        old_draft,
        classify_fn=lambda text, meta, audit_feedback=None: dict(new_result),
        ca_audit_fn=ca_audit_fn,
        co_audit_fn=co_audit_fn,
        promote_fn=promote_fn,
        write_draft_fn=write_fn,
        escalation_fn=esc_fn,
    )
    return ChangedDraftRetry(
        outcome=outcome,
        new_result=new_result,
        writes=writes,
        promote_calls=promote_calls,
        esc_calls=esc_calls,
        old_draft=old_draft,
        new_draft=new_draft,
    )


class TestAuditWithRetry:
    def test_all_audits_pass_first_try(self) -> None:
        from kb_pipeline.pipeline import (
            PROMOTED,
            _audit_with_retry,
        )

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=stub_classify_ok,
            ca_audit_fn=stub_audit_pass,
            co_audit_fn=stub_audit_pass,
            promote_fn=promote_fn,
            escalation_fn=esc_fn,
        )

        assert ok == PROMOTED
        assert promote_calls == [SAMPLE_DRAFT]
        assert esc_calls == []

    def test_forwards_meta_to_both_audits(self) -> None:
        from kb_pipeline.pipeline import PROMOTED, _audit_with_retry

        meta = {
            "title": "Test Talk",
            "author": "Jane Doe",
            "link": SAMPLE_URL,
            "published": "2026-01-02",
        }
        ca_metas: list[Optional[dict[str, Any]]] = []
        co_metas: list[Optional[dict[str, Any]]] = []

        def make_capture(
            metas: list[Optional[dict[str, Any]]],
        ) -> Callable[..., AuditResult]:
            def capture(
                data: Any,
                source_text: str,
                *,
                meta: Optional[dict[str, Any]] = None,
            ) -> AuditResult:
                metas.append(meta)
                return {"pass": True}

            return capture

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            meta,
            SAMPLE_DRAFT,
            classify_fn=stub_classify_ok,
            ca_audit_fn=make_capture(ca_metas),
            co_audit_fn=make_capture(co_metas),
            promote_fn=promote_fn,
            escalation_fn=esc_fn,
        )

        assert ok == PROMOTED
        assert ca_metas == [meta]
        assert co_metas == [meta]
        assert promote_calls == [SAMPLE_DRAFT]
        assert esc_calls == []

    def test_content_fails_once_then_passes(self) -> None:
        from kb_pipeline.pipeline import (
            PROMOTED,
            _audit_with_retry,
        )

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        _, write_fn = make_write_stub()
        co_stub = CountedAuditStub(
            {
                "pass": False,
                "issues": [{"field": "summary", "description": "wrong summary"}],
            },
            {"pass": True},
        )

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=stub_classify_ok,
            ca_audit_fn=stub_audit_pass,
            co_audit_fn=co_stub,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert ok == PROMOTED
        assert promote_calls == [SAMPLE_DRAFT]
        assert esc_calls == []
        assert co_stub.call_count == 2

    def test_retry_rewrites_draft_and_promotes_latest_path(self, tmp_path) -> None:
        from kb_pipeline.pipeline import PROMOTED

        ca_seen: list[dict[str, Any]] = []

        def capture_ca(
            data: Any,
            source_text: str,
            *,
            meta: Optional[dict[str, Any]] = None,
        ) -> AuditResult:
            ca_seen.append(data)
            return {"pass": True}

        co_stub = CountedAuditStub(
            {
                "pass": False,
                "issues": [{"field": "summary", "description": "wrong summary"}],
            },
            {"pass": True},
        )
        result = run_changed_draft_retry(
            tmp_path,
            ca_audit_fn=capture_ca,
            co_audit_fn=co_stub,
        )

        assert result.outcome == PROMOTED
        assert result.writes == [(result.new_result, SAMPLE_URL)]
        assert ca_seen == [SAMPLE_RESULT, result.new_result]
        assert co_stub.call_count == 2
        assert result.promote_calls == [result.new_draft]
        assert result.esc_calls == []
        assert not result.old_draft.exists()

    def test_retry_escalates_with_latest_draft_path(self, tmp_path) -> None:
        from kb_pipeline.pipeline import ESCALATED

        result = run_changed_draft_retry(
            tmp_path,
            ca_audit_fn=stub_audit_fail,
            co_audit_fn=stub_audit_fail,
        )

        assert result.outcome == ESCALATED
        assert result.writes == [
            (result.new_result, SAMPLE_URL),
            (result.new_result, SAMPLE_URL),
        ]
        assert result.promote_calls == []
        assert result.esc_calls == [
            (
                SAMPLE_URL,
                result.new_draft,
                "[Classification]\n- summary: test issue\n\n"
                "[Content]\n- summary: test issue",
                "",
            )
        ]
        assert not result.old_draft.exists()

    def test_failed_retry_result_does_not_rewrite_draft(self) -> None:
        from kb_pipeline.pipeline import ESCALATED, _audit_with_retry

        writes, write_fn = make_write_stub()
        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()

        outcome = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=lambda *args, **kwargs: ClassifyFailure(
                ClassifyFailureKind.PARSE, "parse failed"
            ),
            ca_audit_fn=stub_audit_pass,
            co_audit_fn=stub_audit_fail,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert outcome == ESCALATED
        assert writes == []
        assert promote_calls == []
        assert esc_calls == [
            (
                SAMPLE_URL,
                SAMPLE_DRAFT,
                "[Content]\n- summary: test issue",
                "",
            )
        ]

    def test_classification_fails_once_then_passes(self) -> None:
        from kb_pipeline.pipeline import (
            PROMOTED,
            _audit_with_retry,
        )

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        _, write_fn = make_write_stub()
        ca_stub = CountedAuditStub(
            {
                "pass": False,
                "issues": [{"field": "domain", "description": "wrong domain"}],
            },
            {"pass": True},
        )

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=stub_classify_ok,
            ca_audit_fn=ca_stub,
            co_audit_fn=stub_audit_pass,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert ok == PROMOTED
        assert promote_calls == [SAMPLE_DRAFT]
        assert esc_calls == []
        assert ca_stub.call_count == 2

    def test_retry_reclassifies_and_reaudits_both_audits(self) -> None:
        from kb_pipeline.pipeline import (
            PROMOTED,
            _audit_with_retry,
        )

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        writes, write_fn = make_write_stub()
        ca_stub = CountedAuditStub({"pass": True})
        co_stub = CountedAuditStub(
            {
                "pass": False,
                "issues": [{"field": "summary", "description": "wrong summary"}],
            },
            {"pass": True},
        )

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=stub_classify_ok,
            ca_audit_fn=ca_stub,
            co_audit_fn=co_stub,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert ok == PROMOTED
        assert writes == [(SAMPLE_RESULT, SAMPLE_URL)]
        assert promote_calls == [SAMPLE_DRAFT]
        assert ca_stub.call_count == 2
        assert co_stub.call_count == 2

    def test_always_fails_escalates(self) -> None:
        from kb_pipeline.pipeline import (
            ESCALATED,
            _audit_with_retry,
        )

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        _, write_fn = make_write_stub()

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=stub_classify_ok,
            ca_audit_fn=stub_audit_fail,
            co_audit_fn=stub_audit_fail,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert ok == ESCALATED
        assert promote_calls == []
        assert len(esc_calls) == 1
        esc_url, esc_path, esc_feedback, esc_errors = esc_calls[0]
        assert esc_url == SAMPLE_URL
        assert esc_path == SAMPLE_DRAFT
        assert esc_feedback == (
            "[Classification]\n- summary: test issue\n\n"
            "[Content]\n- summary: test issue"
        )
        assert esc_errors == ""

    def test_audit_failure_counts_as_not_passed_and_records_error(self) -> None:
        from kb_pipeline.pipeline import ESCALATED, _audit_with_retry

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        classify = TrackingClassify()
        ca_stub = CountedAuditStub(AuditFailure("audit call broke"))
        co_stub = CountedAuditStub(AuditFailure("audit call broke"))

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=classify,
            ca_audit_fn=ca_stub,
            co_audit_fn=co_stub,
            promote_fn=promote_fn,
            escalation_fn=esc_fn,
        )

        assert ok == ESCALATED
        assert promote_calls == []
        assert classify.calls == []
        assert ca_stub.call_count == 1
        assert co_stub.call_count == 1
        assert len(esc_calls) == 1
        _, _, feedback, errors = esc_calls[0]
        assert feedback == ""
        assert errors == (
            "[Classification] audit call broke\n[Content] audit call broke"
        )

    def test_unexpected_audit_result_is_treated_as_error(self) -> None:
        from kb_pipeline.pipeline import ESCALATED, _audit_with_retry

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        classify = TrackingClassify()

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=classify,
            ca_audit_fn=stub_audit_none,
            co_audit_fn=stub_audit_none,
            promote_fn=promote_fn,
            escalation_fn=esc_fn,
        )

        assert ok == ESCALATED
        assert classify.calls == []
        _, _, feedback, errors = esc_calls[0]
        assert feedback == ""
        assert errors == (
            "[Classification] unexpected audit result: None\n"
            "[Content] unexpected audit result: None"
        )

    def test_genuine_rejection_reclassifies_with_issues_only_feedback(self) -> None:
        from kb_pipeline.pipeline import ESCALATED, _audit_with_retry

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        classify = TrackingClassify()
        _, write_fn = make_write_stub()

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=classify,
            ca_audit_fn=stub_audit_fail,
            co_audit_fn=stub_audit_pass,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert ok == ESCALATED
        expected = "[Classification]\n- summary: test issue"
        assert classify.calls == [expected, expected]
        _, _, feedback, errors = esc_calls[0]
        assert errors == ""
        assert feedback == expected

    def test_mixed_failure_and_error_escalates_without_retry(self) -> None:
        from kb_pipeline.pipeline import ESCALATED, _audit_with_retry

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        classify = TrackingClassify()
        _, write_fn = make_write_stub()
        ca_stub = CountedAuditStub(AuditFailure("audit call broke"))
        co_stub = CountedAuditStub(
            {
                "pass": False,
                "issues": [{"field": "summary", "description": "test issue"}],
            }
        )

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=classify,
            ca_audit_fn=ca_stub,
            co_audit_fn=co_stub,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert ok == ESCALATED
        assert classify.calls == []
        assert ca_stub.call_count == 1
        assert co_stub.call_count == 1
        _, _, feedback, errors = esc_calls[0]
        assert feedback == ""
        assert errors == "[Classification] audit call broke"

    def test_max_retries_is_two(self) -> None:
        from kb_pipeline.pipeline import (
            ESCALATED,
            _audit_with_retry,
        )

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        _, write_fn = make_write_stub()
        co_stub = CountedAuditStub(
            {
                "pass": False,
                "issues": [{"field": "summary", "description": "still wrong"}],
            },
            {
                "pass": False,
                "issues": [{"field": "summary", "description": "still wrong 2"}],
            },
        )

        ok = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            classify_fn=stub_classify_ok,
            ca_audit_fn=stub_audit_pass,
            co_audit_fn=co_stub,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert ok == ESCALATED
        assert promote_calls == []
        assert len(esc_calls) == 1
        # initial + 2 retries = 3 calls, but the stub passes after exhausting
        assert co_stub.call_count == 3  # initial + retry 1 + retry 2


class TestAuditRerollToOutOfScope:
    def test_reroll_out_of_scope_rejects_and_removes_draft(self, tmp_path) -> None:
        from kb_pipeline.config import OUT_OF_SCOPE
        from kb_pipeline.pipeline import REJECTED, _audit_with_retry

        (tmp_path / "sentinel").write_text("keep tmp_path alive")
        draft = tmp_path / "drafts" / "b" / "c.md"
        draft.parent.mkdir(parents=True)
        draft.write_text("draft body")

        promote_calls, promote_fn = make_promote_stub()
        esc_calls, esc_fn = make_escalation_stub()
        writes, write_fn = make_write_stub()

        def reroll_out_of_scope(
            text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
        ) -> dict[str, Any]:
            return dict(SAMPLE_RESULT, domain=OUT_OF_SCOPE)

        outcome = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            draft,
            classify_fn=reroll_out_of_scope,
            ca_audit_fn=stub_audit_pass,
            co_audit_fn=stub_audit_fail,
            promote_fn=promote_fn,
            write_draft_fn=write_fn,
            escalation_fn=esc_fn,
        )

        assert outcome == REJECTED
        assert writes == []
        assert promote_calls == []
        assert esc_calls == []
        assert not draft.exists()
        assert not (tmp_path / "drafts" / "b").exists()


class TestExtractYoutubeVideoId:
    def test_watch_url(self) -> None:
        from kb_pipeline.pipeline import _extract_youtube_video_id

        assert (
            _extract_youtube_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
            == "dQw4w9WgXcQ"
        )

    def test_short_url(self) -> None:
        from kb_pipeline.pipeline import _extract_youtube_video_id

        assert (
            _extract_youtube_video_id("https://youtu.be/dQw4w9WgXcQ") == "dQw4w9WgXcQ"
        )

    def test_with_query_params(self) -> None:
        from kb_pipeline.pipeline import _extract_youtube_video_id

        assert (
            _extract_youtube_video_id(
                "https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=30s"
            )
            == "dQw4w9WgXcQ"
        )

    def test_non_youtube_url(self) -> None:
        from kb_pipeline.pipeline import _extract_youtube_video_id

        assert _extract_youtube_video_id("https://example.com/article") is None

    def test_empty_url(self) -> None:
        from kb_pipeline.pipeline import _extract_youtube_video_id

        assert _extract_youtube_video_id("") is None

    def test_invalid_video_id_length(self) -> None:
        from kb_pipeline.pipeline import _extract_youtube_video_id

        assert (
            _extract_youtube_video_id("https://www.youtube.com/watch?v=invalid") is None
        )


SHORT_CONTENT = "<p>Read it at code.cash.app/...</p>"


class TestRunPipelineLinkFallback:
    def test_rss_short_content_falls_back_to_link(self):
        from kb_pipeline.pipeline import run_pipeline

        fixture = Path(__file__).parent / "fixtures" / "redirect-rss.xml"
        source = Source(id="test", type="rss", url=str(fixture))

        def stub_fetch_url(url: str) -> str:
            if "real-article" in url:
                return (
                    "This is the full article content with enough text to pass the 200 "
                    "character threshold for classification. " * 10
                )
            return ""

        stats = run_pipeline(
            dry_run=True,
            sources=[source],
            fetch_url_text_fn=stub_fetch_url,
            classify_fn=stub_classify_ok,
        )

        assert stats["written"] == 1

    def test_rss_short_content_link_fails_skips_gracefully(self, caplog):
        from kb_pipeline.pipeline import run_pipeline

        caplog.set_level("INFO")
        fixture = Path(__file__).parent / "fixtures" / "redirect-rss.xml"
        source = Source(id="test", type="rss", url=str(fixture))

        def stub_fetch_url(url: str) -> str:
            return ""

        stats = run_pipeline(
            dry_run=True,
            sources=[source],
            fetch_url_text_fn=stub_fetch_url,
        )

        assert stats["skipped"] >= 1
        assert "link fallback" in caplog.text

    def test_link_fallback_uses_fetched_markdown_directly(self):
        from kb_pipeline.pipeline import run_pipeline

        fixture = Path(__file__).parent / "fixtures" / "redirect-rss.xml"
        source = Source(id="test", type="rss", url=str(fixture))

        raw_html = (
            "<html><body><p>full article content here</p>" * 30 + "</body></html>"
        )

        received: list[str] = []

        def capturing_classify(
            text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
        ) -> dict[str, Any]:
            received.append(text)
            return dict(SAMPLE_RESULT)

        def stub_fetch_url(url: str) -> str:
            return raw_html

        run_pipeline(
            dry_run=True,
            sources=[source],
            fetch_url_text_fn=stub_fetch_url,
            classify_fn=capturing_classify,
        )

        assert received == [raw_html]

    def test_youtube_short_content_no_fallback(self, monkeypatch):
        from kb_pipeline.pipeline import run_pipeline

        def mock_fetch(src):
            from feedparser import FeedParserDict

            return [
                FeedParserDict(
                    {
                        "link": "https://www.youtube.com/watch?v=test123",
                        "title": "Test Video",
                    }
                )
            ]

        monkeypatch.setattr("kb_pipeline.pipeline.fetch_youtube", mock_fetch)

        source = Source(
            id="test",
            type="youtube",
            url="https://www.youtube.com/feeds/videos.xml?channel_id=UC_test",
        )

        def stub_transcript(video_id: str) -> str:
            return "short"

        fetch_calls: list[str] = []

        def stub_fetch_url(url: str) -> str:
            fetch_calls.append(url)
            return "should not be called"

        stats = run_pipeline(
            dry_run=True,
            sources=[source],
            transcript_fn=stub_transcript,
            fetch_url_text_fn=stub_fetch_url,
        )

        assert fetch_calls == []
        assert stats["skipped"] >= 1

    def test_normal_content_no_fallback(self):
        from kb_pipeline.pipeline import run_pipeline

        fixture = Path(__file__).parent / "fixtures" / "plain-rss.xml"
        source = Source(id="test", type="rss", url=str(fixture))

        fetch_calls: list[str] = []

        def stub_fetch_url(url: str) -> str:
            fetch_calls.append(url)
            return ""

        stats = run_pipeline(
            dry_run=True,
            sources=[source],
            fetch_url_text_fn=stub_fetch_url,
            classify_fn=stub_classify_ok,
        )

        assert fetch_calls == []
        assert stats["written"] == 1


class TestRunPipelineOutOfScope:
    def test_out_of_scope_skip_writes_nothing_and_marks_url_processed(
        self, monkeypatch, caplog
    ) -> None:
        from kb_pipeline.config import OUT_OF_SCOPE
        from kb_pipeline.pipeline import run_pipeline

        fixture = Path(__file__).parent / "fixtures" / "plain-rss.xml"
        source = Source(id="test", type="rss", url=str(fixture))

        def out_of_scope_classify(
            text: str, meta: dict[str, Any], audit_feedback: Optional[str] = None
        ) -> dict[str, Any]:
            return dict(SAMPLE_RESULT, domain=OUT_OF_SCOPE)

        def boom_write(*args: Any, **kwargs: Any) -> None:
            raise AssertionError("no file write expected for out-of-scope content")

        saved: list[dict[str, Any]] = []
        monkeypatch.setattr("kb_pipeline.pipeline.write_entry", boom_write)
        monkeypatch.setattr("kb_pipeline.pipeline.write_draft", boom_write)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.save_state", lambda state: saved.append(state)
        )
        caplog.set_level("INFO")

        stats = run_pipeline(
            dry_run=False,
            sources=[source],
            fetch_url_text_fn=lambda url: "",
            classify_fn=out_of_scope_classify,
        )

        assert stats["skipped"] == 1
        assert stats["written"] == 0
        assert "skipping (out-of-scope)" in caplog.text
        assert len(saved) == 1
        assert len(saved[0]["processed_hashes"]) == 1


class TestRunPipelineWithTranscript:
    def test_rss_source_does_not_call_transcript(self) -> None:
        from kb_pipeline.pipeline import run_pipeline

        calls: list[str] = []

        def spy_transcript(video_id: str) -> str:
            calls.append(video_id)
            return ""

        fixture = Path(__file__).parent / "fixtures" / "simple-rss.xml"
        source = Source(id="test", type="rss", url=str(fixture))

        stats = run_pipeline(
            dry_run=True, sources=[source], transcript_fn=spy_transcript
        )

        assert calls == [], "transcript_fn should not be called for RSS sources"
        assert stats["sources"] == 1


def test_source_cookie_env_var_defaults_to_empty() -> None:
    source = Source(id="x", type="rss")
    assert source.cookie_env_var == ""


def test_existing_sources_instantiate_without_error() -> None:
    assert len(SOURCES) > 0
    for s in SOURCES:
        assert isinstance(s, Source)
        assert isinstance(s.id, str) and s.id


def test_all_current_sources_migrate_with_selectors() -> None:
    expected = {
        "jake-wharton": {"url": "https://jakewharton.com/atom.xml"},
        "manuel-vivo": {"url": "https://medium.com/feed/@manuelvicnt"},
        "martin-fowler": {"url": "https://martinfowler.com/feed.atom"},
        "simon-willison": {"url": "https://simonwillison.net/atom/everything/"},
        "kent-beck": {"url": "https://kentbeck.substack.com/feed"},
        "charity-majors": {"url": "https://charity.wtf/feed/"},
        "john-ousterhout": {"playlist": "PLrw6a1wE39_tb2fErI4-WkMbsvGQk9_UB"},
        "gilded-rose": {"playlist": "PL1ssMPpyqociJNwykAOB9_KEZVW7BW7m2"},
        "ai-engineer": {"channel": "UCLKPca3kwwd-B59HNr-_lvA"},
        "bytebytego": {
            "url": "https://blog.bytebytego.com/feed",
            "cookie_env_var": "BYTEBYTEGO_SUBSTACK_COOKIE",
        },
        "jjohannes-understanding-gradle": {
            "playlist": "PLWQK2ZdV4Yl2k2OmC_gsjDpdIBTN0qqkE"
        },
        "jjohannes-gradle-fundamentals": {
            "playlist": "PLWQK2ZdV4Yl0pSTDqZi4vGPUbHtxGy1sD"
        },
        "jjohannes-java-modularity": {"playlist": "PLWQK2ZdV4Yl092zlY7Dy1knCmi0jhTH3H"},
        "jjohannes-java-development": {
            "playlist": "PLWQK2ZdV4Yl2aEdQv5bdXenXWfTgn918V"
        },
        "jjohannes-control-gradle": {"playlist": "PLWQK2ZdV4Yl1LpnMvbbC07pFxggprujwH"},
        "kentcdodds": {"url": "https://kentcdodds.com/blog/rss.xml"},
        "kentcdodds-yt": {"playlist": "PLV5CVI1eNcJhP4nrJt85L7PxHjebFpDfY"},
        "infoq-architecture-design": {
            "url": "https://www.infoq.com/feed/architecture-design"
        },
        "goto-conferences": {"channel": "UCs_tLP3AiwYKwdUHpltJPuA"},
    }
    by_id = {s.id: s for s in SOURCES}
    assert set(by_id) == set(expected)
    for src_id, selector in expected.items():
        source = by_id[src_id]
        for field_name, value in selector.items():
            assert getattr(source, field_name) == value


def test_new_sources_expose_expected_types() -> None:
    expected_types = {
        "jjohannes-understanding-gradle": "youtube",
        "jjohannes-gradle-fundamentals": "youtube",
        "jjohannes-java-modularity": "youtube",
        "jjohannes-java-development": "youtube",
        "jjohannes-control-gradle": "youtube",
        "kentcdodds": "rss",
        "kentcdodds-yt": "youtube",
        "infoq-architecture-design": "rss",
        "goto-conferences": "youtube",
    }
    by_id = {s.id: s for s in SOURCES}
    for src_id, expected_type in expected_types.items():
        assert src_id in by_id, f"missing source {src_id}"
        assert by_id[src_id].type == expected_type


def test_bytebytego_source_has_cookie_env_var() -> None:
    src = next((s for s in SOURCES if s.id == "bytebytego"), None)
    assert src is not None
    assert src.cookie_env_var == "BYTEBYTEGO_SUBSTACK_COOKIE"


class TestConfigLoad:
    @staticmethod
    def _fixture(name: str) -> Path:
        return Path(__file__).parent / "fixtures" / name

    @staticmethod
    def _load_with(monkeypatch, path: Path) -> Any:
        from kb_pipeline import config

        monkeypatch.setattr(config, "SOURCES_FILE", path)
        return config.load_sources()

    def test_valid_fixture_loads_one_source_per_object(self, monkeypatch) -> None:
        loaded = self._load_with(monkeypatch, self._fixture("sources-valid.json"))

        assert len(loaded) == 2
        assert all(isinstance(s, Source) for s in loaded)

    def test_missing_file_raises(self, monkeypatch) -> None:
        with pytest.raises(FileNotFoundError):
            self._load_with(monkeypatch, self._fixture("does-not-exist.json"))

    def test_malformed_json_raises_parse_error(self, monkeypatch) -> None:
        with pytest.raises(json.JSONDecodeError):
            self._load_with(monkeypatch, self._fixture("sources-malformed.json"))

    def test_empty_array_raises(self, monkeypatch, tmp_path) -> None:
        empty = tmp_path / "sources-empty.json"
        empty.write_text("[]")

        with pytest.raises(ValueError):
            self._load_with(monkeypatch, empty)

    def test_missing_type_field_raises(self, monkeypatch) -> None:
        with pytest.raises(TypeError):
            self._load_with(monkeypatch, self._fixture("sources-missing-type.json"))

    def test_unknown_field_raises(self, monkeypatch) -> None:
        with pytest.raises(TypeError):
            self._load_with(monkeypatch, self._fixture("sources-unknown-field.json"))


def _rss_entry(
    link: str, title: str, content: str = "<p>some html</p>"
) -> dict[str, Any]:
    from feedparser import FeedParserDict

    return FeedParserDict(
        {"link": link, "title": title, "content": [{"value": content}]}
    )


def _make_rss_fetch_stub(entries: list[dict[str, Any]]) -> Any:
    def mock_fetch(src: Source) -> list[Any]:
        return entries

    return mock_fetch


def _make_report_stub() -> tuple[list[list[Any]], Any]:
    reported: list[list[Any]] = []

    def report_stub(failures: list[Any]) -> None:
        reported.append(failures)

    return reported, report_stub


def _make_failing_extract(error_type: str) -> Any:
    def fake_extract(html: str, *, extract_fn: Any = None, on_error: Any = None) -> str:
        if on_error is not None:
            on_error(error_type)
        return ""

    return fake_extract


def _patch_live_run(monkeypatch: Any) -> None:
    monkeypatch.setattr("kb_pipeline.pipeline.save_state", lambda state: None)
    monkeypatch.setattr("kb_pipeline.pipeline.write_entry", lambda result, url: None)


def _patch_gh_run(monkeypatch: Any, calls: list[list[str]]) -> None:
    def fake_run(cmd: list[str], **kwargs: Any) -> MagicMock:
        calls.append(cmd)
        return MagicMock(stdout="", stderr="")

    monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)


class TestRunPipelineExtractionFailures:
    def test_live_run_reports_all_failures_once(self, monkeypatch):
        from kb_pipeline.pipeline import run_pipeline

        reported, report_stub = _make_report_stub()
        _patch_live_run(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.extract_text", _make_failing_extract("exception")
        )
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub(
                [
                    _rss_entry("https://example.com/a", "Alpha"),
                    _rss_entry("https://example.com/b", "Beta"),
                ]
            ),
        )

        source = Source(id="test", type="rss", url="https://example.com/feed")

        stats = run_pipeline(
            dry_run=False,
            sources=[source],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_ok,
            report_fn=report_stub,
        )

        assert stats["failed"] == 2
        assert len(reported) == 1
        failures = reported[0]
        assert len(failures) == 2
        assert failures[0].source_id == "test"
        assert failures[0].title == "Alpha"
        assert failures[0].url == "https://example.com/a"
        assert failures[0].error_type == "exception"
        assert failures[1].title == "Beta"
        assert failures[1].error_type == "exception"

    def test_silent_empty_final_result_is_recorded_as_empty(self, monkeypatch):
        from kb_pipeline.pipeline import run_pipeline

        reported, report_stub = _make_report_stub()
        _patch_live_run(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.extract_text", _make_failing_extract("empty")
        )
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )

        source = Source(id="test", type="rss", url="https://example.com/feed")

        stats = run_pipeline(
            dry_run=False,
            sources=[source],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_ok,
            report_fn=report_stub,
        )

        assert stats["failed"] == 1
        failures = reported[0]
        assert failures[0].title == "Alpha"
        assert failures[0].url == "https://example.com/a"
        assert failures[0].error_type == "empty"

    def test_transient_empty_recovered_by_fallback_not_recorded(self, monkeypatch):
        from kb_pipeline.pipeline import run_pipeline

        reported, report_stub = _make_report_stub()
        calls: list[str] = []

        def fake_extract(
            html: str, *, extract_fn: Any = None, on_error: Any = None
        ) -> str:
            calls.append(html)
            if on_error is not None:
                on_error("empty")
            if len(calls) == 1:
                return ""
            return SAMPLE_TEXT * 20

        _patch_live_run(monkeypatch)
        monkeypatch.setattr("kb_pipeline.pipeline.extract_text", fake_extract)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )

        source = Source(id="test", type="rss", url="https://example.com/feed")

        stats = run_pipeline(
            dry_run=False,
            sources=[source],
            fetch_url_text_fn=lambda url: SAMPLE_TEXT * 20,
            classify_fn=stub_classify_ok,
            report_fn=report_stub,
        )

        assert len(reported) == 0
        assert stats["failed"] == 0
        assert len(calls) == 1

    def test_short_fallback_recovery_is_not_recorded_as_failure(self, monkeypatch):
        from kb_pipeline.pipeline import run_pipeline

        reported, report_stub = _make_report_stub()
        calls: list[str] = []

        def fake_extract(
            html: str, *, extract_fn: Any = None, on_error: Any = None
        ) -> str:
            calls.append(html)
            if on_error is not None:
                on_error("empty")
            if len(calls) == 1:
                return ""
            return "too short to ingest"

        _patch_live_run(monkeypatch)
        monkeypatch.setattr("kb_pipeline.pipeline.extract_text", fake_extract)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )

        source = Source(id="test", type="rss", url="https://example.com/feed")

        stats = run_pipeline(
            dry_run=False,
            sources=[source],
            fetch_url_text_fn=lambda url: "<p>recovered via link</p>",
            classify_fn=stub_classify_ok,
            report_fn=report_stub,
        )

        assert reported == []
        assert stats["failed"] == 0
        assert stats["skipped"] >= 1

    def test_live_run_with_zero_failures_creates_no_report(self, monkeypatch):
        from kb_pipeline.pipeline import run_pipeline

        reported, report_stub = _make_report_stub()
        _patch_live_run(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub(
                [
                    _rss_entry(
                        "https://example.com/a",
                        "Alpha",
                        content="A plain text body that is long enough to be "
                        "considered a usable extraction result without triggering "
                        "the link fallback. " * 10,
                    )
                ]
            ),
        )

        source = Source(id="test", type="rss", url="https://example.com/feed")

        stats = run_pipeline(
            dry_run=False,
            sources=[source],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_ok,
            report_fn=report_stub,
        )

        assert reported == []
        assert stats["failed"] == 0
        assert stats["written"] == 1

    def test_dry_run_collects_failures_but_creates_no_report(self, monkeypatch):
        from kb_pipeline.pipeline import run_pipeline

        reported, report_stub = _make_report_stub()
        monkeypatch.setattr(
            "kb_pipeline.pipeline.extract_text", _make_failing_extract("exception")
        )
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )

        source = Source(id="test", type="rss", url="https://example.com/feed")

        stats = run_pipeline(
            dry_run=True,
            sources=[source],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_ok,
            report_fn=report_stub,
        )

        assert reported == []
        assert stats["failed"] == 1


class TestReportExtractionFailures:
    def _failure(self) -> Any:
        from kb_pipeline.pipeline import ExtractionFailure

        return ExtractionFailure(
            "bytebytego", "The Paywalled Post", "https://example.com/1", "exception"
        )

    def test_issue_title_matches_format(self, monkeypatch):
        from kb_pipeline.pipeline import _report_extraction_failures

        calls: list[list[str]] = []
        _patch_gh_run(monkeypatch, calls)

        _report_extraction_failures([self._failure(), self._failure()])

        assert len(calls) == 1
        args = calls[0]
        assert args[0] == "gh"
        assert args[1] == "issue"
        assert args[2] == "create"
        title = args[args.index("--title") + 1]
        assert re.fullmatch(
            r"Content extraction errors: \d{4}-\d{2}-\d{2} \(2 entries\)", title
        )

    def test_issue_body_shows_source_title_url_and_failure_type(self, monkeypatch):
        from kb_pipeline.pipeline import ExtractionFailure, _report_extraction_failures

        calls: list[list[str]] = []
        _patch_gh_run(monkeypatch, calls)

        _report_extraction_failures(
            [
                ExtractionFailure(
                    "bytebytego",
                    "The Paywalled Post",
                    "https://example.com/1",
                    "exception",
                ),
                ExtractionFailure(
                    "jake-wharton", "Kotlin Bits", "https://example.com/2", "empty"
                ),
            ]
        )

        body = calls[0][calls[0].index("--body") + 1]
        lines = body.splitlines()
        assert len(lines) == 2
        assert "bytebytego" in lines[0]
        assert "The Paywalled Post" in lines[0]
        assert "https://example.com/1" in lines[0]
        assert "exception" in lines[0]
        assert "jake-wharton" in lines[1]
        assert "Kotlin Bits" in lines[1]
        assert "https://example.com/2" in lines[1]
        assert "empty" in lines[1]

    def test_gh_failure_is_logged_not_raised(self, monkeypatch, caplog):
        from kb_pipeline.pipeline import _report_extraction_failures

        def fake_run(cmd, **kwargs):
            raise subprocess.CalledProcessError(1, cmd)

        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)
        caplog.set_level("WARNING")

        _report_extraction_failures([self._failure()])

        assert "escalation failed" in caplog.text

    def test_gh_missing_is_logged_not_raised(self, monkeypatch, caplog):
        from kb_pipeline.pipeline import _report_extraction_failures

        def fake_run(cmd, **kwargs):
            raise FileNotFoundError("gh not installed")

        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)
        caplog.set_level("WARNING")

        _report_extraction_failures([self._failure()])

        assert "escalation failed" in caplog.text


class TestRunPipelineLLMFailures:
    def _patch_long_extract(self, monkeypatch: Any) -> None:
        monkeypatch.setattr(
            "kb_pipeline.pipeline.extract_text",
            lambda html, **kwargs: SAMPLE_TEXT * 20,
        )

    def test_parse_failure_increments_llm_failed_and_logs_entry(
        self, monkeypatch, caplog
    ) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, run_pipeline

        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )
        caplog.set_level("WARNING")
        reported: list[list[Any]] = []

        stats = run_pipeline(
            dry_run=False,
            sources=[Source(id="test", type="rss", url="https://example.com/feed")],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_fail,
            report_fn=lambda failures: None,
            llm_report_fn=lambda failures: reported.append(failures),
        )

        assert stats == {
            "sources": 1,
            "seen": 1,
            "written": 0,
            "skipped": 0,
            "failed": 0,
            "llm_failed": 1,
        }
        assert reported == [
            [
                LLMParseFailureEntry(
                    "test",
                    "Alpha",
                    "https://example.com/a",
                    "parse",
                    "parse failed",
                    1,
                    None,
                    None,
                )
            ]
        ]
        assert "Alpha" in caplog.text
        assert "https://example.com/a" in caplog.text

    def test_multiple_failures_aggregate_into_one_issue(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, run_pipeline

        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub(
                [
                    _rss_entry("https://example.com/a", "Alpha"),
                    _rss_entry("https://example.com/b", "Beta"),
                ]
            ),
        )

        reported: list[list[Any]] = []

        stats = run_pipeline(
            dry_run=False,
            sources=[Source(id="test", type="rss", url="https://example.com/feed")],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_fail,
            report_fn=lambda failures: None,
            llm_report_fn=lambda failures: reported.append(failures),
        )

        assert stats == {
            "sources": 1,
            "seen": 2,
            "written": 0,
            "skipped": 0,
            "failed": 0,
            "llm_failed": 2,
        }
        assert reported == [
            [
                LLMParseFailureEntry(
                    "test",
                    "Alpha",
                    "https://example.com/a",
                    "parse",
                    "parse failed",
                    1,
                    None,
                    None,
                ),
                LLMParseFailureEntry(
                    "test",
                    "Beta",
                    "https://example.com/b",
                    "parse",
                    "parse failed",
                    1,
                    None,
                    None,
                ),
            ]
        ]

    def test_single_failure_is_always_reported(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, run_pipeline

        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        entries = [
            _rss_entry(f"https://example.com/{i}", f"Post {i}") for i in range(11)
        ]
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub(entries),
        )

        reported: list[list[Any]] = []

        stats = run_pipeline(
            dry_run=False,
            sources=[Source(id="test", type="rss", url="https://example.com/feed")],
            fetch_url_text_fn=lambda url: "",
            classify_fn=make_one_failure_classify(),
            report_fn=lambda failures: None,
            llm_report_fn=lambda failures: reported.append(failures),
        )

        assert stats == {
            "sources": 1,
            "seen": 11,
            "written": 10,
            "skipped": 0,
            "failed": 0,
            "llm_failed": 1,
        }
        assert reported == [
            [
                LLMParseFailureEntry(
                    "test",
                    "Post 0",
                    "https://example.com/0",
                    "parse",
                    "parse failed",
                    1,
                    None,
                    None,
                )
            ]
        ]

    def test_validation_failure_reported_with_diagnostics(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, run_pipeline

        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )
        reported: list[list[Any]] = []

        stats = run_pipeline(
            dry_run=False,
            sources=[Source(id="test", type="rss", url="https://example.com/feed")],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_validation_fail,
            report_fn=lambda failures: None,
            llm_report_fn=lambda failures: reported.append(failures),
        )

        assert stats == {
            "sources": 1,
            "seen": 1,
            "written": 0,
            "skipped": 0,
            "failed": 0,
            "llm_failed": 1,
        }
        assert reported == [
            [
                LLMParseFailureEntry(
                    "test",
                    "Alpha",
                    "https://example.com/a",
                    "validation",
                    "missing 'domain'",
                    3,
                    "stop",
                    '{"subdomain": "b"}',
                )
            ]
        ]

    def test_request_failure_is_reported_not_skipped(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, run_pipeline

        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )

        reported: list[list[Any]] = []

        stats = run_pipeline(
            dry_run=False,
            sources=[Source(id="test", type="rss", url="https://example.com/feed")],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_request_fail,
            report_fn=lambda failures: None,
            llm_report_fn=lambda failures: reported.append(failures),
        )

        assert stats == {
            "sources": 1,
            "seen": 1,
            "written": 0,
            "skipped": 0,
            "failed": 0,
            "llm_failed": 1,
        }
        assert reported == [
            [
                LLMParseFailureEntry(
                    "test",
                    "Alpha",
                    "https://example.com/a",
                    "request",
                    "connection reset",
                    1,
                    None,
                    None,
                )
            ]
        ]

    def test_no_api_key_files_single_configuration_failure(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import run_pipeline

        calls: list[list[str]] = []
        _patch_gh_run(monkeypatch, calls)
        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub(
                [
                    _rss_entry("https://example.com/a", "Alpha"),
                    _rss_entry("https://example.com/b", "Beta"),
                ]
            ),
        )
        reported: list[list[Any]] = []

        stats = run_pipeline(
            dry_run=False,
            sources=[Source(id="test", type="rss", url="https://example.com/feed")],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_no_key,
            report_fn=lambda failures: None,
            llm_report_fn=lambda failures: reported.append(failures),
        )

        assert stats == {
            "sources": 1,
            "seen": 2,
            "written": 0,
            "skipped": 2,
            "failed": 0,
            "llm_failed": 0,
        }
        assert reported == []
        assert len(calls) == 1
        assert calls[0][:3] == ["gh", "issue", "create"]
        assert calls[0][calls[0].index("--title") + 1] == ("LLM configuration failure")
        assert calls[0][calls[0].index("--body") + 1] == "LLM_API_KEY not set"

    def test_same_url_reported_again_without_cross_run_dedupe(
        self, monkeypatch
    ) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, run_pipeline

        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.load_state", lambda: {"processed_hashes": []}
        )
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )

        reported: list[list[Any]] = []
        source = Source(id="test", type="rss", url="https://example.com/feed")
        expected = [
            LLMParseFailureEntry(
                "test",
                "Alpha",
                "https://example.com/a",
                "parse",
                "parse failed",
                1,
                None,
                None,
            )
        ]
        for _ in range(2):
            run_pipeline(
                dry_run=False,
                sources=[source],
                fetch_url_text_fn=lambda url: "",
                classify_fn=stub_classify_fail,
                report_fn=lambda failures: None,
                llm_report_fn=lambda failures: reported.append(failures),
            )

        assert reported == [expected, expected]

    def test_healthy_run_records_zero_and_files_no_issue(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import run_pipeline

        _patch_live_run(monkeypatch)
        self._patch_long_extract(monkeypatch)
        monkeypatch.setattr(
            "kb_pipeline.pipeline.fetch_rss",
            _make_rss_fetch_stub([_rss_entry("https://example.com/a", "Alpha")]),
        )

        reported: list[list[Any]] = []

        stats = run_pipeline(
            dry_run=False,
            sources=[Source(id="test", type="rss", url="https://example.com/feed")],
            fetch_url_text_fn=lambda url: "",
            classify_fn=stub_classify_ok,
            report_fn=lambda failures: None,
            llm_report_fn=lambda failures: reported.append(failures),
        )

        assert stats == {
            "sources": 1,
            "seen": 1,
            "written": 1,
            "skipped": 0,
            "failed": 0,
            "llm_failed": 0,
        }
        assert reported == []


class TestReportLLMFailures:
    def test_issue_title_and_body_list_failures(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, _report_llm_failures

        calls: list[list[str]] = []
        _patch_gh_run(monkeypatch, calls)

        _report_llm_failures(
            [
                LLMParseFailureEntry(
                    "bytebytego",
                    "The Paywalled Post",
                    "https://example.com/1",
                    "parse",
                    "Expecting ',' delimiter",
                    3,
                    "stop",
                    '{"domain": "android-kotlin"',
                ),
                LLMParseFailureEntry(
                    "jake-wharton",
                    "Kotlin Bits",
                    "https://example.com/2",
                    "request",
                    "connection reset",
                    1,
                ),
            ]
        )

        assert len(calls) == 1
        args = calls[0]
        assert args[:3] == ["gh", "issue", "create"]
        title = args[args.index("--title") + 1]
        assert re.fullmatch(r"LLM failures: \d{4}-\d{2}-\d{2} \(2 entries\)", title)
        body = args[args.index("--body") + 1]
        assert body.splitlines() == [
            "- **bytebytego** | The Paywalled Post | https://example.com/1 | "
            "kind=parse | error=Expecting ',' delimiter | attempts=3 | "
            'finish_reason=stop | excerpt={"domain": "android-kotlin"',
            "- **jake-wharton** | Kotlin Bits | https://example.com/2 | "
            "kind=request | error=connection reset | attempts=1",
        ]

    def test_gh_failure_is_logged_not_raised(self, monkeypatch, caplog) -> None:
        from kb_pipeline.pipeline import LLMParseFailureEntry, _report_llm_failures

        def fake_run(cmd, **kwargs):
            raise subprocess.CalledProcessError(1, cmd)

        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)
        caplog.set_level("WARNING")

        _report_llm_failures(
            [LLMParseFailureEntry("test", "Alpha", "https://example.com/a")]
        )

        assert "escalation failed" in caplog.text


class TestRunPipelineAuthFetch:
    def test_auth_source_fetches_article_with_cookie_and_skips_summary(
        self, monkeypatch
    ) -> None:
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.setenv("BYTEBYTEGO_SUBSTACK_COOKIE", "cookie-value")
        fixture = Path(__file__).parent / "fixtures" / "simple-rss.xml"
        auth_source = Source(
            id="bytebytego",
            type="rss",
            url=str(fixture),
            cookie_env_var="BYTEBYTEGO_SUBSTACK_COOKIE",
        )

        calls: list[tuple[str, dict[str, str]]] = []

        def stub_fetch_article(url: str, headers: dict[str, str], on_error: Any) -> str:
            calls.append((url, headers))
            return "markdown text " * 60

        notify_calls, notify_fn = make_notify_stub()

        stats = run_pipeline(
            dry_run=True,
            sources=[auth_source],
            notify_fn=notify_fn,
            fetch_article_fn=stub_fetch_article,
            classify_fn=stub_classify_ok,
        )

        assert calls == [
            ("https://example.com/structured-concurrency", {"Cookie": "cookie-value"})
        ]
        assert notify_calls == []
        assert stats["written"] == 1


def make_auth_source() -> Source:
    return Source(
        id="bytebytego",
        type="rss",
        url="https://blog.bytebytego.com/feed",
        cookie_env_var="BYTEBYTEGO_SUBSTACK_COOKIE",
    )


def mock_two_entry_fetch(monkeypatch) -> None:
    from feedparser import FeedParserDict

    from kb_pipeline.fetcher import fetch_rss as real_fetch_rss

    def mock_fetch(src):
        if src.id == "bytebytego":
            return [
                FeedParserDict(
                    {"link": "https://example.com/paid-1", "title": "Paid 1"}
                ),
                FeedParserDict(
                    {"link": "https://example.com/paid-2", "title": "Paid 2"}
                ),
            ]
        return real_fetch_rss(src)

    monkeypatch.setattr("kb_pipeline.pipeline.fetch_rss", mock_fetch)


class TestRunPipelineAuthMidFetch:
    def test_empty_extraction_reports_failure_not_auth_issue(
        self, monkeypatch, tmp_path
    ) -> None:
        from kb_pipeline import state as state_module
        from kb_pipeline.pipeline import ExtractionFailure, run_pipeline

        monkeypatch.setenv("BYTEBYTEGO_SUBSTACK_COOKIE", "cookie")
        monkeypatch.setattr(state_module, "STATE_PATH", tmp_path / "state.json")
        mock_two_entry_fetch(monkeypatch)

        notify_calls, notify_fn = make_notify_stub()
        reported, report_stub = _make_report_stub()

        def stub_fetch_article(url: str, headers: dict[str, str], on_error: Any) -> str:
            on_error("empty")
            return ""

        stats = run_pipeline(
            dry_run=False,
            sources=[make_auth_source()],
            notify_fn=notify_fn,
            fetch_article_fn=stub_fetch_article,
            report_fn=report_stub,
        )

        assert notify_calls == []
        assert stats["seen"] == 1
        assert stats["sources"] == 1
        assert stats["failed"] == 1
        assert reported == [
            [
                ExtractionFailure(
                    "bytebytego",
                    "Paid 1",
                    "https://example.com/paid-1",
                    "empty",
                )
            ]
        ]

    def test_fetch_error_does_not_notify_and_aborts_source(
        self, monkeypatch, tmp_path, caplog
    ) -> None:
        from kb_pipeline import state as state_module
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.setenv("BYTEBYTEGO_SUBSTACK_COOKIE", "cookie")
        monkeypatch.setattr(state_module, "STATE_PATH", tmp_path / "state.json")
        mock_two_entry_fetch(monkeypatch)
        caplog.set_level("WARNING")

        notify_calls, notify_fn = make_notify_stub()

        def stub_fetch_article(url: str, headers: dict[str, str], on_error: Any) -> str:
            return ""

        stats = run_pipeline(
            dry_run=False,
            sources=[make_auth_source()],
            notify_fn=notify_fn,
            fetch_article_fn=stub_fetch_article,
            report_fn=lambda failures: None,
        )

        assert notify_calls == []
        assert stats["seen"] == 1
        assert stats["sources"] == 1
        assert stats["failed"] == 0
        assert "auth fetch failed for bytebytego" in caplog.text

    def test_empty_fetch_aborts_only_that_source(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.setenv("BYTEBYTEGO_SUBSTACK_COOKIE", "cookie")
        mock_two_entry_fetch(monkeypatch)
        fixture = Path(__file__).parent / "fixtures" / "plain-rss.xml"
        ok_source = Source(id="ok", type="rss", url=str(fixture))

        notify_calls, notify_fn = make_notify_stub()

        def stub_fetch_article(url: str, headers: dict[str, str], on_error: Any) -> str:
            return ""

        stats = run_pipeline(
            dry_run=True,
            sources=[make_auth_source(), ok_source],
            notify_fn=notify_fn,
            fetch_article_fn=stub_fetch_article,
            classify_fn=stub_classify_ok,
        )

        assert notify_calls == []
        assert stats["sources"] == 2
        assert stats["seen"] == 2
        assert stats["written"] == 1


class TestNotifyAuthFailure:
    def test_issue_body_contains_source_id_and_env_var(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import _notify_auth_failure

        calls: list[list[str]] = []

        def fake_run(cmd, **kwargs):
            calls.append(cmd)

        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        _notify_auth_failure("bytebytego", "BYTEBYTEGO_SUBSTACK_COOKIE")

        assert len(calls) == 1
        cmd = calls[0]
        assert cmd[cmd.index("--title") + 1] == "Auth failure: bytebytego"
        body = cmd[cmd.index("--body") + 1]
        assert "bytebytego" in body
        assert "BYTEBYTEGO_SUBSTACK_COOKIE" in body

    def test_subprocess_failure_logs_warning(self, monkeypatch, caplog) -> None:
        from kb_pipeline.pipeline import _notify_auth_failure

        caplog.set_level("WARNING")

        def fake_run(cmd, **kwargs):
            raise FileNotFoundError("gh not found")

        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        _notify_auth_failure("bytebytego", "BYTEBYTEGO_SUBSTACK_COOKIE")

        assert "auth failure notification failed" in caplog.text


class TestRunPipelineAuthDryRun:
    def test_dry_run_logs_startup_failure_instead_of_issuing(
        self, monkeypatch, caplog
    ) -> None:
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.delenv("BYTEBYTEGO_SUBSTACK_COOKIE", raising=False)
        caplog.set_level("INFO")

        notify_calls, notify_fn = make_notify_stub()

        stats = run_pipeline(
            dry_run=True,
            sources=[make_auth_source()],
            notify_fn=notify_fn,
        )

        assert notify_calls == []
        assert "(dry run) would file auth issue" in caplog.text
        assert stats["sources"] == 0

    def test_dry_run_mid_fetch_empty_logs_no_issue(self, monkeypatch, caplog) -> None:
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.setenv("BYTEBYTEGO_SUBSTACK_COOKIE", "cookie")
        mock_two_entry_fetch(monkeypatch)
        caplog.set_level("INFO")

        notify_calls, notify_fn = make_notify_stub()

        def stub_fetch_article(url: str, headers: dict[str, str], on_error: Any) -> str:
            on_error("empty")
            return ""

        stats = run_pipeline(
            dry_run=True,
            sources=[make_auth_source()],
            notify_fn=notify_fn,
            fetch_article_fn=stub_fetch_article,
        )

        assert notify_calls == []
        assert stats["seen"] == 1
        assert stats["failed"] == 1
        assert "(dry run) would file auth issue" not in caplog.text


def make_notify_stub() -> tuple[list[tuple[str, str]], Any]:
    calls: list[tuple[str, str]] = []

    def stub(source_id: str, env_var: str) -> None:
        calls.append((source_id, env_var))

    return calls, stub


class TestRunPipelineAuthStartupCheck:
    def test_failed_auth_files_issue_and_skips_source(
        self, monkeypatch, tmp_path
    ) -> None:
        from kb_pipeline import state as state_module
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.delenv("BYTEBYTEGO_SUBSTACK_COOKIE", raising=False)
        monkeypatch.setattr(state_module, "STATE_PATH", tmp_path / "state.json")
        auth_source = make_auth_source()

        notify_calls, notify_fn = make_notify_stub()

        stats = run_pipeline(dry_run=False, sources=[auth_source], notify_fn=notify_fn)

        assert notify_calls == [("bytebytego", "BYTEBYTEGO_SUBSTACK_COOKIE")]
        assert stats["sources"] == 0
        assert stats["seen"] == 0

    def test_failed_auth_skips_only_that_source(self, monkeypatch, caplog) -> None:
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.delenv("BYTEBYTEGO_SUBSTACK_COOKIE", raising=False)
        caplog.set_level("INFO")
        fixture = Path(__file__).parent / "fixtures" / "plain-rss.xml"
        auth_source = make_auth_source()
        ok_source = Source(id="ok", type="rss", url=str(fixture))

        notify_calls, notify_fn = make_notify_stub()

        stats = run_pipeline(
            dry_run=True,
            sources=[auth_source, ok_source],
            notify_fn=notify_fn,
            classify_fn=stub_classify_ok,
        )

        assert notify_calls == []
        assert stats["sources"] == 1
        assert stats["written"] == 1
        assert "bytebytego" in caplog.text
        assert "BYTEBYTEGO_SUBSTACK_COOKIE" in caplog.text

    def test_passed_auth_check_does_not_notify(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import run_pipeline

        monkeypatch.setenv("BYTEBYTEGO_SUBSTACK_COOKIE", "cookie")
        fixture = Path(__file__).parent / "fixtures" / "simple-rss.xml"
        auth_source = Source(
            id="bytebytego",
            type="rss",
            url=str(fixture),
            cookie_env_var="BYTEBYTEGO_SUBSTACK_COOKIE",
        )

        notify_calls, notify_fn = make_notify_stub()

        def stub_fetch_article(url: str, headers: dict[str, str], on_error: Any) -> str:
            return "markdown text " * 60

        stats = run_pipeline(
            dry_run=True,
            sources=[auth_source],
            notify_fn=notify_fn,
            fetch_article_fn=stub_fetch_article,
            classify_fn=stub_classify_ok,
        )

        assert notify_calls == []
        assert stats["sources"] == 1
        assert stats["written"] == 1


class TestTaxonomyDomains:
    def _classification(self, domain: str) -> dict[str, Any]:
        return dict(
            SAMPLE_RESULT,
            domain=domain,
            title="Test title",
            sources=[{"title": "Test", "url": SAMPLE_URL, "author": "", "date": ""}],
        )

    def test_java_tools_domain_is_valid(self) -> None:
        from kb_pipeline.llm import validate_llm_output

        errors = validate_llm_output(self._classification("java-tools"))

        assert errors == []

    def test_web_dev_domain_is_valid(self) -> None:
        from kb_pipeline.llm import validate_llm_output

        errors = validate_llm_output(self._classification("web-dev"))

        assert errors == []

    def test_unknown_domain_is_invalid(self) -> None:
        from kb_pipeline.llm import validate_llm_output

        errors = validate_llm_output(self._classification("not-a-domain"))

        assert any("invalid domain" in e for e in errors)

    def test_out_of_scope_domain_is_valid(self) -> None:
        from kb_pipeline.config import OUT_OF_SCOPE
        from kb_pipeline.llm import validate_llm_output

        errors = validate_llm_output(self._classification(OUT_OF_SCOPE))

        assert errors == []

    def test_system_prompt_advertises_both_new_domains(self) -> None:
        from kb_pipeline import config

        assert "java-tools" in config.SYSTEM_PROMPT
        assert "web-dev" in config.SYSTEM_PROMPT

    def test_system_prompt_advertises_out_of_scope(self) -> None:
        from kb_pipeline import config

        assert "out-of-scope" in config.SYSTEM_PROMPT

    def test_system_prompt_includes_json_recipe(self) -> None:
        from kb_pipeline import config

        assert "valid json object" in config.SYSTEM_PROMPT
        assert '"concept": "structured-output"' in config.SYSTEM_PROMPT


class TestSystemPromptGrounding:
    @pytest.fixture
    def prompt(self) -> str:
        from kb_pipeline import config

        return config.SYSTEM_PROMPT

    def test_requires_using_only_source_text_and_metadata(self, prompt: str) -> None:
        assert "only the provided source text and metadata" in prompt

    def test_forbids_outside_knowledge_additions(self, prompt: str) -> None:
        assert "Do not add names" in prompt
        assert "companies" in prompt
        assert "product names" in prompt
        assert "dates" in prompt
        assert "statistics" in prompt
        assert "acronym expansions" in prompt

    def test_preserves_uncertain_or_garbled_names(self, prompt: str) -> None:
        assert "Preserve uncertain or garbled names as written" in prompt
        assert "first name" in prompt

    def test_allows_metadata_without_implying_unstated_facts(self, prompt: str) -> None:
        assert "Metadata values are allowed" in prompt
        assert "never imply unstated facts" in prompt

    def test_concise_intent_aligned_with_material_audit_bar(self, prompt: str) -> None:
        assert "Be concise" in prompt
        assert "central thesis and essential points" in prompt
        assert "using only supported claims" in prompt.lower()


class TestEscalateFailureDedupe:
    def _make_fake_run(
        self,
        calls: list[list[str]],
        *,
        listing_stdout: str = "",
        view_body: str = "",
        fail_on_list: bool = False,
    ) -> Any:
        def fake_run(cmd: list[str], **kwargs: Any) -> MagicMock:
            calls.append(cmd)
            if cmd[:2] == ["gh", "issue"] and cmd[2] == "list":
                if fail_on_list:
                    raise subprocess.CalledProcessError(1, cmd)
                return MagicMock(stdout=listing_stdout, stderr="")
            if cmd[:2] == ["gh", "issue"] and cmd[2] == "view":
                return MagicMock(stdout=json.dumps({"body": view_body}), stderr="")
            return MagicMock(stdout="", stderr="")

        return fake_run

    def test_open_matching_issue_suppresses_creation(self, monkeypatch, caplog) -> None:
        from kb_pipeline.pipeline import _escalate_failure

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(
            calls,
            listing_stdout="#42\tAudit exhaustion: test.md\topen\t",
            view_body=f"**URL:** {SAMPLE_URL}\n",
        )
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)
        caplog.set_level("INFO")

        _escalate_failure(SAMPLE_URL, SAMPLE_DRAFT, "feedback")

        assert all(cmd[:3] != ["gh", "issue", "create"] for cmd in calls)
        assert len(calls) == 2  # list + view, no create
        assert "skipping creation" in caplog.text

    def test_open_audit_call_failure_issue_does_not_suppress_exhaustion(
        self, monkeypatch
    ) -> None:
        from kb_pipeline.pipeline import _escalate_failure

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(
            calls,
            listing_stdout="#43\tAudit call failure: test.md\topen\t",
            view_body=f"**URL:** {SAMPLE_URL}\n",
        )
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        _escalate_failure(SAMPLE_URL, SAMPLE_DRAFT, "feedback")

        assert calls == [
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
            [
                "gh",
                "issue",
                "create",
                "--title",
                f"Audit exhaustion: {SAMPLE_DRAFT.name}",
                "--body",
                f"## Pipeline halted — audit retries exhausted\n\n"
                f"- **Entry path:** `{SAMPLE_DRAFT}`\n"
                f"- **URL:** {SAMPLE_URL}\n\n"
                f"### Combined audit feedback\n\n```\nfeedback\n```",
            ],
        ]

    def test_no_open_issue_creates_issue(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import _escalate_failure

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(calls, listing_stdout="")
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        _escalate_failure(SAMPLE_URL, SAMPLE_DRAFT, "feedback")

        assert any(cmd[:3] == ["gh", "issue", "create"] for cmd in calls)
        create = next(cmd for cmd in calls if cmd[:3] == ["gh", "issue", "create"])
        title = create[create.index("--title") + 1]
        body = create[create.index("--body") + 1]
        assert title == f"Audit exhaustion: {SAMPLE_DRAFT.name}"
        assert SAMPLE_URL in body

    def test_audit_errors_render_in_distinct_section(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import _escalate_failure

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(calls, listing_stdout="")
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        _escalate_failure(
            SAMPLE_URL,
            SAMPLE_DRAFT,
            "test issue",
            errors="[Classification] audit call broke",
        )

        create = next(cmd for cmd in calls if cmd[:3] == ["gh", "issue", "create"])
        body = create[create.index("--body") + 1]
        assert "### Combined audit feedback" in body
        assert "test issue" in body
        assert "### Audit errors" in body
        assert "audit call broke" in body

    def test_no_errors_means_no_audit_errors_section(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import _escalate_failure

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(calls, listing_stdout="")
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        _escalate_failure(SAMPLE_URL, SAMPLE_DRAFT, "test issue")

        create = next(cmd for cmd in calls if cmd[:3] == ["gh", "issue", "create"])
        body = create[create.index("--body") + 1]
        assert "test issue" in body
        assert "### Audit errors" not in body

    def test_audit_call_failure_creates_distinct_issue(self, monkeypatch) -> None:
        from kb_pipeline.pipeline import (
            _AuditCallFailureFeedback,
            _escalate_failure,
        )

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(calls, listing_stdout="")
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        _escalate_failure(
            SAMPLE_URL,
            SAMPLE_DRAFT,
            _AuditCallFailureFeedback(),
            errors="[Classification] audit call broke",
        )

        create = next(cmd for cmd in calls if cmd[:3] == ["gh", "issue", "create"])
        assert (
            create[create.index("--title") + 1],
            create[create.index("--body") + 1],
        ) == (
            f"Audit call failure: {SAMPLE_DRAFT.name}",
            f"## Pipeline halted — audit call failed\n\n"
            f"- **Entry path:** `{SAMPLE_DRAFT}`\n"
            f"- **URL:** {SAMPLE_URL}\n\n"
            f"### Audit error detail\n\n"
            f"```\n[Classification] audit call broke\n```",
        )

    def test_audit_with_retry_default_escalation_creates_call_failure_issue(
        self, monkeypatch
    ) -> None:
        from kb_pipeline.pipeline import ESCALATED, _audit_with_retry

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(calls, listing_stdout="")
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)
        promote_calls, promote_fn = make_promote_stub()

        outcome = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            ca_audit_fn=stub_audit_error,
            co_audit_fn=stub_audit_error,
            promote_fn=promote_fn,
        )

        assert outcome == ESCALATED
        assert promote_calls == []
        assert calls == [
            [
                "gh",
                "issue",
                "create",
                "--title",
                f"Audit call failure: {SAMPLE_DRAFT.name}",
                "--body",
                f"## Pipeline halted — audit call failed\n\n"
                f"- **Entry path:** `{SAMPLE_DRAFT}`\n"
                f"- **URL:** {SAMPLE_URL}\n\n"
                f"### Audit error detail\n\n"
                f"```\n"
                f"[Classification] audit call broke\n"
                f"[Content] audit call broke\n"
                f"```",
            ]
        ]

    def test_wrapped_escalation_receives_distinct_audit_call_failure(
        self, monkeypatch
    ) -> None:
        from kb_pipeline.pipeline import ESCALATED, _audit_with_retry, _escalate_failure

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(calls, listing_stdout="")
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)

        def wrapped(
            url: str, entry_path: Path, feedback: str, *, errors: str = ""
        ) -> None:
            _escalate_failure(url, entry_path, feedback, errors=errors)

        outcome = _audit_with_retry(
            SAMPLE_RESULT,
            SAMPLE_TEXT,
            SAMPLE_URL,
            SAMPLE_META,
            SAMPLE_DRAFT,
            ca_audit_fn=stub_audit_error,
            co_audit_fn=stub_audit_error,
            escalation_fn=wrapped,
        )

        assert outcome == ESCALATED
        assert calls == [
            [
                "gh",
                "issue",
                "create",
                "--title",
                f"Audit call failure: {SAMPLE_DRAFT.name}",
                "--body",
                f"## Pipeline halted — audit call failed\n\n"
                f"- **Entry path:** `{SAMPLE_DRAFT}`\n"
                f"- **URL:** {SAMPLE_URL}\n\n"
                f"### Audit error detail\n\n"
                f"```\n"
                f"[Classification] audit call broke\n"
                f"[Content] audit call broke\n"
                f"```",
            ]
        ]

    def test_gh_failure_degrades_to_creating_issue(self, monkeypatch, caplog) -> None:
        from kb_pipeline.pipeline import _escalate_failure

        calls: list[list[str]] = []
        fake_run = self._make_fake_run(calls, fail_on_list=True)
        monkeypatch.setattr("kb_pipeline.pipeline.subprocess.run", fake_run)
        caplog.set_level("WARNING")

        _escalate_failure(SAMPLE_URL, SAMPLE_DRAFT, "feedback")

        assert any(cmd[:3] == ["gh", "issue", "create"] for cmd in calls)
        assert "open-issue dedupe check failed" in caplog.text
