"""Structural guarantees of the exercise bank. They hold however far the learner has got."""

import ast
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def exercise_files(base: Path, pattern: str) -> dict[str, Path]:
    return {path.stem: path for path in base.glob(pattern)}


LAB_QUESTIONS = exercise_files(ROOT / "labs" / "questions", "p*/p*.py")
LAB_SOLUTIONS = exercise_files(ROOT / "labs" / "solutions", "p*/p*.py")
CODING_QUESTIONS = exercise_files(ROOT / "coding_problems" / "questions", "c*.py")
CODING_SOLUTIONS = exercise_files(ROOT / "coding_problems" / "solutions", "c*.py")
PAIRS = [
    pytest.param(questions[stem], solutions[stem], id=stem)
    for questions, solutions in (
        (LAB_QUESTIONS, LAB_SOLUTIONS),
        (CODING_QUESTIONS, CODING_SOLUTIONS),
    )
    for stem in sorted(questions)
]


def public_api(path: Path) -> dict[str, str]:
    """Signatures of public top-level functions, classes and methods."""
    api: dict[str, str] = {}

    def visit(body: list[ast.stmt], prefix: str) -> None:
        for node in body:
            if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
                continue
            if node.name.startswith("_") and not node.name.endswith("__"):
                continue
            name = prefix + node.name
            if isinstance(node, ast.ClassDef):
                api[name] = f"class({', '.join(ast.unparse(base) for base in node.bases)})"
                visit(node.body, f"{name}.")
            else:
                returns = ast.unparse(node.returns) if node.returns else ""
                decorators = [ast.unparse(item) for item in node.decorator_list]
                kind = type(node).__name__
                api[name] = f"{decorators} {kind}({ast.unparse(node.args)}) -> {returns}"

    visit(ast.parse(path.read_text(encoding="utf-8")).body, "")
    return api


def imported_modules(path: Path) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names


def test_inventory() -> None:
    assert len(LAB_QUESTIONS) == 40
    assert sorted(stem[:6] for stem in LAB_QUESTIONS) == [
        f"p{module:02d}_{number:02d}"
        for module, count in enumerate((5, 5, 4, 6, 4, 4, 5, 7), start=1)
        for number in range(1, count + 1)
    ]
    assert sorted(stem[:3] for stem in CODING_QUESTIONS) == [f"c{n:02d}" for n in range(1, 21)]


def test_questions_and_solutions_mirror_each_other() -> None:
    for questions, solutions in (
        (LAB_QUESTIONS, LAB_SOLUTIONS),
        (CODING_QUESTIONS, CODING_SOLUTIONS),
    ):
        assert questions.keys() == solutions.keys()
        for stem, path in questions.items():
            mirrored = str(path).replace(f"{Path('/questions/')}/", f"{Path('/solutions/')}/")
            assert str(solutions[stem]) == mirrored


def test_every_exercise_has_tests() -> None:
    tests = {path.stem.removeprefix("test_") for path in ROOT.glob("tests/**/test_*.py")}
    assert set(LAB_QUESTIONS) | set(CODING_QUESTIONS) <= tests


@pytest.mark.parametrize(("question", "solution"), PAIRS)
def test_signatures_match(question: Path, solution: Path) -> None:
    # The learner may add helpers, so the question may be a superset of the solution.
    learner = public_api(question)
    for name, signature in public_api(solution).items():
        assert learner.get(name) == signature, name


def test_no_implementation_is_imported_directly() -> None:
    for path in (*LAB_QUESTIONS.values(), *CODING_QUESTIONS.values()):
        assert not [name for name in imported_modules(path) if ".solutions" in name], path
    for path in ROOT.glob("tests/**/test_*.py"):
        direct = [
            name
            for name in imported_modules(path)
            if name.split(".")[0] in ("labs", "coding_problems")
        ]
        assert not direct, path
