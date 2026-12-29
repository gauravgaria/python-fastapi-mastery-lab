"""P01.03: Mutability, copying and argument passing

Difficulty: Intermediate   Estimated time: 15 minutes
Concepts: mutable vs immutable, shallow and deep copy, call by sharing, mutable defaults

Level 1 (syntax):   append_tag, double_in_place, doubled_copy
Level 2 (concept):  shallow_and_deep
Level 3 (backend):  with_overrides

Edge cases: calling `append_tag` twice without a list, nested mutable values, and overriding a
nested dictionary key without losing its siblings.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_03_mutability_and_copies.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p01_python_fundamentals.p01_03_mutability_and_copies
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
    # TODO: use None as the sentinel default
    raise NotImplementedError("P01.03 append_tag: not implemented yet")


def double_in_place(numbers: list[int]) -> None:
    """Double every element of the caller's list. Returns nothing."""
    # TODO: assigning to the name is not enough; change the object itself
    raise NotImplementedError("P01.03 double_in_place: not implemented yet")


def doubled_copy(numbers: list[int]) -> list[int]:
    """Return a new doubled list and leave the argument unchanged."""
    # TODO: build a new list
    raise NotImplementedError("P01.03 doubled_copy: not implemented yet")


def shallow_and_deep(data: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    """Return `(shallow_copy, deep_copy)` of `data`.

    Both are new dicts. The shallow copy shares nested objects with `data`; the deep copy
    shares none of the mutable ones.
    """
    # TODO: the copy module offers both
    raise NotImplementedError("P01.03 shallow_and_deep: not implemented yet")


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
    # TODO: start from an independent copy, then apply overrides, recursing into nested dicts
    raise NotImplementedError("P01.03 with_overrides: not implemented yet")


if __name__ == "__main__":
    print(append_tag("a"), append_tag("b"))
    print(with_overrides({"db": {"host": "a", "port": 1}}, {"db": {"port": 2}}))
