import json
from typing import Callable

import pytest
import requests

from kb_pipeline.audit import (
    AuditFailure,
    AuditResult,
    _run_audit,
    classification_audit,
    content_audit,
)
from kb_pipeline.config import LLM_API_KEY, LLM_API_URL


def assert_audit_failure(result: AuditResult) -> None:
    assert isinstance(result, AuditFailure)
    assert result.reason


class _StubPost:
    def __init__(self, body):
        self._body = body

    def raise_for_status(self):
        pass

    def json(self):
        return self._body


def _body(content, finish_reason="stop", usage=None):
    return {
        "choices": [{"message": {"content": content}, "finish_reason": finish_reason}],
        "usage": usage or {},
    }


def stub_pass(prompt: str) -> str:
    return json.dumps({"pass": True})


def stub_fail(prompt: str) -> str:
    return json.dumps(
        {"pass": False, "issues": [{"field": "summary", "description": "test issue"}]}
    )


def stub_malformed(prompt: str) -> str:
    return "not json"


def stub_exception(prompt: str) -> str:
    raise ConnectionError("test error")


DATA = {"domain": "a", "subdomain": "b", "concept": "c", "summary": "some summary"}
TEXT = "some source text"
META = {
    "title": "Talk Title",
    "author": "Jane Doe",
    "link": "https://example.com/talk",
    "published": "2026-01-02",
}
META_CONTEXT = (
    "Source metadata (trusted source evidence — attributions, names, and dates "
    "present here are legitimate and must not be reported as unsupported):\n"
    "Title: Talk Title\nAuthor: Jane Doe\nURL: https://example.com/talk\n"
    "Date: 2026-01-02"
)


def _capture_prompt(audit_fn: Callable[..., AuditResult]) -> str:
    prompts: list[str] = []

    def capture(p: str) -> str:
        prompts.append(p)
        return json.dumps({"pass": True})

    audit_fn(DATA, TEXT, meta=META, audit_fn=capture)
    return prompts[0]


class TestClassificationAudit:
    def test_returns_pass(self):
        result = classification_audit(DATA, TEXT, audit_fn=stub_pass)
        assert result == {"pass": True}

    def test_returns_fail(self):
        result = classification_audit(DATA, TEXT, audit_fn=stub_fail)
        assert result == {
            "pass": False,
            "issues": [{"field": "summary", "description": "test issue"}],
        }

    def test_malformed_json_is_not_a_pass(self):
        result = classification_audit(DATA, TEXT, audit_fn=stub_malformed)
        assert_audit_failure(result)

    def test_exception_is_not_a_pass(self):
        result = classification_audit(DATA, TEXT, audit_fn=stub_exception)
        assert_audit_failure(result)

    def test_prompt_contains_classification_fields(self):
        prompts = []

        def capture(p: str) -> str:
            prompts.append(p)
            return json.dumps({"pass": True})

        classification_audit(DATA, TEXT, audit_fn=capture)
        assert len(prompts) == 1
        body = prompts[0]
        assert "Domain: a" in body
        assert "Subdomain: b" in body
        assert "Concept: c" in body

    def test_prompt_includes_metadata_as_trusted_evidence(self):
        assert META_CONTEXT in _capture_prompt(classification_audit)


class TestContentAudit:
    def test_returns_pass(self):
        result = content_audit(DATA, TEXT, audit_fn=stub_pass)
        assert result == {"pass": True}

    def test_returns_fail(self):
        result = content_audit(DATA, TEXT, audit_fn=stub_fail)
        assert result == {
            "pass": False,
            "issues": [{"field": "summary", "description": "test issue"}],
        }

    def test_malformed_json_is_not_a_pass(self):
        result = content_audit(DATA, TEXT, audit_fn=stub_malformed)
        assert_audit_failure(result)

    def test_exception_is_not_a_pass(self):
        result = content_audit(DATA, TEXT, audit_fn=stub_exception)
        assert_audit_failure(result)

    def test_prompt_contains_summary(self):
        prompts = []

        def capture(p: str) -> str:
            prompts.append(p)
            return json.dumps({"pass": True})

        content_audit(DATA, TEXT, audit_fn=capture)
        assert len(prompts) == 1
        assert "some summary" in prompts[0]

    def test_prompt_includes_metadata_as_trusted_evidence(self):
        assert META_CONTEXT in _capture_prompt(content_audit)


