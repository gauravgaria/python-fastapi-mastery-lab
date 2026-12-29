"""P03.03: Context managers, with and contextlib

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: __enter__, __exit__, contextlib.contextmanager, exception suppression

Level 1 (syntax):   ManagedResource
Level 2 (concept):  Suppress
Level 3 (backend):  transaction (a generator-based context manager)

Events are recorded in a list you are given, so tests can check the order of operations.
Edge cases: the body raises; nested blocks close in reverse order.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_03_context_managers.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p03_generators_resources.p03_03_context_managers
"""

from collections.abc import Iterator
from contextlib import contextmanager
from types import TracebackType
from typing import Self


class ManagedResource:
    """Appends "open:<name>" on entry and "close:<name>" on exit to `events`."""

    def __init__(self, name: str, events: list[str]) -> None:
        self.name = name
        self.events = events

    def __enter__(self) -> Self:
        # TODO: record the event and return the object bound by `as`
        raise NotImplementedError("P03.03 __enter__: not implemented yet")

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool:
        # TODO: record the event and let exceptions propagate
        raise NotImplementedError("P03.03 __exit__: not implemented yet")


class Suppress:
    """Swallow exceptions of the given types and keep the swallowed one in `error`.

    Subclasses of the given types are swallowed too. Other exceptions propagate.
    """

    def __init__(self, *exception_types: type[BaseException]) -> None:
        self.exception_types = exception_types
        self.error: BaseException | None = None

    def __enter__(self) -> Self:
        # TODO: return the object so the caller can inspect `error` later
        raise NotImplementedError("P03.03 __enter__: not implemented yet")

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool:
        # TODO: decide from exc_type; the return value controls suppression
        raise NotImplementedError("P03.03 __exit__: not implemented yet")


@contextmanager
def transaction(events: list[str]) -> Iterator[list[str]]:
    """Simulate a transaction.

    Appends "begin", then yields a list for pending writes. On success appends one
    "write:<item>" per pending item followed by "commit". If the block raises, appends
    "rollback" only and re-raises. In both cases appends "close" last.
    """
    # TODO: wrap the yield in try / except / else / finally
    raise NotImplementedError("P03.03 transaction: not implemented yet")


if __name__ == "__main__":
    log: list[str] = []
    with transaction(log) as writes:
        writes.append("order-1")
    print(log)
