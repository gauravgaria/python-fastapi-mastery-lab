"""D11.Q17: Most non-overlapping intervals (reference solution)

Greedy rule: sort by end time and take every interval that starts at or after the last chosen
end.

Why: among compatible intervals, the one that finishes first leaves the most room. Any optimal
set can have its first interval exchanged for it without getting smaller, and the argument
repeats. Sorting by start or by length does not have this property.

Brute force: test all subsets, O(2^n).
Complexity: O(n log n) time, O(n) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q17_interval_selection.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q17_interval_selection
"""

from collections.abc import Sequence
from itertools import combinations, pairwise


def select_intervals(intervals: Sequence[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return a maximum set of non-overlapping intervals, ordered by end."""
    if any(start >= end for start, end in intervals):
        raise ValueError("every interval needs start < end")
    chosen: list[tuple[int, int]] = []
    for start, end in sorted(intervals, key=lambda interval: (interval[1], interval[0])):
        if not chosen or start >= chosen[-1][1]:
            chosen.append((start, end))
    return chosen


def _brute_force(intervals: Sequence[tuple[int, int]]) -> list[tuple[int, int]]:
    ordered = sorted(intervals, key=lambda interval: (interval[1], interval[0]))
    for size in range(len(ordered), 0, -1):
        for chosen in combinations(ordered, size):
            if all(a[1] <= b[0] for a, b in pairwise(chosen)):
                return list(chosen)
    return []


if __name__ == "__main__":
    print(select_intervals([(1, 3), (2, 4), (3, 5)]))
