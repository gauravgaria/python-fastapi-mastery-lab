"""D02.Q01: Largest value without the built-in max

Level: Beginner   Estimated time: 15 minutes   Priority: A
Prerequisites: D02.L01
Concept note: dsa/concepts/d02_arrays_lists.md

Objective: scan once while keeping the best value seen so far.

Contract: `values` is a sequence of integers; return the largest. An empty input raises
ValueError. Do not call max, min or sorted, and do not sort.
Examples: [3, 9, 2] -> 9; [-5, -2, -8] -> -2
Edge cases: empty input, all negative values, one element, repeated maximum.
Complexity target: O(n) time, O(1) extra space.

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_q01_maximum_without_max.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d02_arrays_lists.d02_q01_maximum_without_max
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D02.Q01 1
"""

from collections.abc import Sequence


def find_max(values: Sequence[int]) -> int:
    """Return the largest value."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D02.Q01 find_max: not implemented yet")


if __name__ == "__main__":
    print(find_max([3, 9, 2]))
