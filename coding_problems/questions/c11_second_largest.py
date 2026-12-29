"""C11: Second-largest distinct element

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: single pass, sets

Return the second-largest distinct integer.

Contract: `numbers` is any iterable of ints, readable once. Raise ValueError if it has fewer
than two distinct values.
Examples: [5, 1, 5, 3] -> 3, [-1, -2] -> -2, [7, 7] -> ValueError

Run the tests:
    uv run pytest tests/coding_problems/test_c11_second_largest.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c11_second_largest
"""

from collections.abc import Iterable


def second_largest(numbers: Iterable[int]) -> int:
    """Return the second-largest distinct value."""
    # TODO: track the largest and the runner-up in one pass
    raise NotImplementedError("C11 second_largest: not implemented yet")


if __name__ == "__main__":
    print(second_largest([5, 1, 5, 3]))
