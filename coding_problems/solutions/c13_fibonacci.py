"""C13: Infinite Fibonacci generator (reference solution)

Approach: keep the last two values and yield forever; the caller decides when to stop.

Alternatives: recursion with functools.cache computes a single term but is limited by the
recursion depth.

Complexity: O(1) additions per term and two integers of memory, though the integers themselves
grow with the term number.

Run the tests:
    uv run pytest tests/coding_problems/test_c13_fibonacci.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c13_fibonacci
"""

from collections.abc import Iterator


def fibonacci() -> Iterator[int]:
    """Yield Fibonacci numbers forever."""
    current, following = 0, 1
    while True:
        yield current
        current, following = following, current + following


if __name__ == "__main__":
    from itertools import islice

    print(list(islice(fibonacci(), 10)))
