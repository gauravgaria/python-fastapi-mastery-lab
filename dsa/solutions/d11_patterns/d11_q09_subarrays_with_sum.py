"""D11.Q09: Count subarrays with a target sum (reference solution)

Idea: with prefix(i) = sum of the first i values, the range (j, i] sums to target exactly when
prefix(j) = prefix(i) - target. Count earlier prefix sums in a dictionary while scanning.
The empty prefix (sum 0, seen once) accounts for ranges that start at index 0.

A sliding window does not work here: with negative values, growing the window does not
monotonically increase the sum.

Brute force: all ranges with a running total, O(n^2).
Complexity: O(n) average time, O(n) space.
Java comparison: HashMap<Long, Integer> with merge.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q09_subarrays_with_sum.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q09_subarrays_with_sum
"""

from collections import Counter
from collections.abc import Sequence


def count_subarrays_with_sum(values: Sequence[int], target: int) -> int:
    """Return how many contiguous subarrays sum to `target`."""
    seen = Counter({0: 1})
    total = count = 0
    for value in values:
        total += value
        count += seen[total - target]
        seen[total] += 1
    return count


def _brute_force(values: Sequence[int], target: int) -> int:
    count = 0
    for start in range(len(values)):
        total = 0
        for value in values[start:]:
            total += value
            count += total == target
    return count


if __name__ == "__main__":
    print(count_subarrays_with_sum([1, 1, 1], 2))
