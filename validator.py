"""Boundary: negative, format, unknown unit (FR-03~05)."""

from __future__ import annotations

from models import ParsedInput


def validate(parsed: ParsedInput, known_units: frozenset[str]) -> None:
    """Raise on invalid input."""
    if parsed.value < 0:
        raise ValueError("음수는 허용되지 않습니다 (negative value)")
    if parsed.unit not in known_units:
        raise ValueError(f"Unknown unit (미등록): {parsed.unit}")
