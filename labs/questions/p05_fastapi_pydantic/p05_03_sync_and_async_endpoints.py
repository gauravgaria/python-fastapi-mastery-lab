"""P05.03: def versus async def endpoints

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: threadpool execution, event loop, run_in_threadpool, concurrent awaits

The two lookups are injected: `blocking_lookup` is an ordinary function (think: legacy driver),
`async_lookup` is a coroutine function (think: async driver). Implement the four handlers.

Level 1 (syntax):   /sync and /async
Level 2 (concept):  /offload (an async handler that must call blocking code safely)
Level 3 (backend):  /combined (several async lookups at the same time)

The tests detect whether the blocking function was called on the event loop thread.

Run the tests:
    uv run pytest tests/labs/p05/test_p05_03_sync_and_async_endpoints.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p05_fastapi_pydantic.p05_03_sync_and_async_endpoints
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
        # TODO: just call it; FastAPI already runs this handler in a thread
        raise NotImplementedError("P05.03 read_sync: not implemented yet")

    @app.get("/async/{item_id}")
    async def read_async(item_id: str) -> dict[str, str]:
        """Coroutine handler using the async lookup."""
        # TODO: await it
        raise NotImplementedError("P05.03 read_async: not implemented yet")

    @app.get("/offload/{item_id}")
    async def read_offload(item_id: str) -> dict[str, str]:
        """Coroutine handler that must use the blocking lookup without blocking the loop."""
        # TODO: hand the call to the threadpool and await the result
        raise NotImplementedError("P05.03 read_offload: not implemented yet")

    @app.get("/combined")
    async def read_combined(ids: Annotated[list[str], Query()]) -> dict[str, list[str]]:
        """Return {"values": [...]} in the order of `ids`, looking them up concurrently."""
        # TODO: gather the coroutines
        raise NotImplementedError("P05.03 read_combined: not implemented yet")

    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    async def lookup(item_id: str) -> str:
        return item_id.upper()

    client = TestClient(create_app(str.upper, lookup))
    print(client.get("/combined", params={"ids": ["a", "b"]}).json())
