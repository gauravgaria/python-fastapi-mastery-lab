"""D11.Q15: Earliest day to form adjacent groups

Level: Advanced   Estimated time: 25 minutes   Priority: C
Prerequisites: D11.Q14
Concept note: dsa/concepts/d11_binary_search_patterns.md

Objective: binary search on the answer using a monotone feasibility test.

Contract: item i is ready from day bloom_days[i] (positive integers). Return the earliest day
on which at least `groups` groups can be formed, each of exactly `group_size` adjacent ready
items, no item used twice. Return None if it can never happen. groups < 1 or group_size < 1
raises ValueError.
Examples: ([1, 10, 3, 10, 2], 3, 1) -> 3; ([7, 7, 7, 7, 12, 7, 7], 2, 3) -> 12;
([1, 2], 3, 1) -> None
Edge cases: impossible case, group_size equal to the length, very large day numbers.
Complexity target: O(n log D) time for the range D of days, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q15_earliest_group_day.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q15_earliest_group_day
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q15 1
"""

from collections.abc import Sequence


def earliest_group_day(bloom_days: Sequence[int], groups: int, group_size: int) -> int | None:
    """Return the first day on which the groups can be formed, or None."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q15 earliest_group_day: not implemented yet")


if __name__ == "__main__":
    print(earliest_group_day([7, 7, 7, 7, 12, 7, 7], 2, 3))
