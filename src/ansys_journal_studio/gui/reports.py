"""Diagnostic report formats and official documentation allow-list."""

from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from enum import Enum
from urllib.parse import urlparse

ALLOWED_DOC_DOMAINS = frozenset({"ansys.com", "docs.ansys.com", "ansyshelp.ansys.com"})


def _plain(value):
    if is_dataclass(value):
        return {key: _plain(item) for key, item in asdict(value).items()}
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, dict):
        return {str(key): _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return value


def to_json(diagnostics) -> str:
    return json.dumps([_plain(item) for item in diagnostics], ensure_ascii=False, indent=2)


def to_markdown(diagnostics) -> str:
    lines = ["# ANSYS Journal Studio lint report", ""]
    for item in diagnostics:
        values = _plain(item)
        file_name = values.get("file_path", values.get("file_name", ""))
        line = values.get("line") or 1
        code = values.get("code", values.get("rule_id", ""))
        level = getattr(values.get("severity", "info"), "value", values.get("severity", "info"))
        lines.append(f"- **{str(level).upper()} {code}** {file_name}:{line} {values.get('message', '')}")
    return "\n".join(lines) + "\n"


def allowed_documentation_url(url: str) -> bool:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    return parsed.scheme == "https" and any(host == domain or host.endswith("." + domain)
                                             for domain in ALLOWED_DOC_DOMAINS)
