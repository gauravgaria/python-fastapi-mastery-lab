"""P02.04: LEGB scope, closures, global and nonlocal

Difficulty: Intermediate   Estimated time: 15 minutes
Concepts: LEGB lookup, closures, nonlocal, global, late binding

Level 1 (syntax):   make_multiplier
Level 2 (concept):  make_counter, record_request / reset_request_total
Level 3 (backend):  make_rate_gate, build_handlers

Edge cases: two closures must not share state; functions created in a loop must each remember
their own value.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_04_scope_and_closures.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p02_functions_oop_decorators.p02_04_scope_and_closures
"""

from collections.abc import Callable

_request_total = 0


def make_multiplier(factor: int) -> Callable[[int], int]:
    """Return a function that multiplies its argument by `factor`."""
    # TODO: define an inner function and return it
    raise NotImplementedError("P02.04 make_multiplier: not implemented yet")


def make_counter(start: int = 0) -> Callable[[], int]:
    """Return a function that yields start + 1, start + 2, ... on successive calls."""
    # TODO: the inner function rebinds a variable of the enclosing function
    raise NotImplementedError("P02.04 make_counter: not implemented yet")


def record_request() -> int:
    """Increment the module-level `_request_total` and return it."""
    # TODO: declare which variable you are rebinding
    raise NotImplementedError("P02.04 record_request: not implemented yet")


def reset_request_total() -> None:
    """Set the module-level `_request_total` back to 0."""
    # TODO: same declaration as above
    raise NotImplementedError("P02.04 reset_request_total: not implemented yet")


def make_rate_gate(limit: int) -> Callable[[str], bool]:
    """Return `allow(client_id)` that permits each client `limit` calls in total.

    Calls beyond the limit return False. Every gate keeps its own counts.
    """
    # TODO: keep a dict in the enclosing scope; mutating it needs no nonlocal
    raise NotImplementedError("P02.04 make_rate_gate: not implemented yet")


def build_handlers(names: list[str]) -> list[Callable[[], str]]:
    """Return one zero-argument function per name; each returns "handled <its name>"."""
    # TODO: make sure each function captures the current value, not the loop variable
    raise NotImplementedError("P02.04 build_handlers: not implemented yet")


if __name__ == "__main__":
    counter = make_counter()
    print(counter(), counter())
    print([handler() for handler in build_handlers(["a", "b"])])
