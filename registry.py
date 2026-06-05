"""Boundary: unit ratios & registration (NFR-01, EXT-01~02)."""

from __future__ import annotations


def default_units() -> dict[str, float]:
    """Return unit → meters ratio map. GREEN: NFR-01, EXT-01."""
    raise NotImplementedError("NFR-01 / EXT-01 — implement in GREEN")


def register_unit(name: str, meters_ratio: float, units: dict[str, float]) -> dict[str, float]:
    """OCP: add unit without modifying Converter. GREEN: NFR-01, EXT-02."""
    raise NotImplementedError("EXT-02 — implement in GREEN")
