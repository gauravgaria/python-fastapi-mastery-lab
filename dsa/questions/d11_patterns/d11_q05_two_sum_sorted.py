"""D11.Q05: Two Sum on sorted input

Level: Beginner   Estimated time: 15 minutes   Priority: B
Prerequisites: D02.Q03
Concept note: dsa/concepts/d11_two_pointers.md

Objective: replace the dictionary of C14 with two pointers by using the sort order.

Contract: `numbers` is sorted ascending. Return 0-based indexes (i, j), i < j, whose values add
up to `target`, or None. If several pairs qualify, return the one with the smallest i and, for
that i, the largest j. Use O(1) extra space: no dict or set. C14
(coding_problems/questions/c14_two_sum.py) handles unsorted input with a different tie rule.
Examples: ([1, 2, 4, 7], 9) -> (1, 3); ([1, 1, 3, 3], 4) -> (0, 3); ([1], 2) -> None
Edge cases: empty input, one value, duplicates, negative values, no pair.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q05_two_sum_sorted.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q05_two_sum_sorted
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q05 1
"""

from collections.abc import Sequence


def two_sum_sorted(numbers: Sequence[int], target: int) -> tuple[int, int] | None:
    """Return the index pair described above."""
    # TODO: start at both ends; the comparison with target says which end to move
    raise NotImplementedError("D11.Q05 two_sum_sorted: not implemented yet")


if __name__ == "__main__":
    print(two_sum_sorted([1, 2, 4, 7], 9))
