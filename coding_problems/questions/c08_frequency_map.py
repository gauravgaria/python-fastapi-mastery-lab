"""C08: Frequency map

Difficulty: Beginner   Estimated time: 5 minutes
Concepts: dict.get, Counter

Count how often each item occurs.

Contract: `items` is any iterable of hashable values (a str gives character counts). Return a
plain dict whose keys are in order of first appearance.
Examples: "aba" -> {"a": 2, "b": 1}, [] -> {}

Run the tests:
    uv run pytest tests/coding_problems/test_c08_frequency_map.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c08_frequency_map
"""

from collections.abc import Iterable


def frequency_map[T](items: Iterable[T]) -> dict[T, int]:
    """Return item -> number of occurrences."""
    # TODO: write the counting loop first, then look for a standard library shortcut
    raise NotImplementedError("C08 frequency_map: not implemented yet")


if __name__ == "__main__":
    print(frequency_map("mississippi"))
