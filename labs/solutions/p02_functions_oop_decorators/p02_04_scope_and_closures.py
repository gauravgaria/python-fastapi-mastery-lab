"""P02.04: LEGB scope, closures, global and nonlocal (reference solution)

Concept: names are resolved Local, Enclosing, Global, Built-in. Any assignment inside a
function makes the name local unless it is declared `nonlocal` or `global`. A closure keeps the
enclosing variables themselves, not their values, so loop variables are looked up late.

Java/Spring comparison: Java lambdas capture only effectively final values; Python closures can
rebind captured variables with `nonlocal`. A closure is a lightweight alternative to a class
with one method.

Common mistakes: `count += 1` without `nonlocal` raises UnboundLocalError; all lambdas created
in a loop seeing the final loop value.

Production note: module globals are per process (each Uvicorn worker has its own) and need a
lock under threads. Prefer injected objects over `global`.

Complexity: every closure call is O(1) on average.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_04_scope_and_closures.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p02_functions_oop_decorators.p02_04_scope_and_closures
"""

from collections.abc import Callable

_request_total = 0


def make_multiplier(factor: int) -> Callable[[int], int]:
    """Return a function that multiplies its argument by `factor`."""

    def multiply(value: int) -> int:
        return value * factor

    return multiply


def make_counter(start: int = 0) -> Callable[[], int]:
    """Return a function that yields start + 1, start + 2, ... on successive calls."""
    count = start

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def record_request() -> int:
    """Increment the module-level `_request_total` and return it."""
    global _request_total
    _request_total += 1
    return _request_total


def reset_request_total() -> None:
    """Set the module-level `_request_total` back to 0."""
    global _request_total
    _request_total = 0


def make_rate_gate(limit: int) -> Callable[[str], bool]:
    """Return `allow(client_id)` that permits each client `limit` calls in total.

    Calls beyond the limit return False. Every gate keeps its own counts.
    """
    used: dict[str, int] = {}

    def allow(client_id: str) -> bool:
        if used.get(client_id, 0) >= limit:
            return False
        used[client_id] = used.get(client_id, 0) + 1
        return True

    return allow


def build_handlers(names: list[str]) -> list[Callable[[], str]]:
    """Return one zero-argument function per name; each returns "handled <its name>"."""
    # A default argument is evaluated when the lambda is created, freezing the value.
    return [lambda name=name: f"handled {name}" for name in names]


if __name__ == "__main__":
    counter = make_counter()
    print(counter(), counter())
    print([handler() for handler in build_handlers(["a", "b"])])
