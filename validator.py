"""Boundary: negative, format, unknown unit (FR-03~05)."""

from __future__ import annotations

from models import ParsedInput


def validate(parsed: ParsedInput, known_units: frozenset[str]) -> None:
    """Raise on invalid input. GREEN: FR-03~05."""
    raise NotImplementedError("FR-03~05 — implement in GREEN")
