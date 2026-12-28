"""P02.01: Arguments, lambdas, packing and unpacking

Difficulty: Beginner   Estimated time: 15 minutes
Concepts: defaults, *args, **kwargs, keyword-only arguments, lambda, unpacking

Level 1 (syntax):   total_price, build_query
Level 2 (concept):  sort_people, split_first
Level 3 (backend):  call_with_defaults

Useful standard library: `urllib.parse.urlencode`.
Edge cases: no positional arguments, None-valued parameters, ties when sorting.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_01_function_arguments.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p02_functions_oop_decorators.p02_01_function_arguments
"""

from collections.abc import Callable
from typing import Any
from urllib.parse import urlencode


def total_price(*prices: float, tax_rate: float = 0.0) -> float:
    """Sum any number of prices and apply a tax rate, rounded to 2 decimals.

    Examples:
        total_price(10, 5)                  -> 15.0
        total_price(10, 5, tax_rate=0.2)    -> 18.0
        total_price()                       -> 0.0
    """
    # TODO: `prices` is a tuple; `tax_rate` can only be passed by keyword
    raise NotImplementedError("P02.01 total_price: not implemented yet")


def build_query(path: str, **params: object) -> str:
    """Append keyword arguments to `path` as a URL query string.

    Parameters are sorted by name and URL-encoded. Parameters whose value is None are skipped.
    With nothing to add, `path` is returned unchanged.

    Examples:
        build_query("/items", page=2, q="a b") -> "/items?page=2&q=a+b"
        build_query("/items", q=None)          -> "/items"
    """
    # TODO: filter and sort the params, then let urlencode do the escaping
    raise NotImplementedError("P02.01 build_query: not implemented yet")


def sort_people(people: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Return `(name, age)` pairs ordered by age descending, then name ascending.

    The input list is not modified.
    """
    # TODO: use sorted() with a lambda that returns a tuple
    raise NotImplementedError("P02.01 sort_people: not implemented yet")


def split_first(items: list[int]) -> tuple[int, list[int]]:
    """Return `(first_item, remaining_items)` using unpacking.

    Raises:
        ValueError: if `items` is empty.

    Example:
        split_first([1, 2, 3]) -> (1, [2, 3])
    """
    # TODO: a starred target collects the rest
    raise NotImplementedError("P02.01 split_first: not implemented yet")


def call_with_defaults(
    function: Callable[..., Any],
    args: tuple[Any, ...],
    overrides: dict[str, Any],
    **defaults: Any,
) -> Any:
    """Call `function` with positional `args` and merged keyword arguments.

    Keyword arguments are `defaults`, replaced by `overrides` where names collide. Neither
    dict is modified.

    Example:
        call_with_defaults(dict, (), {"b": 3}, a=1, b=2) -> {"a": 1, "b": 3}
    """
    # TODO: merge two dicts with unpacking, then unpack again into the call
    raise NotImplementedError("P02.01 call_with_defaults: not implemented yet")


if __name__ == "__main__":
    print(build_query("/items", page=2, q="a b"))
