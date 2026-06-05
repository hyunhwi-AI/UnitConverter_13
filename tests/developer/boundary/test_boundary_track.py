"""Track 2 (Developer) — ECB Boundary layer."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from parser import parse

pytestmark = [pytest.mark.developer, pytest.mark.ecb_boundary]

_ROOT = Path(__file__).resolve().parents[3]


def test_D_B01_parser_FR_01_p0() -> None:
    """Parser (FR-01): meter:2.5 → ParsedInput(2.5, meter)."""
    result = parse("meter:2.5")

    assert result.value == 2.5
    assert result.unit == "meter"


def test_D_B02_registry_NFR_01_p0() -> None:
    """Registry (NFR-01, EXT-01~02): default units + OCP register."""
    from registry import default_units, register_unit

    units = register_unit("inch", 0.0254, default_units())
    assert "inch" in units


def test_D_B03_converter_FR_02_p0() -> None:
    """Converter (FR-02, FR-09): meter-hub conversion."""
    from converter import convert
    from models import ParsedInput
    from registry import default_units

    parsed = ParsedInput(2.5, "meter")
    result = convert(parsed, default_units(), ["feet"])
    assert "feet" in result
    assert result["feet"] == pytest.approx(8.2021, rel=1e-2)


def test_D_B04_printer_FR_06_p0() -> None:
    """Printer (FR-06~08, EXT-03): warnings and dual display."""
    from models import ParsedInput
    from printer import format_output

    parsed = ParsedInput(1.8, "meter")
    converted = {"feet": 5.9055}
    result = format_output(parsed, converted, for_region="US", dual=True)
    assert result.warnings


def test_D_B05_validator_FR_03_p0() -> None:
    """Validator (FR-03~05): negative, format, unknown unit."""
    from models import ParsedInput
    from validator import validate

    with pytest.raises(ValueError, match="negative|음수"):
        validate(ParsedInput(-1.0, "meter"), frozenset({"meter", "feet"}))


def test_D_B06_cli_argv_p0() -> None:
    """CLI / argv (PRD §10): argv-style invocation."""
    proc = subprocess.run(
        [sys.executable, str(_ROOT / "UnitConverter.py"), "meter:2.5"],
        capture_output=True,
        text=True,
        cwd=_ROOT,
        check=False,
    )
    assert proc.returncode == 0
    assert "feet" in proc.stdout.lower()
