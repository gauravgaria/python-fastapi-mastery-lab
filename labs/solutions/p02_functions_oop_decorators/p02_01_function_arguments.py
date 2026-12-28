"""P02.01: Arguments, lambdas, packing and unpacking (reference solution)

Concept: `*args` collects extra positional arguments into a tuple and `**kwargs` collects extra
keyword arguments into a dict. The same stars unpack a sequence or mapping at a call site.
Parameters after `*args` (or a bare `*`) are keyword-only.

Java/Spring comparison: Python has no overloading; defaults and keyword arguments cover what
overloads and builders do in Java. `*args` is similar to varargs. A `lambda` is limited to a
single expression, unlike a Java lambda block.

Common mistakes: mutable defaults; assuming `**` unpacking deep-copies; long lambdas where a
named function reads better.

Production note: forwarding `*args, **kwargs` is how wrappers and decorators stay generic, but
public APIs should prefer explicit parameters.

Complexity: sorting is O(n log n); everything else is linear in the number of arguments.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_01_function_arguments.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p02_functions_oop_decorators.p02_01_function_arguments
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
    return round(sum(prices) * (1 + tax_rate), 2)


def build_query(path: str, **params: object) -> str:
    """Append keyword arguments to `path` as a URL query string.

    Parameters are sorted by name and URL-encoded. Parameters whose value is None are skipped.
    With nothing to add, `path` is returned unchanged.

    Examples:
        build_query("/items", page=2, q="a b") -> "/items?page=2&q=a+b"
        build_query("/items", q=None)          -> "/items"
    """
    present = sorted((key, value) for key, value in params.items() if value is not None)
    return f"{path}?{urlencode(present)}" if present else path


def sort_people(people: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Return `(name, age)` pairs ordered by age descending, then name ascending.

    The input list is not modified.
    """
    return sorted(people, key=lambda person: (-person[1], person[0]))


def split_first(items: list[int]) -> tuple[int, list[int]]:
    """Return `(first_item, remaining_items)` using unpacking.

    Raises:
        ValueError: if `items` is empty.

    Example:
        split_first([1, 2, 3]) -> (1, [2, 3])
    """
    first, *rest = items  # raises ValueError by itself when there is nothing to unpack
    return first, rest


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
    merged = {**defaults, **overrides}  # later entries win
    return function(*args, **merged)


if __name__ == "__main__":
    print(build_query("/items", page=2, q="a b"))
