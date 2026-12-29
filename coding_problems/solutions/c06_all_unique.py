"""C06: Are all elements unique? (reference solution)

Approach: remember what has been seen and return on the first repeat.

Alternatives: len(set(items)) == len(items) needs a sized collection and reads everything.

Complexity: O(n) average time, O(n) space; returns early when possible.

Run the tests:
    uv run pytest tests/coding_problems/test_c06_all_unique.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c06_all_unique
"""

from collections.abc import Hashable, Iterable


def all_unique(items: Iterable[Hashable]) -> bool:
    """Return True if every element is distinct."""
    seen: set[Hashable] = set()
    for item in items:
        if item in seen:
            return False
        seen.add(item)
    return True


if __name__ == "__main__":
    print(all_unique([1, 2, 1]))
