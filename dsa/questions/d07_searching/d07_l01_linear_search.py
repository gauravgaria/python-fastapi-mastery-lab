"""D07.L01: Linear search

Level: Beginner   Estimated time: 20 minutes   Priority: B
Prerequisites: D02.L01
Concept note: dsa/concepts/d07_searching.md

Objective: scan unsorted data with explicit policies for absent, duplicate and empty input.

Contract:
- linear_search: index of the first item equal to target, or -1
- linear_search_all: every matching index in increasing order, or []
Do not use .index or .count. Stop linear_search at the first match.
Examples: ([4, 2, 4], 4) -> 0, and all -> [0, 2]; ([], 4) -> -1
Edge cases: empty input, target absent, duplicates, target first or last.
Complexity target: O(n) time, O(1) extra space (excluding the result list).

Run the tests:
    uv run pytest tests/dsa/d07/test_d07_l01_linear_search.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d07_searching.d07_l01_linear_search
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D07.L01 1
"""

from collections.abc import Sequence


def linear_search(values: Sequence[int], target: int) -> int:
    """Return the index of the first match, or -1."""
    # TODO: return as soon as you find it
    raise NotImplementedError("D07.L01 linear_search: not implemented yet")


def linear_search_all(values: Sequence[int], target: int) -> list[int]:
    """Return every matching index."""
    # TODO: a comprehension with enumerate
    raise NotImplementedError("D07.L01 linear_search_all: not implemented yet")


if __name__ == "__main__":
    print(linear_search([4, 2, 4], 4), linear_search_all([4, 2, 4], 4))
