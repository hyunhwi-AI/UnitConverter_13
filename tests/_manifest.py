"""Manifest helpers for UI Track tests."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

MANIFEST_PATH = Path(__file__).parent / "manifest.json"


def load_manifest() -> dict[str, Any]:
    with MANIFEST_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def customer_case(test_id: str) -> dict[str, Any]:
    for case in load_manifest().get("customer", []):
        if case["id"] == test_id:
            return case
    raise KeyError(f"Unknown customer Test ID: {test_id}")
