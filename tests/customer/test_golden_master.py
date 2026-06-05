"""Golden Master — CLI argv + stdout snapshots (REFACTOR 회귀 방지)."""

from __future__ import annotations

import pytest

from tests._golden import discover_golden_cases

pytestmark = [pytest.mark.customer, pytest.mark.golden]

_GOLDEN_CLI_CASES = discover_golden_cases()


@pytest.mark.parametrize("test_id,argv", _GOLDEN_CLI_CASES, ids=[case[0] for case in _GOLDEN_CLI_CASES])
def test_golden_cli_stdout(cli_runner, golden, test_id: str, argv: tuple[str, ...]) -> None:
    """Given golden/*.argv.json → Then stdout matches golden/*.stdout."""
    proc = cli_runner(*argv)
    assert proc.returncode == 0, proc.stderr
    golden(test_id, proc.stdout)
