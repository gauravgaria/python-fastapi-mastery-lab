"""D11.Q15: Earliest day to form adjacent groups (reference solution)

Monotonicity: if day d is feasible, every later day is too, because items only become ready.
So binary search the smallest feasible day.

Feasibility of one day: scan left to right, extend a run of ready items, and every time it
reaches group_size count a group and start again. Taking groups greedily is optimal.

If groups * group_size > n it is impossible; otherwise the latest day is always feasible.

Brute force: test each distinct day in ascending order, O(n^2).
Complexity: O(n log D) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q15_earliest_group_day.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q15_earliest_group_day
"""

from collections.abc import Sequence


def earliest_group_day(bloom_days: Sequence[int], groups: int, group_size: int) -> int | None:
    """Return the first day on which the groups can be formed, or None."""
    if groups < 1 or group_size < 1:
        raise ValueError("groups and group_size must be at least 1")
    if groups * group_size > len(bloom_days):
        return None
    low, high = min(bloom_days), max(bloom_days)
    while low < high:
        day = (low + high) // 2
        if _groups_on(bloom_days, day, group_size) >= groups:
            high = day
        else:
            low = day + 1
    return low


def _groups_on(bloom_days: Sequence[int], day: int, group_size: int) -> int:
    formed = run = 0
    for ready in bloom_days:
        run = run + 1 if ready <= day else 0
        if run == group_size:
            formed, run = formed + 1, 0
    return formed


def _brute_force(bloom_days: Sequence[int], groups: int, group_size: int) -> int | None:
    days = sorted(set(bloom_days))
    return next((d for d in days if _groups_on(bloom_days, d, group_size) >= groups), None)


if __name__ == "__main__":
    print(earliest_group_day([7, 7, 7, 7, 12, 7, 7], 2, 3))
