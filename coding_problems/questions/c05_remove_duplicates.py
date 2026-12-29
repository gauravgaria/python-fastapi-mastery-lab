"""C05: Remove duplicates, keep order

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: sets, dict ordering

Return a new list with the first occurrence of every item, in the original order.

Contract: items are hashable; the input is not modified. Items that compare equal (1, 1.0,
True) count as duplicates and the first one wins.
Examples: [3, 1, 3, 2, 1] -> [3, 1, 2], [] -> []

Run the tests:
    uv run pytest tests/coding_problems/test_c05_remove_duplicates.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c05_remove_duplicates
"""

from collections.abc import Sequence


def remove_duplicates[T](items: Sequence[T]) -> list[T]:
    """Return the items without later duplicates."""
    # TODO: which built-in mapping preserves insertion order?
    raise NotImplementedError("C05 remove_duplicates: not implemented yet")


if __name__ == "__main__":
    print(remove_duplicates([3, 1, 3, 2, 1]))
