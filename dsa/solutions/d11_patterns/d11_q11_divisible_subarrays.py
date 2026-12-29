"""D11.Q11: Count subarrays with a sum divisible by k (reference solution)

Idea: (prefix(i) - prefix(j)) is divisible by k exactly when both prefixes leave the same
remainder. Count earlier remainders, starting with remainder 0 seen once.

Modulo semantics: Python's % returns a result with the sign of the divisor, so it is already
in 0..k-1 for a positive k. Java's % keeps the sign of the dividend and needs
((x % k) + k) % k.

Brute force: all ranges, O(n^2).
Complexity: O(n) time, O(min(n, k)) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q11_divisible_subarrays.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q11_divisible_subarrays
"""

from collections import Counter
from collections.abc import Sequence


def count_divisible_subarrays(values: Sequence[int], divisor: int) -> int:
    """Return how many contiguous subarrays have a sum divisible by `divisor`."""
    if divisor <= 0:
        raise ValueError("divisor must be positive")
    seen = Counter({0: 1})
    total = count = 0
    for value in values:
        total = (total + value) % divisor
        count += seen[total]
        seen[total] += 1
    return count


def _brute_force(values: Sequence[int], divisor: int) -> int:
    return sum(
        sum(values[i:j]) % divisor == 0
        for i in range(len(values))
        for j in range(i + 1, len(values) + 1)
    )


if __name__ == "__main__":
    print(count_divisible_subarrays([4, 5, 0, -2, -3, 1], 5))
