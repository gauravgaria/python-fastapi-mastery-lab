"""D11.Q11: Count subarrays with a sum divisible by k

Level: Intermediate   Estimated time: 25 minutes   Priority: B
Prerequisites: D11.Q09
Concept note: dsa/concepts/d11_prefix_sums.md

Objective: group prefix sums by their remainder.

Contract: return the number of non-empty contiguous subarrays whose sum is divisible by
`divisor`. `divisor` must be positive, otherwise ValueError. Values may be negative.
Examples: ([4, 5, 0, -2, -3, 1], 5) -> 7; ([-5], 5) -> 1
Edge cases: empty input, negative sums, divisor 1, zero sum.
Complexity target: O(n) time, O(min(n, k)) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q11_divisible_subarrays.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q11_divisible_subarrays
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q11 1
"""

from collections import Counter
from collections.abc import Sequence


def count_divisible_subarrays(values: Sequence[int], divisor: int) -> int:
    """Return how many contiguous subarrays have a sum divisible by `divisor`."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q11 count_divisible_subarrays: not implemented yet")


if __name__ == "__main__":
    print(count_divisible_subarrays([4, 5, 0, -2, -3, 1], 5))
