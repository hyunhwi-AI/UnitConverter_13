"""Composition root: wire Boundary adapters into Control workflows."""

from __future__ import annotations

from converter import convert
from parser import parse
from printer import format_output
from registry import default_units
from validator import validate
import workflows

workflows.wire(
    parse=parse,
    default_units=default_units,
    validate=validate,
    convert=convert,
    format_output=format_output,
)

convert_input = workflows.convert_input
