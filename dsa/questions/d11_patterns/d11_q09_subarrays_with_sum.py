"""D11.Q09: Count subarrays with a target sum

Level: Intermediate   Estimated time: 20 minutes   Priority: A
Prerequisites: D10.L02
Concept note: dsa/concepts/d11_prefix_sums.md

Objective: turn a sum over a range into a difference of two prefix sums.

Contract: return the number of non-empty contiguous subarrays whose sum equals `target`.
Values may be negative or zero.
Examples: ([1, 1, 1], 2) -> 2; ([1, -1, 0], 0) -> 3
Edge cases: empty input, negative values, zero target, many overlapping answers.
Complexity target: O(n) time, O(n) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q09_subarrays_with_sum.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q09_subarrays_with_sum
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q09 1
"""

from collections import Counter
from collections.abc import Sequence


def count_subarrays_with_sum(values: Sequence[int], target: int) -> int:
    """Return how many contiguous subarrays sum to `target`."""
    # TODO: for each running total, how many earlier totals are exactly target smaller?
    raise NotImplementedError("D11.Q09 count_subarrays_with_sum: not implemented yet")


if __name__ == "__main__":
    print(count_subarrays_with_sum([1, 1, 1], 2))
