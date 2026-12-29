"""C07: Find duplicate elements

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: Counter, comprehensions

List the values that occur more than once.

Contract: items are hashable. Each duplicated value appears once in the result, ordered by its
first appearance in the input.
Examples: [2, 1, 3, 1, 2, 2] -> [2, 1], [1, 2] -> []

Run the tests:
    uv run pytest tests/coding_problems/test_c07_find_duplicates.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c07_find_duplicates
"""

from collections.abc import Sequence


def find_duplicates[T](items: Sequence[T]) -> list[T]:
    """Return the duplicated values in order of first appearance."""
    # TODO: count first, then filter
    raise NotImplementedError("C07 find_duplicates: not implemented yet")


if __name__ == "__main__":
    print(find_duplicates([2, 1, 3, 1, 2, 2]))
