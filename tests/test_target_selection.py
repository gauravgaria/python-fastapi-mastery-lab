"""Tests for the --target mechanism itself.

The end-to-end cases run pytest in a temporary project with fake exercises, so their outcome
never depends on how far the learner has progressed.
"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tests.target_support import SolutionImportBlocker, exercise_stem, module_name_for

TESTS_DIR = Path(__file__).parent

FAKE_TEST = """
import sys

def test_answer(impl):
    assert impl.answer() == 42

def test_questions_run_never_loads_solutions(impl, exercise_target):
    if exercise_target == "questions":
        assert not [m for m in sys.modules if ".solutions" in m]
"""


@pytest.mark.parametrize(
    ("module_name", "stem"),
    [
        ("tests.labs.p01.test_p01_01_syntax", "p01_01_syntax"),
        ("tests.labs.p07.test_p07_03_isolation_postgres", "p07_03_isolation"),
        ("test_c01_reverse", "c01_reverse"),
        ("tests.dsa.d11.test_d11_q01_window", "d11_q01_window"),
    ],
)
def test_exercise_stem(module_name: str, stem: str) -> None:
    assert exercise_stem(module_name) == stem


def test_unknown_target_and_exercise_are_rejected(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        module_name_for("c01_reverse", "answers", tmp_path)
    with pytest.raises(LookupError):
        module_name_for("c99_missing", "solutions", tmp_path)


def test_blocker_rejects_only_solution_imports() -> None:
    blocker = SolutionImportBlocker()
    for name in ("labs.solutions.x", "coding_problems.solutions.y", "dsa.solutions.z"):
        with pytest.raises(ImportError):
            blocker.find_spec(name)
    assert blocker.find_spec("labs.questions.x") is None
    assert blocker.find_spec("dsa.shared") is None


@pytest.mark.parametrize("target", ["questions", "solutions"])
def test_dsa_exercises_resolve_inside_their_module_package(tmp_path: Path, target: str) -> None:
    package = tmp_path / "dsa" / target / "d11_patterns"
    package.mkdir(parents=True)
    (package / "d11_q01_window.py").touch()
    assert module_name_for("d11_q01_window", target, tmp_path) == (
        f"dsa.{target}.d11_patterns.d11_q01_window"
    )
    with pytest.raises(LookupError):
        module_name_for("d12_q01_window", target, tmp_path)


@pytest.fixture
def fake_project(tmp_path: Path) -> Path:
    (tmp_path / "tests").mkdir()
    for name in ("__init__.py", "conftest.py", "target_support.py"):
        shutil.copy(TESTS_DIR / name, tmp_path / "tests" / name)
    (tmp_path / "tests" / "test_c99_fake.py").write_text(FAKE_TEST)
    (tmp_path / "pytest.ini").write_text("[pytest]\npythonpath = .\n")
    for target, body in (
        ("questions", "raise NotImplementedError('C99 todo')"),
        ("solutions", "return 42"),
    ):
        package = tmp_path / "coding_problems" / target
        package.mkdir(parents=True)
        (package / "__init__.py").touch()
        (package / "c99_fake.py").write_text(f"def answer():\n    {body}\n")
    (tmp_path / "coding_problems" / "__init__.py").touch()
    return tmp_path


def _run(project: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "pytest", "tests", "-p", "no:cacheprovider", *args],
        cwd=project,
        capture_output=True,
        text=True,
        timeout=60,
    )


@pytest.mark.parametrize("args", [(), ("--target=solutions",)])
def test_solutions_is_the_default_and_passes(fake_project: Path, args: tuple[str, ...]) -> None:
    result = _run(fake_project, *args)
    assert result.returncode == 0, result.stdout
    assert "exercise target: solutions" in result.stdout


def test_questions_target_fails_loudly_on_todo(fake_project: Path) -> None:
    result = _run(fake_project, "--target=questions")
    assert result.returncode == 1, result.stdout
    assert "NotImplementedError: C99 todo" in result.stdout
    assert "1 failed, 1 passed" in result.stdout
    assert "skipped" not in result.stdout


def test_invalid_target_is_a_usage_error(fake_project: Path) -> None:
    assert _run(fake_project, "--target=everything").returncode == 4
