"""Entity: domain types (stdlib only — no Control/Boundary imports)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ParsedInput:
    """FR-01: parsed value and canonical unit name."""

    value: float
    unit: str


@dataclass(frozen=True)
class ConversionLine:
    """Single formatted conversion output line."""

    text: str


@dataclass(frozen=True)
class ConversionResult:
    """D-E02: conversion output bundle."""

    lines: tuple[ConversionLine, ...]
    warnings: tuple[str, ...] = ()
