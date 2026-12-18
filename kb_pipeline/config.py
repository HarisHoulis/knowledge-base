import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

LLM_API_KEY = os.environ.get("LLM_API_KEY", "")
LLM_API_URL = os.environ.get("LLM_API_URL", "")
LLM_MODEL = os.environ.get("LLM_MODEL", "")

KB_PATH = Path(os.environ.get("KB_PATH", str(Path.home() / "knowledge-base")))
STATE_PATH = Path(
    os.environ.get("KB_STATE", str(Path.home() / ".kb-pipeline" / "state.json"))
)

CONCEPTS_DIR = "concepts"
DRAFTS_DIR = "drafts"

VALID_DOMAINS = {
    "android-kotlin",
    "system-design",
    "python-backend",
    "ai-workflows",
    "engineering-culture",
    "java-tools",
    "web-dev",
}

OUT_OF_SCOPE = "out-of-scope"


@dataclass
class Source:
    id: str
    type: Literal["rss", "youtube"]
    url: str = ""
    channel: str = ""
    playlist: str = ""
    headers: dict[str, str] = field(default_factory=dict)
    cookie_env_var: str = ""


SOURCES_FILE = Path(__file__).parent / "sources.json"


def load_sources() -> list[Source]:
    with SOURCES_FILE.open(encoding="utf-8") as f:
        data = json.load(f)
    if not data:
        raise ValueError(f"{SOURCES_FILE} contains no sources")
    return [Source(**s) for s in data]


SOURCES: list[Source] = load_sources()

SYSTEM_PROMPT = """You are a knowledge-base curator. Given an article or transcript, \
output a JSON object with:
- "domain": one of ["android-kotlin", "system-design", "python-backend", \
"ai-workflows", "engineering-culture", "java-tools", "web-dev"]
- "subdomain": a concise subdomain name
- "concept": short kebab-case identifier (e.g. "structured-concurrency")
- "title": human-readable title
- "summary": 2-4 paragraphs synthesizing the key ideas, with inline \
citations to the source
- "key_points": a list of 2-5 bullet-point takeaways
- "sources": list of {"title": str, "url": str, "author": str, "date": str}
When no listed domain fits the source text (e.g. a personal or off-topic post on a \
mixed blog), set "domain": "out-of-scope" instead of forcing a domain; keep summary \
short and set "key_points" to an empty list.
Respond with a single valid json object only, no prose or markdown, e.g.:
{"domain": "ai-workflows", "subdomain": "coding-agents", "concept": \
"structured-output", "title": "Example Title", "summary": "Two to four paragraphs.", \
"key_points": ["First takeaway"], "sources": [{"title": "Source", "url": \
"https://example.com", "author": "Author", "date": "2026-01-01"}]}
Use only the provided source text and metadata. Do not add names, companies, product \
names, dates, statistics, or acronym expansions not literally present. Preserve \
uncertain or garbled names as written (first name only if that is all given). Metadata \
values are allowed, but never imply unstated facts. Be concise: focus on the central \
thesis and essential points, using only supported claims."""
