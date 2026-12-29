"""C07: Find duplicate elements (reference solution)

Approach: count everything, then keep keys with a count above one. Counter preserves the
order of first appearance.

Alternatives: two sets (`seen`, `repeated`) give order of first repetition instead.

Complexity: O(n) average time, O(n) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c07_find_duplicates.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c07_find_duplicates
"""

from collections import Counter
from collections.abc import Sequence


def find_duplicates[T](items: Sequence[T]) -> list[T]:
    """Return the duplicated values in order of first appearance."""
    return [item for item, total in Counter(items).items() if total > 1]


if __name__ == "__main__":
    print(find_duplicates([2, 1, 3, 1, 2, 2]))
