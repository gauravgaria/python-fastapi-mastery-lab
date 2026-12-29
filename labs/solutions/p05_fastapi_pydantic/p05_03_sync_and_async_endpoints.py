"""P05.03: def versus async def endpoints (reference solution)

Concept: FastAPI runs a `def` endpoint in a worker thread and an `async def` endpoint directly
on the event loop. Blocking inside `async def` stalls every request handled by that worker.

Decision rule: awaitable library -> `async def`; blocking library -> `def`; an async handler
that needs one blocking call -> `run_in_threadpool` (or `asyncio.to_thread`).

Java/Spring comparison: blocking on a WebFlux event loop thread versus a Spring MVC request
thread.

Common mistakes: `async def` with `time.sleep`, `requests` or a sync database session;
believing `async def` makes code faster by itself.

Production note: the threadpool is bounded (40 threads by default), so slow blocking calls can
still exhaust it.

Complexity: /combined takes about as long as the slowest lookup, not the sum.

Run the tests:
    uv run pytest tests/labs/p05/test_p05_03_sync_and_async_endpoints.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p05_fastapi_pydantic.p05_03_sync_and_async_endpoints
"""

import asyncio
from collections.abc import Awaitable, Callable
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.concurrency import run_in_threadpool


def create_app(
    blocking_lookup: Callable[[str], str], async_lookup: Callable[[str], Awaitable[str]]
) -> FastAPI:
    """Create the application. Every single-item route returns {"value": <lookup result>}."""
    app = FastAPI()

    @app.get("/sync/{item_id}")
    def read_sync(item_id: str) -> dict[str, str]:
        """Plain def handler using the blocking lookup."""
        return {"value": blocking_lookup(item_id)}

    @app.get("/async/{item_id}")
    async def read_async(item_id: str) -> dict[str, str]:
        """Coroutine handler using the async lookup."""
        return {"value": await async_lookup(item_id)}

    @app.get("/offload/{item_id}")
    async def read_offload(item_id: str) -> dict[str, str]:
        """Coroutine handler that must use the blocking lookup without blocking the loop."""
        return {"value": await run_in_threadpool(blocking_lookup, item_id)}

    @app.get("/combined")
    async def read_combined(ids: Annotated[list[str], Query()]) -> dict[str, list[str]]:
        """Return {"values": [...]} in the order of `ids`, looking them up concurrently."""
        return {"values": await asyncio.gather(*(async_lookup(item_id) for item_id in ids))}

    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    async def lookup(item_id: str) -> str:
        return item_id.upper()

    client = TestClient(create_app(str.upper, lookup))
    print(client.get("/combined", params={"ids": ["a", "b"]}).json())
