"""D11.Q04: All unique triplets that sum to zero

Level: Advanced   Estimated time: 30 minutes   Priority: B
Prerequisites: D11.Q05, D08.L01
Concept note: dsa/concepts/d11_two_pointers.md

Objective: reduce a three-value search to a sorted two-pointer search and skip duplicates.

Contract: return every distinct triplet of values taken from three different positions whose
sum is 0. Each triplet is in ascending order and the list is in ascending order. Do not modify
the input.
Examples: [-1, 0, 1, 2, -1, -4] -> [(-1, -1, 2), (-1, 0, 1)]; [0, 0, 0, 0] -> [(0, 0, 0)]
Edge cases: fewer than three values, no solution, many duplicates.
Complexity target: O(n^2) time.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q04_zero_sum_triplets.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q04_zero_sum_triplets
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q04 1
"""

from collections.abc import Sequence
from itertools import combinations


def zero_sum_triplets(values: Sequence[int]) -> list[tuple[int, int, int]]:
    """Return the distinct ascending triplets that sum to zero."""
    # TODO: sort, fix one value, then search the rest with two pointers
    raise NotImplementedError("D11.Q04 zero_sum_triplets: not implemented yet")


if __name__ == "__main__":
    print(zero_sum_triplets([-1, 0, 1, 2, -1, -4]))
