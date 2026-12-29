"""P04.04: Coroutines, await, tasks and the event loop

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: async def, await, asyncio.run, create_task, sequential vs concurrent execution

Level 1 (syntax):   greet, greet_sync
Level 2 (concept):  run_sequentially, run_concurrently
Level 3 (backend):  load_dashboard (two independent calls must overlap)

A "factory" is a zero-argument callable that returns an awaitable. Nothing starts until you
call it. In this exercise use `asyncio.create_task`; do not use gather or TaskGroup yet.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_04_coroutines.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p04_concurrency_asyncio.p04_04_coroutines
"""

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any

type Factory[T] = Callable[[], Awaitable[T]]


async def greet(name: str) -> str:
    """Yield to the event loop once, then return "hello <name>"."""
    # TODO: asyncio.sleep(0) is the smallest possible suspension
    raise NotImplementedError("P04.04 greet: not implemented yet")


def greet_sync(name: str) -> str:
    """Call `greet` from ordinary synchronous code."""
    # TODO: one function starts an event loop for a coroutine
    raise NotImplementedError("P04.04 greet_sync: not implemented yet")


async def run_sequentially[T](factories: list[Factory[T]]) -> list[T]:
    """Run each operation only after the previous one has finished; return results in order."""
    # TODO: await inside the loop
    raise NotImplementedError("P04.04 run_sequentially: not implemented yet")


async def run_concurrently[T](factories: list[Factory[T]]) -> list[T]:
    """Start every operation before waiting for any; return results in input order."""
    # TODO: create all the tasks first, await them afterwards
    raise NotImplementedError("P04.04 run_concurrently: not implemented yet")


async def load_dashboard(
    user_id: int,
    fetch_user: Callable[[int], Awaitable[Any]],
    fetch_orders: Callable[[int], Awaitable[Any]],
) -> dict[str, Any]:
    """Return {"user": ..., "orders": ...}, running both fetches concurrently."""
    # TODO: reuse run_concurrently
    raise NotImplementedError("P04.04 load_dashboard: not implemented yet")


if __name__ == "__main__":
    print(greet_sync("asyncio"))
