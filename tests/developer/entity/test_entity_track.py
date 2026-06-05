"""Track 2 (Developer) — ECB Entity layer."""

from __future__ import annotations

import pytest

from models import ConversionResult, ParsedInput
from parser import parse

pytestmark = [pytest.mark.developer, pytest.mark.ecb_entity]


def test_D_E01_parsed_input_invariants_p0() -> None:
    """ParsedInput / Measure invariants: frozen, value+unit from parser."""
    result = parse("meter:2.5")

    assert isinstance(result, ParsedInput)
    assert result.value == 2.5
    assert result.unit == "meter"
    with pytest.raises(AttributeError):
        result.value = 3.0  # type: ignore[misc]


def test_D_E02_conversion_result_warning_p0() -> None:
    """ConversionResult / Warning payload: lines + warnings from workflow."""
    from workflows import convert_input

    result = convert_input("1.8m", for_region="US", dual=True)

    assert isinstance(result, ConversionResult)
    assert len(result.lines) >= 1
    assert len(result.warnings) >= 1
