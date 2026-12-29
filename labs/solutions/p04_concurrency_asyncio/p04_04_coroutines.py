"""P04.04: Coroutines, await, tasks and the event loop (reference solution)

Concept: calling an `async def` function creates a coroutine object and runs nothing. `await`
runs it and lets the event loop switch to other work whenever it suspends. `create_task`
schedules a coroutine to run concurrently. One event loop runs on one thread.

Execution flow: asyncio.run creates a loop, runs the main coroutine, then closes the loop.

Java/Spring comparison: closer to Project Reactor or CompletableFuture composition than to
threads, but written as sequential code. Java virtual threads make blocking calls cheap;
asyncio requires explicitly awaitable libraries.

Common mistakes: forgetting `await`; awaiting tasks one by one as they are created (which is
sequential); calling `time.sleep` or a blocking driver inside a coroutine.

Production note: keep references to tasks, or they may be garbage collected.

Complexity: concurrent I/O takes about as long as the slowest call instead of the sum.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_04_coroutines.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p04_concurrency_asyncio.p04_04_coroutines
"""

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any

type Factory[T] = Callable[[], Awaitable[T]]


async def greet(name: str) -> str:
    """Yield to the event loop once, then return "hello <name>"."""
    await asyncio.sleep(0)
    return f"hello {name}"


def greet_sync(name: str) -> str:
    """Call `greet` from ordinary synchronous code."""
    return asyncio.run(greet(name))


async def run_sequentially[T](factories: list[Factory[T]]) -> list[T]:
    """Run each operation only after the previous one has finished; return results in order."""
    return [await factory() for factory in factories]


async def run_concurrently[T](factories: list[Factory[T]]) -> list[T]:
    """Start every operation before waiting for any; return results in input order."""

    async def call(factory: Factory[T]) -> T:
        return await factory()

    tasks = [asyncio.create_task(call(factory)) for factory in factories]
    return [await task for task in tasks]


async def load_dashboard(
    user_id: int,
    fetch_user: Callable[[int], Awaitable[Any]],
    fetch_orders: Callable[[int], Awaitable[Any]],
) -> dict[str, Any]:
    """Return {"user": ..., "orders": ...}, running both fetches concurrently."""
    user, orders = await run_concurrently(
        [lambda: fetch_user(user_id), lambda: fetch_orders(user_id)]
    )
    return {"user": user, "orders": orders}


if __name__ == "__main__":
    print(greet_sync("asyncio"))
