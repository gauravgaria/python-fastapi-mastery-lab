"""D07.L03: Exponential search

Level: Intermediate   Estimated time: 30 minutes   Priority: B
Prerequisites: D07.L02
Concept note: dsa/concepts/d07_searching.md

Objective: find a candidate range by doubling, then binary search inside it. This is useful when
the target is near the start or the length is large.

Contract: `values` is sorted ascending.
- find_range: probe indexes 1, 2, 4, 8, ... while the probe is in bounds and its value is less
  than target. Return the inclusive range (previous bound, final bound), with the final bound
  capped at len - 1. Empty input gives (0, -1)
- exponential_search: any index of target, or -1. Do not slice
Examples: find_range([1,2,3,4,5,6,7,8,9,10], 6) -> (4, 8); exponential_search(.., 6) -> 5
Edge cases: empty input, target at index 0, target larger than everything, one item.
Complexity target: O(log i) time, where i is the target position; O(1) space.

Run the tests:
    uv run pytest tests/dsa/d07/test_d07_l03_exponential_search.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d07_searching.d07_l03_exponential_search
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D07.L03 1
"""

from bisect import bisect_left
from collections.abc import Sequence


def find_range(values: Sequence[int], target: int) -> tuple[int, int]:
    """Return the inclusive index range that can hold `target`."""
    # TODO: start with bound 1 and double it safely
    raise NotImplementedError("D07.L03 find_range: not implemented yet")


def exponential_search(values: Sequence[int], target: int) -> int:
    """Return an index of `target` in sorted `values`, or -1."""
    # TODO: binary search only the range found above
    raise NotImplementedError("D07.L03 exponential_search: not implemented yet")


if __name__ == "__main__":
    print(find_range(range(1, 11), 6), exponential_search(range(1, 11), 6))
