"""Control: use-case orchestration (Parser → Registry → Converter → Printer)."""

from __future__ import annotations

from models import ConversionResult


def convert_input(
    input_str: str,
    *,
    for_region: str | None = None,
    dual: bool = False,
    all_units: bool = False,
    output_format: str = "table",
) -> ConversionResult:
    """End-to-end conversion workflow. GREEN: D-C01."""
    raise NotImplementedError("D-C01 — implement in GREEN")
