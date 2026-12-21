"""Smoke test: proves pytest discovery and the toolchain are wired up."""

import sys


def test_runtime_is_python_312() -> None:
    assert sys.version_info[:2] == (3, 12)


def test_arithmetic_is_deterministic() -> None:
    assert sum(range(5)) == 10
