"""Boundary: output, warnings, dual display (FR-06~08, EXT-03)."""

from __future__ import annotations

import json

from models import ConversionLine, ConversionResult, ParsedInput

_DISPLAY_NAMES: dict[str, str] = {
    "centimeter": "cm",
    "meter": "meter",
    "feet": "feet",
    "yard": "yard",
}


def _display_unit(unit: str) -> str:
    return _DISPLAY_NAMES.get(unit, unit)


def format_output(
    parsed: ParsedInput,
    converted: dict[str, float],
    *,
    display_order: list[str] | None = None,
    for_region: str | None = None,
    dual: bool = False,
    output_format: str = "table",
) -> ConversionResult:
    """Format CLI output with optional warnings."""
    warnings: list[str] = []

    if for_region == "US":
        warnings.append("경고: US 수신 측은 보통 feet(ft) 기준입니다")

    if output_format == "json":
        payload = {
            "input": {"value": parsed.value, "unit": parsed.unit},
            "converted": converted,
            "warnings": warnings,
        }
        return ConversionResult(
            lines=(ConversionLine(json.dumps(payload)),),
            warnings=tuple(warnings),
        )

    lines: list[ConversionLine] = []

    if dual and "feet" in converted:
        feet_val = converted["feet"]
        if parsed.unit == "centimeter":
            lines.append(ConversionLine(f"{int(parsed.value)} cm ({feet_val:.2f} ft)"))
        else:
            lines.append(
                ConversionLine(f"{parsed.value} {_display_unit(parsed.unit)} ({feet_val:.2f} ft)")
            )
        return ConversionResult(lines=tuple(lines), warnings=tuple(warnings))

    order = display_order if display_order is not None else ["meter", "feet"]

    for unit in order:
        if unit not in converted:
            continue
        value = converted[unit]
        if parsed.unit == "feet" and unit == "meter":
            lines.append(ConversionLine(f"{parsed.value} feet = {value:.2f} m"))
        else:
            lines.append(
                ConversionLine(f"{parsed.value} {parsed.unit} = {value:.4g} {_display_unit(unit)}")
            )

    return ConversionResult(lines=tuple(lines), warnings=tuple(warnings))
