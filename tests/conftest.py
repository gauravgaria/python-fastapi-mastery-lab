"""Run one set of behavioural tests against learner code or reference solutions.

uv run pytest tests/labs/p01 --target=questions
uv run pytest tests/labs/p01 --target=solutions   # default
"""

import importlib
from pathlib import Path
from types import ModuleType

import pytest

from tests.target_support import (
    DEFAULT_TARGET,
    TARGETS,
    SolutionImportBlocker,
    exercise_stem,
    module_name_for,
)

ROOT = Path(__file__).resolve().parents[1]
_blocker = SolutionImportBlocker()


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--target",
        choices=TARGETS,
        default=DEFAULT_TARGET,
        help="implementation under test: learner 'questions' or reference 'solutions' (default)",
    )


def pytest_configure(config: pytest.Config) -> None:
    if config.getoption("--target") == "questions":
        _blocker.install()


def pytest_unconfigure(config: pytest.Config) -> None:
    _blocker.uninstall()


def pytest_report_header(config: pytest.Config) -> str:
    return f"exercise target: {config.getoption('--target')}"


@pytest.fixture(scope="session")
def exercise_target(request: pytest.FixtureRequest) -> str:
    # A distinctive name: tests may well parametrize an argument called "target".
    return request.config.getoption("--target")


@pytest.fixture
def impl(request: pytest.FixtureRequest, exercise_target: str) -> ModuleType:
    """The implementation module matching the requesting test file's name."""
    stem = exercise_stem(request.module.__name__)
    return importlib.import_module(module_name_for(stem, exercise_target, ROOT))
