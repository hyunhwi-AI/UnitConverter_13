"""Track 1 (Customer): PRD §8 Given/Then — Mom Test pain → Test ID."""

from __future__ import annotations

import pytest

from parser import parse
from tests._manifest import customer_case

pytestmark = pytest.mark.customer


# --- PRD Phase 1: Job D funnel + 실수 방지 + 기본 출력 ---


def test_FR_01_parsing_p0() -> None:
    """Given meter:2.5 → Then value=2.5, unit=meter (Job D ritual 입력)."""
    case = customer_case("FR-01")
    given = case["given"]

    result = parse(given)

    assert result.value == 2.5
    assert result.unit == "meter"


def test_FR_01a_abbreviation_parsing_p2() -> None:
    """Given 100 m → Then value=100, unit=meter."""
    case = customer_case("FR-01a")
    result = parse(case["given"])
    assert result.value == 100.0
    assert result.unit == "meter"


def test_FR_01b_korean_parsing_p2() -> None:
    """Given 1.8 미터 → Then value=1.8, unit=meter (가구 메일 funnel)."""
    case = customer_case("FR-01b")
    result = parse(case["given"])
    assert result.value == 1.8
    assert result.unit == "meter"


def test_FR_02_default_dual_output_p0(cli_runner) -> None:
    """Given meter:2.5 → Then meter·feet 출력 (yard는 --all)."""
    case = customer_case("FR-02")
    proc = cli_runner(case["given"])
    assert proc.returncode == 0
    assert "feet" in proc.stdout
    assert "yard" not in proc.stdout


def test_FR_03_unknown_unit_p0() -> None:
    """Given cubit:1 → Then 명확한 에러."""
    case = customer_case("FR-03")
    with pytest.raises(ValueError, match="cubit|unknown|미등록"):
        parse(case["given"])


def test_FR_04_negative_rejected_p0() -> None:
    """Given meter:-1 → Then 거부/예외."""
    case = customer_case("FR-04")
    with pytest.raises(ValueError, match="negative|음수"):
        parse(case["given"])


def test_FR_05_format_error_p0() -> None:
    """Given meter / abc → Then 형식 에러."""
    case = customer_case("FR-05")
    with pytest.raises(ValueError, match="format|형식|invalid"):
        parse(case["given"])


def test_NFR_02_srp_modules_p0() -> None:
    """Then Parser, Registry, Converter, Printer 분리 — workflows end-to-end."""
    from workflows import convert_input

    result = convert_input("meter:2.5")
    assert result.lines


# --- PRD Phase 2: Job A — 가구 오배송 pain ---


def test_FR_06_receiver_unit_warning_p0(cli_runner) -> None:
    """Given --for US + 1.8m → Then ft 불일치 경고 + ft 값."""
    proc = cli_runner("1.8m", "--for", "US")
    assert proc.returncode == 0
    assert "ft" in proc.stdout.lower() or "feet" in proc.stdout.lower()
    assert "⚠" in proc.stdout or "경고" in proc.stdout or "warning" in proc.stdout.lower()


def test_FR_07_dual_notation_p0(cli_runner) -> None:
    """Given --dual + 180cm → Then 180 cm (5.91 ft)."""
    proc = cli_runner("180cm", "--dual")
    assert proc.returncode == 0
    assert "5.91" in proc.stdout
    assert "ft" in proc.stdout.lower() or "feet" in proc.stdout.lower()


# --- PRD Phase 3: OCP + units.json ---


def test_NFR_01_ocp_register_p0() -> None:
    """Given inch 추가 → Then Converter 수정 없이 등록만으로 추가."""
    from registry import default_units, register_unit

    units = default_units()
    updated = register_unit("inch", 0.0254, units)
    assert "inch" in updated


def test_EXT_01_units_json_p1() -> None:
    """Given units.json → Then 비율 반영."""
    from registry import default_units

    units = default_units()
    assert "meter" in units
    assert units["meter"] == pytest.approx(1.0)


def test_EXT_02_dynamic_register_p1() -> None:
    """Given cubit 등록 → Then 즉시 변환."""
    from registry import default_units, register_unit

    units = register_unit("cubit", 0.4572, default_units())
    assert units["cubit"] == pytest.approx(0.4572)


# --- PRD Phase 4: Job B·C + 확장 ---


def test_FR_08_audience_preset_p1(cli_runner) -> None:
    """Given --for UK + 10m → Then yard 우선 출력 (보고서 Q&A)."""
    proc = cli_runner("10m", "--for", "UK")
    assert proc.returncode == 0
    assert "yard" in proc.stdout.lower()


def test_FR_09_one_way_sense_p1(cli_runner) -> None:
    """Given 12feet → Then ≈ 3.66 m 강조 (영화 몰입)."""
    case = customer_case("FR-09")
    proc = cli_runner(case["given"])
    assert proc.returncode == 0
    assert "3.66" in proc.stdout


def test_FR_02_ext_all_units_p1(cli_runner) -> None:
    """Given --all + meter:2.5 → Then feet≈8.20, yard≈2.73 등."""
    proc = cli_runner("meter:2.5", "--all")
    assert proc.returncode == 0
    assert "yard" in proc.stdout.lower()


def test_EXT_03_json_format_p2(cli_runner) -> None:
    """Given --format json → Then JSON 출력."""
    proc = cli_runner("meter:2.5", "--format", "json")
    assert proc.returncode == 0
    assert "{" in proc.stdout
