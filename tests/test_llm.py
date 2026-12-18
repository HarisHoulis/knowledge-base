import json

import pytest
import requests

from kb_pipeline.llm import ClassifyFailure, ClassifyFailureKind, classify_summarize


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


VALID = {
    "domain": "ai-workflows",
    "subdomain": "coding-agents",
    "concept": "observability",
    "title": "t",
    "summary": "s",
    "key_points": [],
}


def _valid_content():
    return json.dumps(VALID)


@pytest.fixture(autouse=True)
def _api_key(monkeypatch):
    monkeypatch.setattr("kb_pipeline.llm.LLM_API_KEY", "test-key")


def _run(body, meta):
    return classify_summarize(
        "some text", meta, post_fn=lambda *a, **k: _StubPost(body)
    )


def test_empty_content_logs_shape(caplog):
    body = _body(
        "",
        finish_reason="length",
        usage={
            "completion_tokens": 1,
            "completion_tokens_details": {"reasoning_tokens": 1999},
        },
    )
    meta = {"title": "Some Title"}
    result = _run(body, meta)
    assert isinstance(result, ClassifyFailure)
    assert result.kind is ClassifyFailureKind.PARSE
    assert "len(content)=0" in caplog.text
    assert "finish_reason='length'" in caplog.text
    assert "Some Title" in caplog.text
    assert "content_excerpt=''" in caplog.text
    assert "reasoning_tokens" in caplog.text


def test_truncated_content_surfaces_excerpt(caplog):
    content = '{"domain": "android-kotlin", "summ'
    body = _body(content, finish_reason="length")
    result = _run(body, {"title": "Trunc"})
    assert isinstance(result, ClassifyFailure)
    assert result.kind is ClassifyFailureKind.PARSE
    assert "finish_reason='length'" in caplog.text
    assert "android-kotlin" in caplog.text
    assert "len(content)=" in caplog.text and "len(content)=0" not in caplog.text


def test_fenced_content_surfaces_excerpt(caplog):
    content = "```json\n" + _valid_content() + "\n```"
    body = _body(content)
    result = _run(body, {"title": "Fenced"})
    assert isinstance(result, ClassifyFailure)
    assert result.kind is ClassifyFailureKind.PARSE
    assert "```json" in caplog.text


def test_valid_json_returns_dict_no_warning(caplog):
    body = _body(_valid_content())
    assert _run(body, {"title": "Valid"}) == VALID
    assert "parse failed" not in caplog.text


def test_request_exception_keeps_message(caplog):
    def raising(*a, **k):
        raise requests.RequestException("boom")

    result = classify_summarize("some text", {"title": "X"}, post_fn=raising)
    assert isinstance(result, ClassifyFailure)
    assert result.kind is ClassifyFailureKind.REQUEST
    assert "LLM request failed" in caplog.text
    assert "content_excerpt" not in caplog.text


def test_post_fn_body_disables_thinking_and_raises_max_tokens():
    bodies = []

    def post(*args, **kwargs):
        bodies.append(kwargs["json"])
        return _StubPost(_body(_valid_content()))

    classify_summarize("some text", {"title": "t"}, post_fn=post)
    assert len(bodies) == 1
    assert bodies[0]["thinking"] == {"type": "disabled"}
    assert bodies[0]["max_tokens"] == 4000
    assert bodies[0]["response_format"] == {"type": "json_object"}
    assert bodies[0]["temperature"] == 0.3


def test_malformed_twice_then_valid_retries_with_corrective_message():
    responses = [
        _StubPost(_body("{bad")),
        _StubPost(_body('{"domain":')),
        _StubPost(_body(_valid_content())),
    ]
    calls = []

    def post(*args, **kwargs):
        calls.append(kwargs["json"])
        return responses[len(calls) - 1]

    result = classify_summarize("some text", {"title": "t"}, post_fn=post)

    assert result == VALID
    assert len(calls) == 3
    first_error = "Expecting property name enclosed in double quotes"
    assert (
        "Your previous response was not valid JSON"
        in calls[1]["messages"][-1]["content"]
    )
    assert first_error in calls[1]["messages"][-1]["content"]
    assert (
        "Your previous response was not valid JSON"
        in calls[2]["messages"][-1]["content"]
    )
    assert first_error in calls[2]["messages"][-1]["content"]


def test_validation_failure_retries_with_corrective_message():
    invalid = dict(VALID, domain="not-a-domain")
    responses = [
        _StubPost(_body(json.dumps(invalid))),
        _StubPost(_body(_valid_content())),
    ]
    calls = []

    def post(*args, **kwargs):
        calls.append(kwargs["json"])
        return responses[len(calls) - 1]

    result = classify_summarize("some text", {"title": "t"}, post_fn=post)

    assert result == VALID
    assert len(calls) == 2
    correction = calls[1]["messages"][-1]["content"]
    assert "Your previous response was not valid JSON" in correction
    assert "invalid domain 'not-a-domain'" in correction


def test_always_malformed_returns_parse_failure_with_diagnostics():
    content = "not json"
    usage = {"completion_tokens": 5}
    posts = 0

    def post(*args, **kwargs):
        nonlocal posts
        posts += 1
        return _StubPost(_body(content, finish_reason="stop", usage=usage))

    result = classify_summarize("some text", {"title": "t"}, post_fn=post)

    assert isinstance(result, ClassifyFailure)
    assert result.kind is ClassifyFailureKind.PARSE
    assert result.attempts == 3
    assert "line 1 column" in result.detail
    assert result.finish_reason == "stop"
    assert result.usage == usage
    assert result.excerpt == content
    assert posts == 3


def test_always_invalid_returns_validation_failure_with_diagnostics():
    invalid = dict(VALID, domain="not-a-domain")
    content = json.dumps(invalid)
    usage = {"completion_tokens": 7}

    def post(*args, **kwargs):
        return _StubPost(_body(content, finish_reason="stop", usage=usage))

    result = classify_summarize("some text", {"title": "t"}, post_fn=post)

    assert isinstance(result, ClassifyFailure)
    assert result.kind is ClassifyFailureKind.VALIDATION
    assert result.detail == "invalid domain 'not-a-domain'"
    assert result.attempts == 3
    assert result.finish_reason == "stop"
    assert result.usage == usage
    assert result.excerpt == content


def test_request_failure_is_not_retried():
    calls = 0

    def raising(*args, **kwargs):
        nonlocal calls
        calls += 1
        raise requests.RequestException("boom")

    result = classify_summarize("some text", {"title": "X"}, post_fn=raising)

    assert result == ClassifyFailure(ClassifyFailureKind.REQUEST, "boom", attempts=1)
    assert calls == 1


def test_no_api_key_is_not_retried(monkeypatch):
    monkeypatch.setattr("kb_pipeline.llm.LLM_API_KEY", "")
    calls = 0

    def post(*args, **kwargs):
        nonlocal calls
        calls += 1
        raise AssertionError("post_fn should not be called")

    result = classify_summarize("some text", {"title": "X"}, post_fn=post)

    assert result == ClassifyFailure(
        ClassifyFailureKind.NO_API_KEY, "LLM_API_KEY not set", attempts=1
    )
    assert calls == 0
