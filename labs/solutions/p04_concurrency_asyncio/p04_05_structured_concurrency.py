"""P04.05: gather, TaskGroup and semaphores (reference solution)

Concept: `gather` waits for many awaitables and returns results in input order; by default one
failure propagates while the others keep running. `TaskGroup` is structured concurrency: on the
first failure it cancels the siblings and raises an ExceptionGroup after all have finished. A
semaphore limits how many coroutines are inside a section at once.

Java/Spring comparison: `CompletableFuture.allOf` resembles gather; Java structured
concurrency scopes resemble TaskGroup; `java.util.concurrent.Semaphore` is the same idea.

Common mistakes: expecting gather to cancel siblings; swallowing `CancelledError`; fire and
forget without keeping a reference; unbounded fan-out over a large list.

Production note: always bound concurrency to what the downstream system can take.

Complexity: bounded_map creates O(n) tasks but runs at most `limit` calls at a time.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_05_structured_concurrency.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p04_concurrency_asyncio.p04_05_structured_concurrency
"""

import asyncio
from collections.abc import Awaitable, Callable, Coroutine
from typing import Any

type Factory[T] = Callable[[], Awaitable[T]]


async def gather_settled[T](factories: list[Factory[T]]) -> list[T | BaseException]:
    """Run everything concurrently and return, in order, each result or the raised exception."""
    return await asyncio.gather(*(factory() for factory in factories), return_exceptions=True)


async def run_all_or_cancel[T](factories: list[Factory[T]]) -> list[T]:
    """Run everything concurrently and return results in order.

    If any operation fails, the others are cancelled and an ExceptionGroup is raised.
    """

    async def call(factory: Factory[T]) -> T:
        return await factory()

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(call(factory)) for factory in factories]
    return [task.result() for task in tasks]


def start_background(
    coroutine: Coroutine[Any, Any, Any], registry: set[asyncio.Task[Any]]
) -> asyncio.Task[Any]:
    """Schedule `coroutine` as a task.

    The task must be held in `registry` while it runs and removed from it when it finishes.
    Must be called while an event loop is running.
    """
    task = asyncio.create_task(coroutine)
    registry.add(task)
    task.add_done_callback(registry.discard)
    return task


async def bounded_map[T, R](
    function: Callable[[T], Awaitable[R]], items: list[T], limit: int
) -> list[R]:
    """Await `function(item)` for every item with at most `limit` calls in progress.

    Results keep the input order, and `limit` calls should be in progress whenever enough
    items remain.

    Raises:
        ValueError: if limit is below 1.
    """
    if limit < 1:
        raise ValueError("limit must be at least 1")
    slots = asyncio.Semaphore(limit)

    async def guarded(item: T) -> R:
        async with slots:
            return await function(item)

    return await asyncio.gather(*(guarded(item) for item in items))


if __name__ == "__main__":

    async def double(number: int) -> int:
        await asyncio.sleep(0)
        return number * 2

    print(asyncio.run(bounded_map(double, [1, 2, 3], limit=2)))
