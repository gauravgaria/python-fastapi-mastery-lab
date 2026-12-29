"""P03.02: Generators, yield and lazy evaluation (reference solution)

Concept: calling a generator function runs none of its body; it returns a generator that runs
up to the next `yield` each time a value is requested, keeping its local state in between. A
generator expression is the lazy form of a comprehension. Generators are single-use.

Java/Spring comparison: similar to a lazy `Stream`, but written as ordinary sequential code.
Both can be consumed only once.

Common mistakes: expecting argument validation to run at call time (it runs on the first
`next()`); iterating a generator twice; wrapping it in `list()` and losing the memory benefit.

Production note: pipelines let you process large files or result sets in constant memory, but
an open resource stays open until the generator finishes or is closed.

Complexity: O(n) time; O(1) extra space, or O(size) for chunked.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_02_generators.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p03_generators_resources.p03_02_generators
"""

from collections.abc import Iterable, Iterator


def even_numbers(limit: int) -> Iterator[int]:
    """Yield the even numbers from 0 up to and including `limit`.

    Example:
        list(even_numbers(5)) -> [0, 2, 4]
    """
    # `yield from` delegates to another iterable; it equals a for loop with `yield` here.
    yield from range(0, limit + 1, 2)


def chunked[T](items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Yield consecutive lists of `size` items; the last one may be shorter.

    Raises:
        ValueError: on first iteration if `size` is below 1.

    Example:
        list(chunked("abcde", 2)) -> [["a", "b"], ["c", "d"], ["e"]]
    """
    if size < 1:
        raise ValueError("size must be at least 1")
    chunk: list[T] = []
    for item in items:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []  # a new list, so the yielded one is never mutated
    if chunk:
        yield chunk


def sum_of_squares(numbers: Iterable[int]) -> int:
    """Return the sum of squares using a generator expression."""
    return sum(number * number for number in numbers)


def parse_amounts(lines: Iterable[str]) -> Iterator[float]:
    """Yield one float per non-blank line, reading input only as values are requested.

    Raises:
        ValueError: when a non-blank line is not a number.
    """
    for line in lines:
        text = line.strip()
        if text:
            yield float(text)


def running_totals(amounts: Iterable[float]) -> Iterator[float]:
    """Yield the cumulative total after each amount.

    Example:
        list(running_totals([1, 2, 3])) -> [1, 3, 6]
    """
    total = 0.0
    for amount in amounts:
        total += amount
        yield total


if __name__ == "__main__":
    print(list(running_totals(parse_amounts(["1.5", "", "2"]))))
