"""P01.03: Mutability, copying and argument passing (reference solution)

Concept: Python passes object references by value ("call by sharing"). Mutating the received
object is visible to the caller; rebinding the parameter name is not. A shallow copy duplicates
only the outer container; a deep copy duplicates the whole object graph. Default values are
evaluated once, when the `def` statement runs, so a `[]` default is shared by every call.

Java/Spring comparison: the same as passing a reference to a mutable `ArrayList` in Java.
Python has no `final`; immutability comes from types (tuple, frozenset, str) and convention.
Like a Spring singleton bean, a mutable default is state shared across "requests".

Common mistakes: `def f(items=[])`; `items = [...]` when you meant `items[:] = [...]`;
assuming `dict(config)` or `config.copy()` copies nested values.

Production note: leaking a shared default or cached dict across requests is a data-exposure
bug, not just a style issue.

Complexity: copies and merges are O(n) in the number of copied elements.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_03_mutability_and_copies.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p01_python_fundamentals.p01_03_mutability_and_copies
"""

import copy
from typing import Any


def append_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    """Append `tag` to `tags` and return the list.

    If `tags` is given, that same list is modified and returned. If it is omitted, every call
    must start from a new empty list.

    Examples:
        append_tag("a") -> ["a"]
        append_tag("b") -> ["b"]
    """
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


def double_in_place(numbers: list[int]) -> None:
    """Double every element of the caller's list. Returns nothing."""
    # Slice assignment replaces the contents of the existing list object.
    numbers[:] = [n * 2 for n in numbers]


def doubled_copy(numbers: list[int]) -> list[int]:
    """Return a new doubled list and leave the argument unchanged."""
    return [n * 2 for n in numbers]


def shallow_and_deep(data: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    """Return `(shallow_copy, deep_copy)` of `data`.

    Both are new dicts. The shallow copy shares nested objects with `data`; the deep copy
    shares none of the mutable ones.
    """
    return copy.copy(data), copy.deepcopy(data)


def with_overrides(defaults: dict[str, Any], overrides: dict[str, Any]) -> dict[str, Any]:
    """Merge per-request overrides into default settings.

    Rules:
        * When both sides hold a dict for a key, merge those dicts recursively.
        * Otherwise the override replaces the default.
        * Neither argument is modified, and the result shares no mutable object with them.

    Example:
        with_overrides({"db": {"host": "a", "port": 1}}, {"db": {"port": 2}})
        -> {"db": {"host": "a", "port": 2}}
    """
    merged = copy.deepcopy(defaults)
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = with_overrides(merged[key], value)
        else:
            merged[key] = copy.deepcopy(value)
    return merged


if __name__ == "__main__":
    print(append_tag("a"), append_tag("b"))
    print(with_overrides({"db": {"host": "a", "port": 1}}, {"db": {"port": 2}}))
