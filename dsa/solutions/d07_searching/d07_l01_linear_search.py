"""D07.L01: Linear search (reference solution)

Idea: with no ordering to exploit, every item may need to be looked at.
Best case 1 comparison, worst case n, average (n+1)/2 for a successful search.

Complexity: O(n) time. Java comparison: List.indexOf, which `list.index` mirrors in Python
(it raises ValueError instead of returning -1).

Run the tests:
    uv run pytest tests/dsa/d07/test_d07_l01_linear_search.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d07_searching.d07_l01_linear_search
"""

from collections.abc import Sequence


def linear_search(values: Sequence[int], target: int) -> int:
    """Return the index of the first match, or -1."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def linear_search_all(values: Sequence[int], target: int) -> list[int]:
    """Return every matching index."""
    return [index for index, value in enumerate(values) if value == target]


if __name__ == "__main__":
    print(linear_search([4, 2, 4], 4), linear_search_all([4, 2, 4], 4))
