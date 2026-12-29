"""C14: Two Sum / pair sum

Difficulty: Intermediate   Estimated time: 15 minutes
Concepts: dict lookup, enumerate

Find two different positions whose values add up to `target`.

Contract: return `(i, j)` with i < j, or None if there is no pair. If there are several pairs,
return the one with the smallest j, and among those the smallest i. Aim for O(n).
Examples: ([2, 7, 11, 15], 9) -> (0, 1), ([3, 3], 6) -> (0, 1), ([1], 2) -> None

Run the tests:
    uv run pytest tests/coding_problems/test_c14_two_sum.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c14_two_sum
"""

from collections.abc import Sequence


def two_sum(numbers: Sequence[int], target: int) -> tuple[int, int] | None:
    """Return the index pair described above."""
    # TODO: remember where each value was first seen
    raise NotImplementedError("C14 two_sum: not implemented yet")


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