class TestContentAuditPromptCalibration:
    @pytest.fixture
    def prompt(self) -> str:
        return _capture_prompt(content_audit)

    def test_fails_only_on_material_factual_accuracy_issues(self, prompt: str):
        assert "material factual accuracy" in prompt.lower()
        assert "Hallucinations" in prompt
        assert "Material distortions" in prompt
        assert "central thesis" in prompt
        assert "essential point" in prompt

    def test_tolerates_minor_omissions_paraphrase_and_transcription_artifacts(
        self, prompt: str
    ):
        assert "minor omissions" in prompt
        assert "paraphrase" in prompt
        assert "stylistic" in prompt
        assert "transcription" in prompt
        assert "garbled name" in prompt
        assert "exhaustive retelling" in prompt

    def test_demands_bounded_issue_report_and_forbids_nitpick_failures(
        self, prompt: str
    ):
        assert "bounded" in prompt
        assert "nitpicks" in prompt
        assert "do not manufacture a failure" in prompt.lower()

    def test_preserves_json_verdict_contract(self, prompt: str):
        assert '{"pass": true}' in prompt
        assert '{"pass": false, "issues": [' in prompt
        assert '"field": "summary", "description": "specific issue"' in prompt


class TestRunAuditPostFn:
    def test_post_fn_receives_request_params(self):
        calls = []

        def post(*args, **kwargs):
            calls.append((args, kwargs))
            return _StubPost(_body(json.dumps({"pass": True})))

        _run_audit("audit prompt", post_fn=post)
        assert len(calls) == 1
        args, kwargs = calls[0]
        assert args == (f"{LLM_API_URL}/chat/completions",)
        assert kwargs["headers"] == {"Authorization": f"Bearer {LLM_API_KEY}"}
        assert kwargs["json"]["messages"][1] == {
            "role": "user",
            "content": "audit prompt",
        }
        assert kwargs["timeout"] == 60

    def test_post_fn_body_disables_thinking_and_raises_max_tokens(self):
        bodies = []

        def post(*args, **kwargs):
            bodies.append(kwargs["json"])
            return _StubPost(_body(json.dumps({"pass": True})))

        _run_audit("audit prompt", post_fn=post)
        assert len(bodies) == 1
        assert bodies[0]["thinking"] == {"type": "disabled"}
        assert bodies[0]["max_tokens"] == 4000
        assert bodies[0]["response_format"] == {"type": "json_object"}
        assert bodies[0]["temperature"] == 0.1

    def test_post_fn_valid_fail_json_returns_it_verbatim(self):
        issues = [{"field": "summary", "description": "test issue"}]

        def post(*args, **kwargs):
            return _StubPost(_body(json.dumps({"pass": False, "issues": issues})))

        assert _run_audit("p", post_fn=post) == {"pass": False, "issues": issues}

    def test_audit_fn_is_used_and_post_fn_is_not_called(self):
        def post(*args, **kwargs):
            raise AssertionError("post_fn must not be called when audit_fn is given")

        result = _run_audit("p", audit_fn=stub_pass, post_fn=post)
        assert result == {"pass": True}

    def test_post_fn_valid_json_returns_pass(self):
        def post(*args, **kwargs):
            return _StubPost(_body(json.dumps({"pass": True})))

        assert _run_audit("p", post_fn=post) == {"pass": True}

    def test_post_fn_empty_content_is_not_a_pass(self):
        def post(*args, **kwargs):
            return _StubPost(_body(""))

        assert_audit_failure(_run_audit("p", post_fn=post))

    def test_post_fn_unparseable_content_is_not_a_pass(self):
        def post(*args, **kwargs):
            return _StubPost(_body("not json"))

        assert_audit_failure(_run_audit("p", post_fn=post))

    def test_post_fn_exception_is_not_a_pass(self):
        calls = 0

        def post(*args, **kwargs):
            nonlocal calls
            calls += 1
            raise requests.RequestException("boom")

        assert_audit_failure(_run_audit("p", post_fn=post))
        assert calls == 1

    def test_malformed_twice_then_valid_retries_with_corrective_prompt(self):
        prompts: list[str] = []
        responses = iter(["not json", '{"pass": }', json.dumps({"pass": True})])

        def audit_fn(prompt: str) -> str:
            prompts.append(prompt)
            return next(responses)

        result = _run_audit("audit prompt", audit_fn=audit_fn)

        assert result == {"pass": True}
        assert prompts == [
            "audit prompt",
            "audit prompt\n\nYour previous response was not valid JSON: "
            "`Expecting value: line 1 column 1 (char 0)`. "
            "Return exactly one JSON object.",
            "audit prompt\n\nYour previous response was not valid JSON: "
            "`Expecting value: line 1 column 10 (char 9)`. "
            "Return exactly one JSON object.",
        ]

    def test_always_malformed_returns_failure_with_attempt_and_error_detail(self):
        calls = 0

        def audit_fn(prompt: str) -> str:
            nonlocal calls
            calls += 1
            return "not json"

        result = _run_audit("audit prompt", audit_fn=audit_fn)

        assert result == AuditFailure(
            "audit parse failed after 3 attempts: "
            "Expecting value: line 1 column 1 (char 0) | "
            "len(content)=8 | content_excerpt='not json'"
        )
        assert calls == 3

    def test_audit_fn_non_parse_exception_is_not_retried(self):
        calls = 0

        def audit_fn(prompt: str) -> str:
            nonlocal calls
            calls += 1
            raise KeyError("audit_fn bug")

        result = _run_audit("audit prompt", audit_fn=audit_fn)

        assert result == AuditFailure("'audit_fn bug'")
        assert calls == 1

    def test_post_fn_failure_reason_includes_response_diagnostics(self):
        content = '{"pass": true'
        body = _body(
            content,
            finish_reason="length",
            usage={"completion_tokens": 4000},
        )

        result = _run_audit("p", post_fn=lambda *a, **k: _StubPost(body))

        assert result == AuditFailure(
            "audit parse failed after 3 attempts: "
            "Expecting ',' delimiter: line 1 column 14 (char 13) | "
            "len(content)=13 | content_excerpt='{\"pass\": true' | "
            "finish_reason='length' | usage={'completion_tokens': 4000}"
        )


