"""Resolve which implementation (learner question or reference solution) a test exercises."""

import re
import sys
from collections.abc import Sequence
from importlib.abc import MetaPathFinder
from pathlib import Path

TARGETS = ("questions", "solutions")
DEFAULT_TARGET = "solutions"
SOLUTION_PACKAGES = ("labs.solutions", "coding_problems.solutions", "dsa.solutions")

_LAB_STEM = re.compile(r"p(\d{2})_\d{2}_\w+")
_CODING_STEM = re.compile(r"c\d{2}_\w+")
_DSA_STEM = re.compile(r"d(\d{2})_[lq]\d{2}_\w+")


def exercise_stem(test_module_name: str) -> str:
    """``tests.labs.p07.test_p07_03_isolation_postgres`` -> ``p07_03_isolation``."""
    stem = test_module_name.rsplit(".", 1)[-1]
    return stem.removeprefix("test_").removesuffix("_postgres")


def module_name_for(stem: str, target: str, root: Path) -> str:
    """Return the dotted module path of exercise ``stem`` for the chosen target."""
    if target not in TARGETS:
        raise ValueError(f"unknown target {target!r}; expected one of {TARGETS}")
    if _CODING_STEM.fullmatch(stem):
        if (root / "coding_problems" / target / f"{stem}.py").is_file():
            return f"coding_problems.{target}.{stem}"
    elif match := _LAB_STEM.fullmatch(stem):
        found = list((root / "labs" / target).glob(f"p{match[1]}_*/{stem}.py"))
        if len(found) == 1:
            return f"labs.{target}.{found[0].parent.name}.{stem}"
    elif match := _DSA_STEM.fullmatch(stem):
        found = list((root / "dsa" / target).glob(f"d{match[1]}_*/{stem}.py"))
        if len(found) == 1:
            return f"dsa.{target}.{found[0].parent.name}.{stem}"
    raise LookupError(f"no {target} implementation found for exercise {stem!r}")


class SolutionImportBlocker(MetaPathFinder):
    """Fail loudly if anything imports a reference solution while testing learner code."""

    def find_spec(
        self, fullname: str, path: Sequence[str] | None = None, target: object = None
    ) -> None:
        if fullname.startswith(SOLUTION_PACKAGES):
            raise ImportError(f"{fullname} must not be imported with --target=questions")
        return None

    def install(self) -> None:
        sys.meta_path.insert(0, self)

    def uninstall(self) -> None:
        if self in sys.meta_path:
            sys.meta_path.remove(self)
