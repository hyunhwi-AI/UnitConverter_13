"""Track 1 (Customer): PRD §8 Given/Then — skeleton only."""

from __future__ import annotations

from typing import Any

import pytest

pytestmark = pytest.mark.customer


@pytest.mark.skip(reason="Harness skeleton — implement Customer track (Given/Then)")
def test_customer_case(customer_case: dict[str, Any]) -> None:
    """Placeholder: wire Given/Then from manifest per Test ID."""
    ...
