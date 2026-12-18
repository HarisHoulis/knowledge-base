import json
import logging
from dataclasses import dataclass
from typing import Any, Callable, Optional, Union

import requests
from requests import RequestException

from .config import LLM_API_KEY, LLM_API_URL, LLM_MODEL

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class AuditFailure:
    reason: str


AuditResult = Union[dict[str, Any], AuditFailure]

CLASSIFICATION_AUDIT_PROMPT = """You are a classification audit assistant. Your job \
is to verify that the assigned domain, subdomain, and concept are appropriate for \
the source text.
Source text:
{source_text}

Assigned classification:
- Domain: {domain}
- Subdomain: {subdomain}
- Concept: {concept}

Check:
1. Is the domain one of the valid domains?
2. Does the source text genuinely relate to this domain?
3. Is the subdomain appropriate within the domain?
4. Does the concept name accurately describe the main topic?

Output ONLY valid JSON with no markdown formatting, using this schema:
{{"pass": true}} or {{"pass": false, "issues": [\
{{"field": "domain|subdomain|concept", "description": "specific issue"}}]}}"""

CONTENT_AUDIT_PROMPT = """You are a content audit assistant. Your job is to verify \
that a draft summary accurately reflects the source text.

Source text:
{source_text}

Draft summary:
{summary}

Fail ONLY for material factual accuracy issues — Hallucinations (claims not \
supported by source metadata/text), Material distortions of meaning, or omission \
of the central thesis/essential point. Pass on minor omissions, paraphrase or \
stylistic differences, and obvious transcription/ASR corrections (normalizing a \
garbled name is not distortion; do not require exhaustive retelling). Report only \
material issues in a bounded list; do not manufacture a failure from nitpicks.
Output ONLY valid JSON with no markdown formatting, using this schema:
{{"pass": true}} or {{"pass": false, "issues": [\
{{"field": "summary", "description": "specific issue"}}]}}"""


def _source_with_metadata(meta: Optional[dict[str, Any]], source_text: str) -> str:
    meta = meta or {}
    return (
        "Source metadata (trusted source evidence — attributions, names, and dates "
        "present here are legitimate and must not be reported as unsupported):\n"
        f"Title: {meta.get('title', '')}\nAuthor: {meta.get('author', '')}\n"
        f"URL: {meta.get('link', '')}\nDate: {meta.get('published', '')}\n\n"
        f"{source_text[:15000]}"
    )


def _call_llm(
    prompt: str, *, post_fn: Optional[Callable[..., Any]] = None
) -> dict[str, Any]:
    call = post_fn or requests.post
    r = call(
        f"{LLM_API_URL}/chat/completions",
        headers={"Authorization": f"Bearer {LLM_API_KEY}"},
        json={
            "model": LLM_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a precise auditor. Output only JSON.",
                },
                {"role": "user", "content": prompt},
            ],
            "response_format": {"type": "json_object"},
            "temperature": 0.1,
            "max_tokens": 4000,
            "thinking": {"type": "disabled"},
        },
        timeout=60,
    )
    r.raise_for_status()
    return r.json()


def classification_audit(
    data: dict[str, Any],
    source_text: str,
    *,
    meta: Optional[dict[str, Any]] = None,
    audit_fn: Optional[Callable[[str], str]] = None,
) -> AuditResult:
    prompt = CLASSIFICATION_AUDIT_PROMPT.format(
        source_text=_source_with_metadata(meta, source_text),
        domain=data.get("domain", ""),
        subdomain=data.get("subdomain", ""),
        concept=data.get("concept", ""),
    )
    return _run_audit(prompt, audit_fn)


def content_audit(
    data: dict[str, Any],
    source_text: str,
    *,
    meta: Optional[dict[str, Any]] = None,
    audit_fn: Optional[Callable[[str], str]] = None,
) -> AuditResult:
    summary = data.get("summary", "")
    prompt = CONTENT_AUDIT_PROMPT.format(
        source_text=_source_with_metadata(meta, source_text), summary=summary
    )
    return _run_audit(prompt, audit_fn)


def _run_audit(
    prompt: str,
    audit_fn: Optional[Callable[[str], str]] = None,
    *,
    post_fn: Optional[Callable[..., Any]] = None,
) -> AuditResult:
    attempt, current_prompt = 0, prompt
    while True:
        attempt += 1
        body: Any = {}
        content = ""
        try:
            if audit_fn:
                raw = audit_fn(current_prompt)
            else:
                body = _call_llm(current_prompt, post_fn=post_fn)
                raw = body["choices"][0]["message"]["content"]
                raw = raw if isinstance(raw, str) else ""
            content = raw
            return json.loads(raw)
        except (RequestException, ConnectionError, LookupError, TypeError) as e:
            logger.warning("audit failed: %s", e)
            return AuditFailure(str(e))
        except json.JSONDecodeError as e:
            choice = (body.get("choices") or [{}])[0]
            usage = body.get("usage") or {}
            excerpt = (content[:200] + "...") if len(content) > 200 else content
            diagnostics = f"len(content)={len(content)} | content_excerpt={excerpt!r}"
            if body:
                finish_reason = choice.get("finish_reason")
                diagnostics += f" | finish_reason={finish_reason!r} | usage={usage}"
            logger.warning("audit failed: %s | %s", e, diagnostics)
            if attempt < 3:
                current_prompt = (
                    f"{prompt}\n\nYour previous response was not valid JSON: "
                    f"`{e}`. Return exactly one JSON object."
                )
                continue
            reason = f"audit parse failed after 3 attempts: {e} | {diagnostics}"
            return AuditFailure(reason)
