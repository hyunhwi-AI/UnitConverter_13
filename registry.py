"""Boundary: unit ratios & registration (NFR-01, EXT-01~02)."""

from __future__ import annotations

import json
from pathlib import Path

_UNITS_PATH = Path(__file__).resolve().parent / "config" / "units.json"

_BUILTIN: dict[str, float] = {
    "meter": 1.0,
    "feet": 1 / 3.28084,
    "yard": 1 / 1.09361,
    "centimeter": 0.01,
}


def default_units() -> dict[str, float]:
    """Return unit → meters ratio map."""
    units = dict(_BUILTIN)
    if _UNITS_PATH.exists():
        with _UNITS_PATH.open(encoding="utf-8") as handle:
            loaded = json.load(handle)
        for name, ratio in loaded.items():
            units[name] = float(ratio)
    return units


def register_unit(name: str, meters_ratio: float, units: dict[str, float]) -> dict[str, float]:
    """OCP: add unit without modifying Converter."""
    updated = dict(units)
    updated[name] = meters_ratio
    return updated
