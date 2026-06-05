"""Dual-Track TDD harness — shared pytest hooks and fixtures."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

import composition  # noqa: F401 — wire Control ← Boundary before tests use workflows
from tests._manifest import load_manifest

ROOT = Path(__file__).resolve().parent.parent


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--update-golden",
        action="store_true",
        default=False,
        help="Update golden stdout snapshots (requires explicit user approval per .cursorrules)",
    )


def _priority_marker(priority: str) -> str:
    return {"P0": "p0", "P1": "p1", "P2": "p2"}.get(priority, "p0")


@pytest.fixture(scope="session")
def manifest() -> dict[str, Any]:
    return load_manifest()


@pytest.fixture
def cli_runner():
    """Run UnitConverter.py with argv; for UI Track CLI acceptance (Phase 1+)."""

    def _run(*argv: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(ROOT / "UnitConverter.py"), *argv],
            capture_output=True,
            text=True,
            cwd=ROOT,
            check=False,
        )

    return _run


@pytest.fixture
def golden(request: pytest.FixtureRequest):
    """Assert or update golden stdout snapshots."""

    from tests._golden import assert_golden_stdout

    update = request.config.getoption("--update-golden")

    def _assert(test_id: str, stdout: str) -> None:
        assert_golden_stdout(test_id, stdout, update=update)

    return _assert


def pytest_collection_modifyitems(
    config: pytest.Config,
    items: list[pytest.Item],
) -> None:
    """Auto-apply priority markers from test name suffix (_p0 / _p1 / _p2)."""
    for item in items:
        for suffix, marker in (("_p0", "p0"), ("_p1", "p1"), ("_p2", "p2")):
            if suffix in item.name:
                item.add_marker(getattr(pytest.mark, marker))
                break
