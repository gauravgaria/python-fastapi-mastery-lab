"""P04.05: gather, TaskGroup and semaphores

Difficulty: Advanced   Estimated time: 20 minutes
Concepts: asyncio.gather, TaskGroup, ExceptionGroup, Semaphore, background task references

Level 1 (syntax):   gather_settled
Level 2 (concept):  run_all_or_cancel, start_background
Level 3 (backend):  bounded_map (protect a downstream service)

Edge cases: empty input, one task failing while others are still waiting, and `except*` for
handling an ExceptionGroup.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_05_structured_concurrency.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p04_concurrency_asyncio.p04_05_structured_concurrency
"""

import asyncio
from collections.abc import Awaitable, Callable, Coroutine
from typing import Any

type Factory[T] = Callable[[], Awaitable[T]]


async def gather_settled[T](factories: list[Factory[T]]) -> list[T | BaseException]:
    """Run everything concurrently and return, in order, each result or the raised exception."""
    # TODO: gather has an option that returns exceptions instead of raising
    raise NotImplementedError("P04.05 gather_settled: not implemented yet")


async def run_all_or_cancel[T](factories: list[Factory[T]]) -> list[T]:
    """Run everything concurrently and return results in order.

    If any operation fails, the others are cancelled and an ExceptionGroup is raised.
    """
    # TODO: use a TaskGroup and read the results after the block
    raise NotImplementedError("P04.05 run_all_or_cancel: not implemented yet")


def start_background(
    coroutine: Coroutine[Any, Any, Any], registry: set[asyncio.Task[Any]]
) -> asyncio.Task[Any]:
    """Schedule `coroutine` as a task.

    The task must be held in `registry` while it runs and removed from it when it finishes.
    Must be called while an event loop is running.
    """
    # TODO: add the task to the set and attach a done callback
    raise NotImplementedError("P04.05 start_background: not implemented yet")


async def bounded_map[T, R](
    function: Callable[[T], Awaitable[R]], items: list[T], limit: int
) -> list[R]:
    """Await `function(item)` for every item with at most `limit` calls in progress.

    Results keep the input order, and `limit` calls should be in progress whenever enough
    items remain.

    Raises:
        ValueError: if limit is below 1.
    """
    # TODO: wrap each call in a function that holds a semaphore
    raise NotImplementedError("P04.05 bounded_map: not implemented yet")


if __name__ == "__main__":

    async def double(number: int) -> int:
        await asyncio.sleep(0)
        return number * 2

    print(asyncio.run(bounded_map(double, [1, 2, 3], limit=2)))
