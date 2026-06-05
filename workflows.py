"""Control: use-case orchestration (Entity-only imports; Boundary wired via composition)."""

from __future__ import annotations

from typing import Any, Callable

from models import ConversionResult, ParsedInput

ParseFn = Callable[[str], ParsedInput]
DefaultUnitsFn = Callable[[], dict[str, float]]
ValidateFn = Callable[[ParsedInput, frozenset[str]], None]
ConvertFn = Callable[[ParsedInput, dict[str, float], list[str]], dict[str, float]]
FormatOutputFn = Callable[..., ConversionResult]

_BOUNDARIES: dict[str, Any] | None = None

_STANDARD_TARGETS = ("meter", "feet", "yard")


def wire(
    *,
    parse: ParseFn,
    default_units: DefaultUnitsFn,
    validate: ValidateFn,
    convert: ConvertFn,
    format_output: FormatOutputFn,
) -> None:
    """Install Boundary adapters (composition root only)."""
    global _BOUNDARIES
    _BOUNDARIES = {
        "parse": parse,
        "default_units": default_units,
        "validate": validate,
        "convert": convert,
        "format_output": format_output,
    }


def _deps() -> dict[str, Any]:
    if _BOUNDARIES is None:
        raise RuntimeError("workflows not wired; import composition before convert_input")
    return _BOUNDARIES


def resolve_target_units(
    parsed: ParsedInput,
    units: dict[str, float],
    *,
    for_region: str | None,
    dual: bool,
    all_units: bool,
) -> list[str]:
    """Single source for conversion targets and table display order."""
    if all_units:
        return [name for name in _STANDARD_TARGETS if name in units]
    if for_region == "UK":
        return ["yard", "meter", "feet"]
    if parsed.unit == "feet" and not dual:
        return ["meter", "feet"]
    return ["meter", "feet"]


def convert_input(
    input_str: str,
    *,
    for_region: str | None = None,
    dual: bool = False,
    all_units: bool = False,
    output_format: str = "table",
) -> ConversionResult:
    """End-to-end conversion workflow."""
    boundary = _deps()
    parsed = boundary["parse"](input_str)
    units = boundary["default_units"]()
    boundary["validate"](parsed, frozenset(units.keys()))

    target_units = resolve_target_units(
        parsed, units, for_region=for_region, dual=dual, all_units=all_units
    )
    converted = boundary["convert"](parsed, units, target_units)
    return boundary["format_output"](
        parsed,
        converted,
        display_order=target_units,
        for_region=for_region,
        dual=dual,
        output_format=output_format,
    )
