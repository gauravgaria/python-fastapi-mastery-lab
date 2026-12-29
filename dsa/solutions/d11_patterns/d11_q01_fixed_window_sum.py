"""D11.Q01: Largest sum of a fixed-size window (reference solution)

Invariant: `window` is the sum of the last `size` values ending at the current position. Moving
right adds one value and subtracts the one that left.

Dry run [2,1,5,1,3,2], size 3: 8 -> 7 -> 9 -> 6, best 9.
Brute force: sum each window again, O(n * size).

Complexity: O(n) time, O(1) space.
Java comparison: the same loop over an int[] (use long there to avoid overflow).
Use in practice: rolling totals, such as tokens used in the last k requests.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q01_fixed_window_sum.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q01_fixed_window_sum
"""

from collections.abc import Sequence


def max_window_sum(values: Sequence[int], size: int) -> int:
    """Return the largest sum of `size` adjacent values."""
    if not 1 <= size <= len(values):
        raise ValueError("size must be between 1 and len(values)")
    window = 0
    for index in range(size):
        window += values[index]
    best = window
    for index in range(size, len(values)):
        window += values[index] - values[index - size]
        best = max(best, window)
    return best


def _brute_force(values: Sequence[int], size: int) -> int:
    return max(sum(values[i : i + size]) for i in range(len(values) - size + 1))


if __name__ == "__main__":
    print(max_window_sum([2, 1, 5, 1, 3, 2], 3))
