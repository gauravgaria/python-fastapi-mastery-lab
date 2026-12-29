"""D11.Q17: Most non-overlapping intervals

Level: Intermediate   Estimated time: 20 minutes   Priority: B
Prerequisites: D08.L01
Concept note: dsa/concepts/d11_greedy.md

Objective: justify a greedy choice by the room it leaves for later choices.

Contract: intervals are half-open [start, end) with start < end (otherwise ValueError), so one
ending at t does not overlap one starting at t. Return a largest possible set of pairwise
non-overlapping intervals from the input, ordered by end time. Any largest set is accepted.
Do not modify the input.
Examples: [(1, 3), (2, 4), (3, 5)] -> [(1, 3), (3, 5)]
Edge cases: empty input, touching intervals, nested intervals, duplicates.
Complexity target: O(n log n).

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q17_interval_selection.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q17_interval_selection
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q17 1
"""

from collections.abc import Sequence
from itertools import combinations, pairwise


def select_intervals(intervals: Sequence[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return a maximum set of non-overlapping intervals, ordered by end."""
    # TODO: which interval should you take first to leave the most room?
    raise NotImplementedError("D11.Q17 select_intervals: not implemented yet")


if __name__ == "__main__":
    print(select_intervals([(1, 3), (2, 4), (3, 5)]))
