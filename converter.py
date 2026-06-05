"""Boundary: meter-hub conversion (FR-02, FR-09)."""

from __future__ import annotations

from models import ParsedInput


def convert(parsed: ParsedInput, units: dict[str, float], target_units: list[str]) -> dict[str, float]:
    """Convert parsed input to target units. GREEN: FR-02, FR-09."""
    raise NotImplementedError("FR-02 / FR-09 — implement in GREEN")
