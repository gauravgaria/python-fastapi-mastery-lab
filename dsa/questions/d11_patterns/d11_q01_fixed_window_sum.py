"""D11.Q01: Largest sum of a fixed-size window

Level: Beginner   Estimated time: 15 minutes   Priority: A
Prerequisites: D02.L01
Concept note: dsa/concepts/d11_sliding_window.md

Objective: reuse the previous window's sum instead of adding every window again.

Contract: return the largest sum of `size` adjacent values. ValueError unless
1 <= size <= len(values). Values may be negative. Do not slice.
Examples: ([2, 1, 5, 1, 3, 2], 3) -> 9; ([-4, -2, -7], 2) -> -6
Edge cases: size 1, size equal to the length, all negative values, invalid size.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q01_fixed_window_sum.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q01_fixed_window_sum
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q01 1
"""

from collections.abc import Sequence


def max_window_sum(values: Sequence[int], size: int) -> int:
    """Return the largest sum of `size` adjacent values."""
    # TODO: build the first window, then slide: add the new value, drop the old one
    raise NotImplementedError("D11.Q01 max_window_sum: not implemented yet")


if __name__ == "__main__":
    print(max_window_sum([2, 1, 5, 1, 3, 2], 3))
