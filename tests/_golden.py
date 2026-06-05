"""Golden Master helpers — CLI argv + stdout snapshots."""

from __future__ import annotations

import json
from pathlib import Path

GOLDEN_DIR = Path(__file__).parent / "golden"
_ARGV_SUFFIX = ".argv.json"
_STDOUT_SUFFIX = ".stdout"


def golden_argv_path(test_id: str) -> Path:
    return GOLDEN_DIR / f"{test_id}{_ARGV_SUFFIX}"


def golden_stdout_path(test_id: str) -> Path:
    return GOLDEN_DIR / f"{test_id}{_STDOUT_SUFFIX}"


def load_golden_argv(test_id: str) -> tuple[str, ...]:
    """Load CLI argv for a golden Test ID."""
    path = golden_argv_path(test_id)
    if not path.exists():
        raise FileNotFoundError(f"Golden argv missing: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not all(isinstance(arg, str) for arg in data):
        raise ValueError(f"Golden argv must be a JSON string array: {path}")
    return tuple(data)


def discover_golden_cases() -> list[tuple[str, tuple[str, ...]]]:
    """Scan tests/golden/*.argv.json and return (test_id, argv) pairs."""
    if not GOLDEN_DIR.exists():
        return []

    cases: list[tuple[str, tuple[str, ...]]] = []
    for path in sorted(GOLDEN_DIR.glob(f"*{_ARGV_SUFFIX}")):
        test_id = path.name[: -len(_ARGV_SUFFIX)]
        cases.append((test_id, load_golden_argv(test_id)))
    return cases


def assert_golden_stdout(test_id: str, actual: str, *, update: bool = False) -> None:
    """Compare actual stdout to golden file; write when update=True."""
    path = golden_stdout_path(test_id)
    if update:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual, encoding="utf-8")
        return

    if not path.exists():
        raise AssertionError(
            f"Golden stdout missing: {path}. "
            f"Run: pytest tests/customer/test_golden_master.py --update-golden"
        )

    expected = path.read_text(encoding="utf-8")
    if actual == expected:
        return

    import difflib

    argv_path = golden_argv_path(test_id)
    diff = "\n".join(
        difflib.unified_diff(
            expected.splitlines(),
            actual.splitlines(),
            fromfile=f"golden/{test_id}.stdout",
            tofile="actual stdout",
            lineterm="",
        )
    )
    raise AssertionError(
        f"Golden mismatch for {test_id} (argv: {argv_path.name}):\n{diff}"
    )
