"""D07.L02: Binary search, iterative and recursive

Level: Intermediate   Estimated time: 40 minutes   Priority: A
Prerequisites: D07.L01, D09.L01
Concept note: dsa/concepts/d07_searching.md

Objective: halve a sorted range with exact boundaries, both iteratively and recursively, and
compare with the standard library.

Contract: `values` is sorted in ascending order (not checked).
- binary_search_iterative and binary_search_recursive: any index i with values[i] == target,
  or -1. Do not use bisect, `.index` or `in`, and do not slice (slicing copies)
- insertion_point: the leftmost index at which target can be inserted keeping the order; use
  the standard library bisect module
Examples: ([1, 3, 5, 7], 5) -> 2; (.., 4) -> -1; insertion_point([1, 3, 3, 5], 3) -> 1
Edge cases: empty input, one item, target smaller or larger than everything, duplicates.
Complexity target: O(log n) time; O(1) extra space iteratively, O(log n) stack recursively.

Run the tests:
    uv run pytest tests/dsa/d07/test_d07_l02_binary_search.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d07_searching.d07_l02_binary_search
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D07.L02 1
"""

from bisect import bisect_left
from collections.abc import Sequence


def binary_search_iterative(values: Sequence[int], target: int) -> int:
    """Return an index of `target` in sorted `values`, or -1."""
    # TODO: keep an inclusive range and shrink it in a while loop
    raise NotImplementedError("D07.L02 binary_search_iterative: not implemented yet")


def binary_search_recursive(values: Sequence[int], target: int) -> int:
    """Return an index of `target` using recursion, or -1."""
    # TODO: recurse on indexes, not on slices
    raise NotImplementedError("D07.L02 binary_search_recursive: not implemented yet")


def insertion_point(values: Sequence[int], target: int) -> int:
    """Return the leftmost insertion index, using bisect."""
    # TODO: one standard library call
    raise NotImplementedError("D07.L02 insertion_point: not implemented yet")


if __name__ == "__main__":
    print(binary_search_iterative([1, 3, 5, 7], 5), insertion_point([1, 3, 3, 5], 3))
