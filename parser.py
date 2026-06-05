"""Boundary: input string → ParsedInput (FR-01)."""

from __future__ import annotations

import re

from models import ParsedInput
from registry import canonical_unit, default_units
from validator import validate


def parse(input_str: str) -> ParsedInput:
    """Parse and validate user input into value and canonical unit."""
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

    parsed = ParsedInput(value, canonical_unit(unit_raw))
    validate(parsed, frozenset(default_units().keys()))
    return parsed
