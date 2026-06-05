"""Boundary: input string → ParsedInput (FR-01)."""

from __future__ import annotations

import re

from models import ParsedInput
from registry import default_units
from validator import validate

_ALIASES: dict[str, str] = {
    "meter": "meter",
    "meters": "meter",
    "m": "meter",
    "미터": "meter",
    "feet": "feet",
    "foot": "feet",
    "ft": "feet",
    "피트": "feet",
    "yard": "yard",
    "yards": "yard",
    "yd": "yard",
    "야드": "yard",
    "centimeter": "centimeter",
    "centimeters": "centimeter",
    "cm": "centimeter",
    "센티미터": "centimeter",
    "inch": "inch",
    "inches": "inch",
    "in": "inch",
}


def _canonical(unit_raw: str) -> str:
    key = unit_raw.strip()
    lower = key.lower()
    if lower in _ALIASES:
        return _ALIASES[lower]
    if key in _ALIASES:
        return _ALIASES[key]
    return lower


def parse(input_str: str) -> ParsedInput:
    """Parse user input into value and unit."""
    text = input_str.strip()
    if not text or "/" in text:
        raise ValueError("invalid format")

    value: float | None = None
    unit_raw: str | None = None

    if ":" in text:
        left, right = text.split(":", 1)
        left, right = left.strip(), right.strip()
        if not left or not right:
            raise ValueError("invalid format")
        try:
            value = float(right)
        except ValueError as exc:
            raise ValueError("invalid format") from exc
        unit_raw = left
    else:
        match = re.match(r"^([+-]?\d*\.?\d+)\s*([a-zA-Z가-힣]+)$", text)
        if match:
            value = float(match.group(1))
            unit_raw = match.group(2)
        else:
            match = re.match(r"^([+-]?\d*\.?\d+)([a-zA-Z]+)$", text)
            if match:
                value = float(match.group(1))
                unit_raw = match.group(2)
            else:
                raise ValueError("invalid format")

    unit = _canonical(unit_raw)
    parsed = ParsedInput(value, unit)
    validate(parsed, frozenset(default_units().keys()))
    return parsed
