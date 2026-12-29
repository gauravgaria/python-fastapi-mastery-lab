"""D11.Q14: First and last position of a value

Level: Intermediate   Estimated time: 20 minutes   Priority: A
Prerequisites: D07.L02
Concept note: dsa/concepts/d11_binary_search_patterns.md

Objective: binary search for a boundary rather than for any match.

Contract: `values` is sorted ascending. Return (first index, last index) of `target`, or
(-1, -1) when absent. Do not slice and do not walk outwards from a match.
Examples: ([5, 7, 7, 8, 8, 10], 8) -> (3, 4); ([1], 2) -> (-1, -1)
Edge cases: empty input, all equal to the target, target at either end.
Complexity target: O(log n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q14_first_and_last_position.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q14_first_and_last_position
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q14 1
"""

from bisect import bisect_left, bisect_right
from collections.abc import Sequence


def search_range(values: Sequence[int], target: int) -> tuple[int, int]:
    """Return the first and last index of `target`, or (-1, -1)."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q14 search_range: not implemented yet")


if __name__ == "__main__":
    print(search_range([5, 7, 7, 8, 8, 10], 8))
