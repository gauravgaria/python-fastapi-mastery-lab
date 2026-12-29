"""Structural guarantees of the DSA bank. They hold however far the learner has got."""

import re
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


# (concept labs, problems) per module, as approved for the bank.
MODULE_COUNTS = {
    "D01": (2, 0), "D02": (1, 3), "D03": (1, 1), "D04": (4, 4), "D05": (1, 3), "D06": (1, 3),
    "D07": (3, 0), "D08": (3, 0), "D09": (1, 4), "D10": (2, 1), "D11": (0, 19), "D12": (4, 10),
    "D13": (9, 15),
}  # fmt: skip
INTERVIEW_ROUTE = set(
    [
        "D01.L01",
        "D02.L01",
        "D02.Q01",
        "D02.Q03",
        "D03.L01",
        "D03.Q01",
        "D10.L02",
        "D10.Q01",
        "D04.L01",
        "D04.Q01",
        "D11.Q06",
        "D05.L01",
        "D05.Q02",
        "D06.L01",
        "D06.Q01",
        "D09.L01",
        "D07.L02",
        "D08.L02",
        "D11.Q01",
        "D11.Q03",
        "D11.Q09",
        "D11.Q14",
        "D12.L01",
        "D12.L02",
        "D12.Q01",
        "D12.Q04",
        "D13.L01",
        "D13.L02",
        "D13.L08",
        "D13.Q02",
        "D13.Q05",
    ]
)
BY_ID = {entry["id"]: entry for entry in CATALOG}
EXISTING_IDS = {
    f"P{path.stem[1:3]}.{path.stem[4:6]}" for path in ROOT.glob("labs/questions/p*/p*.py")
} | {path.stem[:3].upper() for path in ROOT.glob("coding_problems/questions/c*.py")}


def prerequisites(entry: dict) -> list[str]:
    text = entry["prerequisites"]
    return [] if text == "none" else [item.strip() for item in text.split(",")]


def test_approved_inventory() -> None:
    expected = {
        f"{module}.{kind}{number:02d}"
        for module, counts in MODULE_COUNTS.items()
        for kind, count in zip("LQ", counts, strict=True)
        for number in range(1, count + 1)
    }
    assert set(BY_ID) == expected
    assert sum(labs for labs, _ in MODULE_COUNTS.values()) == 32
    assert sum(problems for _, problems in MODULE_COUNTS.values()) == 63


def test_prerequisites_exist_and_never_form_a_cycle() -> None:
    for entry in CATALOG:
        for item in prerequisites(entry):
            assert item in BY_ID or item in EXISTING_IDS, (entry["id"], item)
    done: set[str] = set()
    while pending := [e for e in CATALOG if e["id"] not in done]:
        ready = {
            e["id"] for e in pending if all(i not in BY_ID or i in done for i in prerequisites(e))
        }
        assert ready, "circular prerequisites"
        done |= ready


def test_priority_a_is_the_interview_route_and_is_self_contained() -> None:
    assert {e["id"] for e in CATALOG if e["priority"] == "A"} == INTERVIEW_ROUTE
    assert {e["priority"] for e in CATALOG} == {"A", "B", "C"}
    for exercise in INTERVIEW_ROUTE:
        for item in prerequisites(BY_ID[exercise]):
            assert item in INTERVIEW_ROUTE or item in EXISTING_IDS, (exercise, item)


def test_variants_point_at_existing_coding_problems() -> None:
    variants = {e["id"]: e["variant_of"] for e in CATALOG if "variant_of" in e}
    assert variants == {
        "D03.Q01": "C03",
        "D05.Q01": "C01",
        "D11.Q03": "C05",
        "D11.Q05": "C14",
        "D11.Q08": "C07",
    }


@pytest.mark.parametrize("entry", PARAMS)
def test_documents_list_every_exercise(entry: dict) -> None:
    roadmap = ROOT / "docs" / "roadmap"
    curriculum = (roadmap / "dsa_curriculum.md").read_text(encoding="utf-8")
    assert f"### {entry['id']}: {entry['title']}" in curriculum
    test_file = f"tests/dsa/{entry['id'][:3].lower()}/test_{entry['stem']}.py"
    assert f"uv run pytest {test_file} --target=questions" in curriculum
    for name in ("dsa_source_crosswalk.md", "dsa_progress.md"):
        assert f"| {entry['id']} |" in (roadmap / name).read_text(encoding="utf-8"), name


def test_crosswalk_reuses_eight_source_entries() -> None:
    text = (ROOT / "docs" / "roadmap" / "dsa_source_crosswalk.md").read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if "coding_problems/questions/" in line]
    assert [line.split("|")[2].strip() for line in rows] == (
        ["C05", "C08", "C02", "C04", "C08", "C14", "C18", "C04"]
    )


def test_relative_links_resolve() -> None:
    documents = [
        ROOT / "README.md",
        ROOT / "dsa" / "README.md",
        *ROOT.glob("docs/roadmap/*.md"),
        *ROOT.glob("dsa/concepts/*.md"),
    ]
    for document in documents:
        for target in re.findall(r"\]\(([^)#\s]+)", document.read_text(encoding="utf-8")):
            if "://" not in target:
                assert (document.parent / target).exists(), (document.name, target)
