"""Reference-only tests are not collected when learner code is under test."""

from pathlib import Path

import pytest


def pytest_ignore_collect(collection_path: Path, config: pytest.Config) -> bool | None:
    if collection_path.name == "test_reference_baselines.py":
        return config.getoption("--target") == "questions" or None
    return None
