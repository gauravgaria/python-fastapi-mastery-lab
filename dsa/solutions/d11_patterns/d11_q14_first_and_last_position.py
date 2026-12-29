"""D11.Q14: First and last position of a value (reference solution)

Idea: search for boundaries. The first position is the lower bound of target; the last is the
position before the upper bound. bisect_left and bisect_right compute exactly these two.

Writing it yourself: find the smallest index where values[i] >= x with the half-open range
[low, high); call it with target and with target + 1 for integers.

Expanding from one match is O(n) when everything equals the target.
Complexity: O(log n) time, O(1) space.
Java comparison: there is no JDK lower_bound; you write the loop.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q14_first_and_last_position.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q14_first_and_last_position
"""

from bisect import bisect_left, bisect_right
from collections.abc import Sequence


def search_range(values: Sequence[int], target: int) -> tuple[int, int]:
    """Return the first and last index of `target`, or (-1, -1)."""
    first = bisect_left(values, target)
    if first == len(values) or values[first] != target:
        return -1, -1
    return first, bisect_right(values, target, first) - 1


def _brute_force(values: Sequence[int], target: int) -> tuple[int, int]:
    matches = [i for i, value in enumerate(values) if value == target]
    return (matches[0], matches[-1]) if matches else (-1, -1)


if __name__ == "__main__":
    print(search_range([5, 7, 7, 8, 8, 10], 8))
