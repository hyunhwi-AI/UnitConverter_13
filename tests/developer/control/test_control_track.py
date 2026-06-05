"""Track 2 (Developer) — ECB Control layer."""

from __future__ import annotations

import pytest

pytestmark = [pytest.mark.developer, pytest.mark.ecb_control]


def test_D_C01_convert_workflow_p0() -> None:
    """ConvertWorkflow: Parser → Registry → Converter → Printer."""
    from workflows import convert_input

    result = convert_input("meter:2.5")
    assert result.lines


def test_D_C02_validation_pipeline_FR_03_p0() -> None:
    """ValidationPipeline (FR-03~05): reject before convert."""
    from workflows import convert_input

    with pytest.raises(ValueError, match="negative|음수|unknown|미등록|format|형식"):
        convert_input("meter:-1")
