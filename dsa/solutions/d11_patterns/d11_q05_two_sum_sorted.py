"""D11.Q05: Two Sum on sorted input (reference solution)

Invariant: every qualifying pair with the smallest i lies within [left, right]. If the sum is
too small, values[left] cannot pair with anything left in the range, so drop it; symmetrically
for the right end.

Dry run [1,2,4,7], 9: 1+7=8 too small -> 2+7=9 found: (1, 3).
Brute force: every pair, O(n^2).

Complexity: O(n) time, O(1) space.
Java comparison: the same two int indexes.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q05_two_sum_sorted.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q05_two_sum_sorted
"""

from collections.abc import Sequence


def two_sum_sorted(numbers: Sequence[int], target: int) -> tuple[int, int] | None:
    """Return the index pair described above."""
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def _brute_force(numbers: Sequence[int], target: int) -> tuple[int, int] | None:
    for i in range(len(numbers)):
        for j in range(len(numbers) - 1, i, -1):
            if numbers[i] + numbers[j] == target:
                return i, j
    return None


if __name__ == "__main__":
    print(two_sum_sorted([1, 2, 4, 7], 9))
