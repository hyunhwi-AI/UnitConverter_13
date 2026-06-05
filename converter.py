"""Boundary: meter-hub conversion (FR-02, FR-09)."""

from __future__ import annotations

from models import ParsedInput


def convert(parsed: ParsedInput, units: dict[str, float], target_units: list[str]) -> dict[str, float]:
    """Convert parsed input to target units."""
    if parsed.unit not in units:
        raise ValueError(f"Unknown unit: {parsed.unit}")

    meters = parsed.value * units[parsed.unit]
    return {target: meters / units[target] for target in target_units if target in units}
