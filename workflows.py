"""Control: use-case orchestration (Parser → Registry → Converter → Printer)."""

from __future__ import annotations

from converter import convert
from models import ConversionResult
from parser import parse
from printer import format_output
from registry import default_units
from validator import validate


def convert_input(
    input_str: str,
    *,
    for_region: str | None = None,
    dual: bool = False,
    all_units: bool = False,
    output_format: str = "table",
) -> ConversionResult:
    """End-to-end conversion workflow."""
    parsed = parse(input_str)
    units = default_units()
    validate(parsed, frozenset(units.keys()))

    if all_units:
        target_units = [name for name in ("meter", "feet", "yard") if name in units]
    elif for_region == "UK":
        target_units = ["yard", "meter", "feet"]
    elif parsed.unit == "feet" and not dual:
        target_units = ["meter", "feet"]
    else:
        target_units = ["meter", "feet"]

    converted = convert(parsed, units, target_units)
    return format_output(
        parsed,
        converted,
        for_region=for_region,
        dual=dual,
        all_units=all_units,
        output_format=output_format,
    )
