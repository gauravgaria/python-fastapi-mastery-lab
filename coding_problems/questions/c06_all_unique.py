"""C06: Are all elements unique?

Difficulty: Beginner   Estimated time: 5 minutes
Concepts: sets, early exit

Decide whether no element occurs twice.

Contract: `items` is any iterable of hashable values, possibly a one-shot generator. An empty
iterable is unique. Stop reading at the first duplicate.
Examples: [1, 2, 3] -> True, [1, 2, 1] -> False

Run the tests:
    uv run pytest tests/coding_problems/test_c06_all_unique.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c06_all_unique
"""

from collections.abc import Hashable, Iterable


def all_unique(items: Iterable[Hashable]) -> bool:
    """Return True if every element is distinct."""
    # TODO: keep a set and stop as soon as you can
    raise NotImplementedError("C06 all_unique: not implemented yet")


if __name__ == "__main__":
    print(all_unique([1, 2, 1]))
