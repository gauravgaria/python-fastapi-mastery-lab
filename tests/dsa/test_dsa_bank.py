"""Structural guarantees of the DSA bank. They hold however far the learner has got."""

import tomllib
from collections import Counter
from pathlib import Path

import pytest

from dsa.hint import hints_for, main
from tests.test_exercise_bank import imported_modules, public_api

ROOT = Path(__file__).resolve().parents[2]
CATALOG = tomllib.loads((ROOT / "dsa" / "catalog.toml").read_text(encoding="utf-8"))["exercise"]
ENTRIES = {entry["stem"]: entry for entry in CATALOG}
PARAMS = [pytest.param(entry, id=entry["id"]) for entry in CATALOG]


def source(target: str, entry: dict) -> Path:
    return ROOT / "dsa" / target / entry["package"] / f"{entry['stem']}.py"


def test_ids_are_unique_and_match_filenames() -> None:
    assert not [key for key, count in Counter(e["id"] for e in CATALOG).items() if count > 1]
    assert len(ENTRIES) == len(CATALOG)
    for entry in CATALOG:
        module, group = entry["id"].lower().split(".")
        assert entry["stem"].startswith(f"{module}_{group}_"), entry["id"]
        assert entry["package"].startswith(f"{module}_"), entry["id"]


@pytest.mark.parametrize("target", ["questions", "solutions"])
def test_files_match_the_catalog(target: str) -> None:
    found = {path.stem for path in (ROOT / "dsa" / target).glob("d*/d*.py")}
    assert found == set(ENTRIES)


def test_every_exercise_has_its_own_test_file() -> None:
    found = {path.relative_to(ROOT).as_posix() for path in ROOT.glob("tests/dsa/d*/test_*.py")}
    assert found == {
        f"tests/dsa/{entry['id'][:3].lower()}/test_{entry['stem']}.py" for entry in CATALOG
    }


@pytest.mark.parametrize("entry", PARAMS)
def test_signatures_match(entry: dict) -> None:
    solution = public_api(source("solutions", entry))
    assert solution, "a solution needs a public callable"
    assert public_api(source("questions", entry)) == solution


@pytest.mark.parametrize("entry", PARAMS)
def test_question_is_complete_and_isolated(entry: dict) -> None:
    text = source("questions", entry).read_text(encoding="utf-8")
    for expected in (
        f'"""{entry["id"]}: ',
        "Level: ",
        "Prerequisites: ",
        "Objective: ",
        "Examples: ",
        "Edge cases",
        f"tests/dsa/{entry['id'][:3].lower()}/test_{entry['stem']}.py --target=questions",
        f"dsa.hint {entry['id']}",
        "raise NotImplementedError",
    ):
        assert expected in text, expected
    assert (ROOT / "dsa" / "concepts" / entry["note"]).is_file()
    assert not [n for n in imported_modules(source("questions", entry)) if "solutions" in n]


@pytest.mark.parametrize("entry", PARAMS)
def test_concept_note_covers_the_exercise(entry: dict) -> None:
    note = (ROOT / "dsa" / "concepts" / entry["note"]).read_text(encoding="utf-8")
    assert f"## {entry['id']}: " in note


@pytest.mark.parametrize("entry", PARAMS)
def test_hints_are_graduated_and_separate(entry: dict) -> None:
    hints = hints_for(entry["id"])
    assert 2 <= len(hints) <= 3
    question = source("questions", entry).read_text(encoding="utf-8")
    assert not [hint for hint in hints if hint in question]


def test_hint_command_reveals_one_level(capsys: pytest.CaptureFixture[str]) -> None:
    first = CATALOG[0]["id"]
    assert main([first, "2"]) == 0
    output = capsys.readouterr().out
    assert hints_for(first)[1] in output and hints_for(first)[0] not in output
    for bad in ([], [first, "9"], [first, "x"], ["D99.Q01"]):
        assert main(bad) == 2


def test_tests_and_shared_code_never_import_an_implementation_directly() -> None:
    for path in ROOT.glob("tests/dsa/**/*.py"):
        direct = [
            name
            for name in imported_modules(path)
            if name.startswith(("dsa.questions", "dsa.solutions"))
        ]
        assert not direct, path
    for name in imported_modules(ROOT / "dsa" / "shared.py"):
        assert not name.startswith("dsa."), name
