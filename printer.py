"""Boundary: output, warnings, dual display (FR-06~08, EXT-03)."""

from __future__ import annotations

from models import ConversionResult, ParsedInput


def format_output(
    parsed: ParsedInput,
    converted: dict[str, float],
    *,
    for_region: str | None = None,
    dual: bool = False,
    all_units: bool = False,
    output_format: str = "table",
) -> ConversionResult:
    """Format CLI output with optional warnings. GREEN: FR-06~08, EXT-03."""
    raise NotImplementedError("FR-06~08 / EXT-03 — implement in GREEN")
