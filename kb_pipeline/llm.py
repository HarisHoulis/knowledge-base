import json
import logging
from dataclasses import dataclass
from enum import Enum
from typing import Any, Callable, Optional, Union

import requests

from .config import (
    LLM_API_KEY,
    LLM_API_URL,
    LLM_MODEL,
    OUT_OF_SCOPE,
    SYSTEM_PROMPT,
    VALID_DOMAINS,
)

logger = logging.getLogger(__name__)


class ClassifyFailureKind(str, Enum):
    NO_API_KEY = "no_api_key"
    REQUEST = "request"
    PARSE = "parse"
    VALIDATION = "validation"


@dataclass(frozen=True)
class ClassifyFailure:
    kind: ClassifyFailureKind
    detail: str = ""
    attempts: int = 1
    finish_reason: Optional[str] = None
    usage: Optional[dict[str, Any]] = None
    excerpt: Optional[str] = None


def validate_llm_output(data: dict[str, Any]) -> list[str]:
    required = ["domain", "subdomain", "concept", "title", "summary", "key_points"]
    errors: list[str] = []
    for field in required:
        if field not in data:
            errors.append(f"missing '{field}'")
    if (
        "domain" in data
        and data["domain"] not in VALID_DOMAINS
        and data["domain"] != OUT_OF_SCOPE
    ):
        errors.append(f"invalid domain '{data['domain']}'")
    if "key_points" in data and not isinstance(data["key_points"], list):
        errors.append("'key_points' must be a list")
    return errors


def classify_summarize(
    text: str,
    meta: dict[str, Any],
    audit_feedback: Optional[str] = None,
    *,
    post_fn: Optional[Callable[..., Any]] = None,
) -> Union[dict[str, Any], ClassifyFailure]:
    if not LLM_API_KEY:
        logger.warning("  [!] LLM_API_KEY not set, skipping LLM")
        return ClassifyFailure(ClassifyFailureKind.NO_API_KEY, "LLM_API_KEY not set")

    meta_text = (
        f"Title: {meta.get('title', '')}\nAuthor: {meta.get('author', '')}\n"
        f"URL: {meta.get('link', '')}\nDate: {meta.get('published', '')}"
    )
    current_prompt = f"{meta_text}\n\n---\n\n{text[:15000]}"
    if audit_feedback:
        current_prompt += (
            "\n\n---\nPrevious audit feedback — please address these issues:\n"
        )
        current_prompt += audit_feedback
    for attempt in range(1, 4):
        body: Any = {}
        content = ""
        kind = ClassifyFailureKind.PARSE
        try:
            r = (post_fn or requests.post)(
                f"{LLM_API_URL}/chat/completions",
                headers={"Authorization": f"Bearer {LLM_API_KEY}"},
                json={
                    "model": LLM_MODEL,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": current_prompt},
                    ],
                    "response_format": {"type": "json_object"},
                    "temperature": 0.3,
                    "max_tokens": 4000,
                    "thinking": {"type": "disabled"},
                },
                timeout=60,
            )
            r.raise_for_status()
            body = r.json()
            content = body["choices"][0]["message"]["content"]
            content = content if isinstance(content, str) else ""
            data = json.loads(content)
        except requests.RequestException as e:
            logger.warning("  [!] LLM request failed: %s", e)
            return ClassifyFailure(ClassifyFailureKind.REQUEST, str(e), attempt)
        except (json.JSONDecodeError, KeyError, IndexError, TypeError) as e:
            detail = str(e)
        else:
            errors = validate_llm_output(data)
            if not errors:
                return data
            detail = "; ".join(errors)
            kind = ClassifyFailureKind.VALIDATION

        body = body if isinstance(body, dict) else {}
        c0 = (body.get("choices") or [{}])[0]
        finish_reason = c0.get("finish_reason") if isinstance(c0, dict) else None
        usage = body.get("usage") or None
        excerpt = (content[:200] + "...") if len(content) > 200 else content
        if kind is ClassifyFailureKind.PARSE:
            logger.warning(
                "  [!] LLM response parse failed: %s | %s",
                detail,
                f"title={meta.get('title', '')!r} | finish_reason={finish_reason!r} | "
                f"len(content)={len(content)} | usage={usage} | "
                f"content_excerpt={excerpt!r}",
            )
        else:
            logger.warning("  [!] LLM output validation failed: %s", detail)
        if attempt == 3:
            return ClassifyFailure(kind, detail, attempt, finish_reason, usage, excerpt)
        current_prompt += (
            f"\n\nYour previous response was not valid JSON: `{detail}`. "
            "Return exactly one JSON object."
        )
    raise AssertionError("unreachable")
