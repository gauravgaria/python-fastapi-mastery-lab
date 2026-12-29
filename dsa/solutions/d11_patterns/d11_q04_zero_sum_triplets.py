"""D11.Q04: All unique triplets that sum to zero (reference solution)

Idea: sort a copy. Fix the smallest member, then move two pointers inwards over the rest.
Too small: advance the left one. Too large: retreat the right one.

Duplicates are skipped at the source (same first value, same left value after a hit), so no
set of results is needed. Once the first value is positive no triplet can reach zero.

Brute force: all C(n, 3) triples into a set, O(n^3).
Complexity: O(n^2) time, O(n) space for the sorted copy.
Java comparison: the same after Arrays.sort on a clone.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q04_zero_sum_triplets.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q04_zero_sum_triplets
"""

from collections.abc import Sequence
from itertools import combinations


def zero_sum_triplets(values: Sequence[int]) -> list[tuple[int, int, int]]:
    """Return the distinct ascending triplets that sum to zero."""
    ordered = sorted(values)
    triplets = []
    for first, value in enumerate(ordered):
        if value > 0:
            break
        if first and value == ordered[first - 1]:
            continue
        left, right = first + 1, len(ordered) - 1
        while left < right:
            total = value + ordered[left] + ordered[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append((value, ordered[left], ordered[right]))
                left += 1
                right -= 1
                while left < right and ordered[left] == ordered[left - 1]:
                    left += 1
    return triplets


def _brute_force(values: Sequence[int]) -> list[tuple[int, int, int]]:
    return sorted({t for t in combinations(sorted(values), 3) if sum(t) == 0})


if __name__ == "__main__":
    print(zero_sum_triplets([-1, 0, 1, 2, -1, -4]))
