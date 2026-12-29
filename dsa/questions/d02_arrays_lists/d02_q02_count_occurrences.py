"""D02.Q02: Count occurrences of a target

Level: Beginner   Estimated time: 15 minutes   Priority: B
Prerequisites: D02.L01
Concept note: dsa/concepts/d02_arrays_lists.md

Objective: write the counting loop that many later patterns build on.

Contract: return how many items of `values` equal `target`. Do not use .count or Counter.
Examples: ([1, 2, 1, 1], 1) -> 3; ([1, 2], 5) -> 0
Edge cases: empty input gives 0, target absent, negative values.
Complexity target: O(n) time, O(1) extra space.

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_q02_count_occurrences.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d02_arrays_lists.d02_q02_count_occurrences
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D02.Q02 1
"""

from collections.abc import Sequence


def count_occurrences(values: Sequence[int], target: int) -> int:
    """Return the number of items equal to `target`."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D02.Q02 count_occurrences: not implemented yet")


if __name__ == "__main__":
    print(count_occurrences([1, 2, 1, 1], 1))
