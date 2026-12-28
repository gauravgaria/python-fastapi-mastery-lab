"""P03.03: Context managers, with and contextlib (reference solution)

Concept: `with` calls `__enter__`, runs the block, and always calls `__exit__` with the
exception details (or None). Returning a truthy value from `__exit__` suppresses the exception.
`@contextmanager` turns a generator with a single `yield` into a context manager; the exception
is re-raised at the `yield`.

Java/Spring comparison: `try-with-resources` and `AutoCloseable`; the transaction example is a
manual `@Transactional`.

Common mistakes: returning True from `__exit__` by accident; a `@contextmanager` without
try/except around `yield`, so cleanup is skipped on errors.

Production note: use context managers for locks, sessions, files and clients.

Complexity: O(1) overhead.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_03_context_managers.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p03_generators_resources.p03_03_context_managers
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
        self.events.append(f"open:{self.name}")
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool:
        self.events.append(f"close:{self.name}")
        return False


class Suppress:
    """Swallow exceptions of the given types and keep the swallowed one in `error`.

    Subclasses of the given types are swallowed too. Other exceptions propagate.
    """

    def __init__(self, *exception_types: type[BaseException]) -> None:
        self.exception_types = exception_types
        self.error: BaseException | None = None

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool:
        if exc_type is not None and issubclass(exc_type, self.exception_types):
            self.error = exc
            return True
        return False


@contextmanager
def transaction(events: list[str]) -> Iterator[list[str]]:
    """Simulate a transaction.

    Appends "begin", then yields a list for pending writes. On success appends one
    "write:<item>" per pending item followed by "commit". If the block raises, appends
    "rollback" only and re-raises. In both cases appends "close" last.
    """
    events.append("begin")
    pending: list[str] = []
    try:
        yield pending
    except BaseException:
        events.append("rollback")
        raise
    else:
        events.extend(f"write:{item}" for item in pending)
        events.append("commit")
    finally:
        events.append("close")


if __name__ == "__main__":
    log: list[str] = []
    with transaction(log) as writes:
        writes.append("order-1")
    print(log)
