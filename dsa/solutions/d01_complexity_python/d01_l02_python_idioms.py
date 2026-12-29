"""D01.L02: Input parsing and everyday Python idioms (reference solution)

Idea: keep the logic in pure functions that take values and return values, and let one small
`main` deal with standard input. Pure functions are testable without patching anything.

Idioms: `enumerate(x, start=1)` instead of a manual counter; `zip(a, b, strict=True)` so that a
length mismatch is an error rather than silent truncation; a sort key returning a tuple gives
multi-level ordering, with a minus sign for a descending numeric field.

Complexity: parsing and aggregation O(n), ranking O(n log n).

Java comparison: comprehensions replace stream().filter().map().toList(); the tuple key replaces
Comparator.comparing(...).thenComparing(...).

Run the tests:
    uv run pytest tests/dsa/d01/test_d01_l02_python_idioms.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d01_complexity_python.d01_l02_python_idioms
"""

import sys
from collections.abc import Sequence


def parse_numbers(text: str) -> list[int]:
    """Parse "n" on the first line followed by n integers."""
    count, *numbers = [int(token) for token in text.split()]
    if count != len(numbers):
        raise ValueError(f"expected {count} numbers, got {len(numbers)}")
    return numbers


def numbered(names: Sequence[str]) -> list[str]:
    """Return "1. name" labels."""
    return [f"{position}. {name}" for position, name in enumerate(names, start=1)]


def pair_scores(names: Sequence[str], scores: Sequence[int]) -> dict[str, int]:
    """Return a name to score mapping."""
    return dict(zip(names, scores, strict=True))


def even_squares(limit: int) -> list[int]:
    """Return the squares of the even numbers below `limit`."""
    return [number * number for number in range(0, limit, 2)]


def rank_names(records: Sequence[tuple[str, int]]) -> list[str]:
    """Return names ordered by score (high first) and then by name."""
    ordered = sorted(records, key=lambda record: (-record[1], record[0]))
    return [name for name, _score in ordered]


def min_max_total(values: Sequence[int]) -> tuple[int, int, int]:
    """Return the minimum, maximum and sum."""
    return min(values), max(values), sum(values)


def solve(text: str) -> str:
    """Answer one problem instance given as input text."""
    smallest, largest, total = min_max_total(parse_numbers(text))
    return f"{smallest} {largest} {total}"


def main() -> None:
    """Read standard input and print the answer."""
    print(solve(sys.stdin.read()))


if __name__ == "__main__":
    print(solve("3\n4 1 7\n"))
