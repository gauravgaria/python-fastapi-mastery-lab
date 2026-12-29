"""C05: Remove duplicates, keep order (reference solution)

Approach: dict keys are unique and keep insertion order.

Alternatives: a `seen` set plus a result list, which also works as a generator. `set(items)`
alone loses the order.

Complexity: O(n) average time, O(n) space.
Java comparison: new ArrayList<>(new LinkedHashSet<>(items)).

Run the tests:
    uv run pytest tests/coding_problems/test_c05_remove_duplicates.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c05_remove_duplicates
"""

from collections.abc import Sequence


def remove_duplicates[T](items: Sequence[T]) -> list[T]:
    """Return the items without later duplicates."""
    return list(dict.fromkeys(items))


if __name__ == "__main__":
    print(remove_duplicates([3, 1, 3, 2, 1]))