class TestRunAuditFailureShape:
    def test_empty_content_logs_shape(self, caplog):
        body = _body(
            "",
            finish_reason="length",
            usage={
                "completion_tokens": 1,
                "completion_tokens_details": {"reasoning_tokens": 1999},
            },
        )
        result = _run_audit("audit prompt", post_fn=lambda *a, **k: _StubPost(body))
        assert_audit_failure(result)
        assert "finish_reason='length'" in caplog.text
        assert "len(content)=0" in caplog.text
        assert "reasoning_tokens" in caplog.text
        assert "content_excerpt=''" in caplog.text

    def test_truncated_content_surfaces_excerpt(self, caplog):
        content = '{"pass": true'
        body = _body(content, finish_reason="length")
        result = _run_audit("audit prompt", post_fn=lambda *a, **k: _StubPost(body))
        assert_audit_failure(result)
        assert "finish_reason='length'" in caplog.text
        assert '"pass": true' in caplog.text
        assert "len(content)=0" not in caplog.text

    def test_fenced_content_surfaces_excerpt(self, caplog):
        content = '```json\n{"pass": true}\n```'
        body = _body(content)
        result = _run_audit("audit prompt", post_fn=lambda *a, **k: _StubPost(body))
        assert_audit_failure(result)
        assert "```json" in caplog.text

    def test_prose_leading_content_surfaces_excerpt(self, caplog):
        content = 'Here is the audit result: {"pass": true}'
        body = _body(content)
        result = _run_audit("audit prompt", post_fn=lambda *a, **k: _StubPost(body))
        assert_audit_failure(result)
        assert "Here is the audit result" in caplog.text

    def test_request_exception_logs_no_excerpt(self, caplog):
        def raising(*args, **kwargs):
            raise requests.RequestException("boom")

        result = _run_audit("audit prompt", post_fn=raising)
        assert_audit_failure(result)
        assert "boom" in caplog.text
        assert "content_excerpt" not in caplog.text

    @pytest.mark.parametrize("body", [{"usage": {}}, {"choices": [{}]}])
    def test_malformed_body_is_not_a_pass(self, caplog, body):
        result = _run_audit("audit prompt", post_fn=lambda *a, **k: _StubPost(body))
        assert_audit_failure(result)
        assert "audit failed" in caplog.text

    def test_non_string_content_is_not_a_pass(self, caplog):
        body = _body(None)
        result = _run_audit("audit prompt", post_fn=lambda *a, **k: _StubPost(body))
        assert_audit_failure(result)
        assert "audit failed" in caplog.text

    def test_valid_body_returns_dict_no_warning(self, caplog):
        body = _body(json.dumps({"pass": True}))
        result = _run_audit("audit prompt", post_fn=lambda *a, **k: _StubPost(body))
        assert result == {"pass": True}
        assert "audit failed" not in caplog.text
