"""Conservative credential redaction for externally persisted evidence."""

from __future__ import annotations

import re
from typing import Any

_SENSITIVE_KEYS = re.compile(
    r"^(api_?key|access_?token|password|authorization|credential|client_secret|private_key)$",
    re.I,
)
_INLINE_PATTERNS = (
    re.compile(r"(?i)bearer\s+[a-z0-9._~+/=-]{12,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bgh[opusr]_[A-Za-z0-9]{20,}\b"),
)


def redact(value: Any, *, key: str = "") -> Any:
    if _SENSITIVE_KEYS.search(key) and "synthetic" not in key.casefold():
        return "[REDACTED]"
    if isinstance(value, dict):
        return {str(child_key): redact(child, key=str(child_key)) for child_key, child in value.items()}
    if isinstance(value, list):
        return [redact(item, key=key) for item in value]
    if isinstance(value, tuple):
        return [redact(item, key=key) for item in value]
    if isinstance(value, str):
        redacted = value
        for pattern in _INLINE_PATTERNS:
            redacted = pattern.sub("[REDACTED]", redacted)
        return redacted
    return value
