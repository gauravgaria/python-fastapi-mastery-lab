"""C13: Infinite Fibonacci generator

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: generators, itertools

Write a generator of the Fibonacci sequence that never ends.

Contract: yields 0, 1, 1, 2, 3, 5, ...; each call returns an independent generator.
Example: first six values -> [0, 1, 1, 2, 3, 5]
Consume it with itertools.islice, never with list().

Run the tests:
    uv run pytest tests/coding_problems/test_c13_fibonacci.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c13_fibonacci
"""

from collections.abc import Iterator


def fibonacci() -> Iterator[int]:
    """Yield Fibonacci numbers forever."""
    # TODO: an infinite loop is fine inside a generator
    raise NotImplementedError("C13 fibonacci: not implemented yet")


if __name__ == "__main__":
    from itertools import islice

    print(list(islice(fibonacci(), 10)))
