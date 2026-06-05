"""Dual-Track TDD harness — shared pytest hooks (no test bodies)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

MANIFEST_PATH = Path(__file__).parent / "manifest.json"


def _load_manifest() -> dict[str, Any]:
    with MANIFEST_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def _priority_marker(priority: str) -> str:
    return {"P0": "p0", "P1": "p1", "P2": "p2"}.get(priority, "p0")


@pytest.fixture(scope="session")
def manifest() -> dict[str, Any]:
    return _load_manifest()


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    """Parametrize UI Track (customer) from manifest.json."""
    if "customer_case" not in metafunc.fixturenames:
        return

    cases = _load_manifest().get("customer", [])
    metafunc.parametrize(
        "customer_case",
        cases,
        ids=[c["id"] for c in cases],
    )


def pytest_collection_modifyitems(
    config: pytest.Config,
    items: list[pytest.Item],
) -> None:
    """Auto-apply priority markers on customer-track items."""
    for item in items:
        if "customer_case" not in item.fixturenames:
            continue
        case = item.callspec.params["customer_case"]  # type: ignore[attr-defined]
        marker = _priority_marker(case.get("priority", "P0"))
        item.add_marker(getattr(pytest.mark, marker))
