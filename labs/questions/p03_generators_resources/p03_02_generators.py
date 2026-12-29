"""P03.02: Generators, yield and lazy evaluation

Difficulty: Beginner   Estimated time: 20 minutes
Concepts: yield, lazy evaluation, generator expressions, pipelines

Level 1 (syntax):   even_numbers
Level 2 (concept):  chunked, sum_of_squares
Level 3 (backend):  parse_amounts and running_totals (a lazy pipeline)

Functions returning an Iterator must be generators. Never call list() on the whole input.
Edge cases: empty input, a final partial chunk, blank lines, an endless source.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_02_generators.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p03_generators_resources.p03_02_generators
"""

from collections.abc import Iterable, Iterator


def even_numbers(limit: int) -> Iterator[int]:
    """Yield the even numbers from 0 up to and including `limit`.

    Example:
        list(even_numbers(5)) -> [0, 2, 4]
    """
    # TODO: yield values from a range that has a step (a for loop, or `yield from`)
    raise NotImplementedError("P03.02 even_numbers: not implemented yet")


def chunked[T](items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Yield consecutive lists of `size` items; the last one may be shorter.

    Raises:
        ValueError: on first iteration if `size` is below 1.

    Example:
        list(chunked("abcde", 2)) -> [["a", "b"], ["c", "d"], ["e"]]
    """
    # TODO: collect into a buffer, yield when full, remember the leftover
    raise NotImplementedError("P03.02 chunked: not implemented yet")


def sum_of_squares(numbers: Iterable[int]) -> int:
    """Return the sum of squares using a generator expression."""
    # TODO: pass the expression straight to sum()
    raise NotImplementedError("P03.02 sum_of_squares: not implemented yet")


def parse_amounts(lines: Iterable[str]) -> Iterator[float]:
    """Yield one float per non-blank line, reading input only as values are requested.

    Raises:
        ValueError: when a non-blank line is not a number.
    """
    # TODO: strip each line, skip blanks, yield the conversion
    raise NotImplementedError("P03.02 parse_amounts: not implemented yet")


def running_totals(amounts: Iterable[float]) -> Iterator[float]:
    """Yield the cumulative total after each amount.

    Example:
        list(running_totals([1, 2, 3])) -> [1, 3, 6]
    """
    # TODO: keep a total between yields
    raise NotImplementedError("P03.02 running_totals: not implemented yet")


if __name__ == "__main__":
    print(list(running_totals(parse_amounts(["1.5", "", "2"]))))
