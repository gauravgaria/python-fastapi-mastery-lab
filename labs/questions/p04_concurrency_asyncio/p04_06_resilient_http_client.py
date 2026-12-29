"""P04.06: Reusable HTTPX clients, timeouts, retries and cancellation

Difficulty: Advanced   Estimated time: 25 minutes
Concepts: httpx.AsyncClient, pooling, timeouts, bounded retry, deadlines, cancellation, to_thread

Level 1 (syntax):   build_client, offload
Level 2 (concept):  with_deadline
Level 3 (backend):  get_json (bounded retries), fetch_all (one shared client, bounded)

No network is used: tests give the client an `httpx.MockTransport`.
Retry only transport errors (including timeouts) and the statuses in TRANSIENT_STATUSES.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_06_resilient_http_client.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p04_concurrency_asyncio.p04_06_resilient_http_client
"""

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any

import httpx

TRANSIENT_STATUSES = frozenset({502, 503, 504})


def build_client(
    base_url: str, transport: httpx.AsyncBaseTransport | None = None
) -> httpx.AsyncClient:
    """Create the client a service would share for its whole lifetime.

    Settings: connect timeout 1s, pool timeout 1s, read and write timeouts 2s, at most 10
    connections of which 5 may be kept alive.
    """
    # TODO: look at httpx.Timeout and httpx.Limits
    raise NotImplementedError("P04.06 build_client: not implemented yet")


async def offload[R](function: Callable[..., R], *args: Any) -> R:
    """Run a blocking function in a worker thread and return its result."""
    # TODO: asyncio has a one-line helper for this
    raise NotImplementedError("P04.06 offload: not implemented yet")


async def with_deadline[T](operation: Callable[[], Awaitable[T]], seconds: float) -> T:
    """Await `operation()` but give up after `seconds`.

    Raises:
        TimeoutError: when the deadline passes; the operation must be cancelled.
    """
    # TODO: asyncio offers a context manager for deadlines
    raise NotImplementedError("P04.06 with_deadline: not implemented yet")


async def get_json(
    client: httpx.AsyncClient,
    path: str,
    *,
    retries: int = 2,
    backoff: float = 0.1,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
) -> Any:
    """GET `path` and return the decoded JSON body.

    Transient failures are retried up to `retries` times, awaiting `sleep(backoff)`,
    `sleep(backoff * 2)`, `sleep(backoff * 4)`, ... before each retry.

    Raises:
        httpx.HTTPStatusError: immediately for other error statuses, or after the last attempt.
        httpx.TransportError: if the last attempt fails at transport level.
    """
    # TODO: loop over attempts; decide what is retryable before sleeping
    raise NotImplementedError("P04.06 get_json: not implemented yet")


async def fetch_all(
    client: httpx.AsyncClient, paths: list[str], *, max_in_flight: int
) -> list[Any]:
    """Fetch every path with `get_json` over the shared client, without closing it.

    At most `max_in_flight` requests run at once. Results keep the order of `paths`.
    """
    # TODO: a semaphore around get_json, then gather
    raise NotImplementedError("P04.06 fetch_all: not implemented yet")


if __name__ == "__main__":

    async def main() -> None:
        transport = httpx.MockTransport(lambda request: httpx.Response(200, json={"ok": True}))
        async with build_client("http://service.local", transport) as client:
            print(await get_json(client, "/status"))

    asyncio.run(main())
