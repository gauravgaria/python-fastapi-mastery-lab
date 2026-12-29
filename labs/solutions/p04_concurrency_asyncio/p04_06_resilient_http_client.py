"""P04.06: Reusable HTTPX clients, timeouts, retries and cancellation (reference solution)

Concept: create one AsyncClient and reuse it so connections are pooled. Timeouts bound each
phase of one attempt; a deadline bounds the whole operation including retries. Cancellation is
delivered as `CancelledError` at an await point. `to_thread` moves a blocking call off the
event loop.

Java/Spring comparison: a shared `WebClient` with connection-pool settings and Resilience4j
retry and time limiter.

Common mistakes: a new client per request; retrying 4xx or non-idempotent writes; no backoff;
catching `BaseException` and swallowing cancellation; assuming a cancelled `to_thread` call
stops the underlying thread (it does not).

Production note: add jitter to backoff and a retry budget so that many clients do not retry in
step.

Complexity: at most retries + 1 attempts, with delays backoff * (1, 2, 4, ...).

Run the tests:
    uv run pytest tests/labs/p04/test_p04_06_resilient_http_client.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p04_concurrency_asyncio.p04_06_resilient_http_client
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
    return httpx.AsyncClient(
        base_url=base_url,
        transport=transport,
        timeout=httpx.Timeout(2.0, connect=1.0, pool=1.0),
        limits=httpx.Limits(max_connections=10, max_keepalive_connections=5),
    )


async def offload[R](function: Callable[..., R], *args: Any) -> R:
    """Run a blocking function in a worker thread and return its result."""
    return await asyncio.to_thread(function, *args)


async def with_deadline[T](operation: Callable[[], Awaitable[T]], seconds: float) -> T:
    """Await `operation()` but give up after `seconds`.

    Raises:
        TimeoutError: when the deadline passes; the operation must be cancelled.
    """
    async with asyncio.timeout(seconds):
        return await operation()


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
    for attempt in range(retries + 1):
        last_attempt = attempt == retries
        try:
            response = await client.get(path)
        except httpx.TransportError:
            if last_attempt:
                raise
        else:
            if response.status_code not in TRANSIENT_STATUSES or last_attempt:
                response.raise_for_status()
                return response.json()
        await sleep(backoff * 2**attempt)
    raise ValueError("retries must not be negative")


async def fetch_all(
    client: httpx.AsyncClient, paths: list[str], *, max_in_flight: int
) -> list[Any]:
    """Fetch every path with `get_json` over the shared client, without closing it.

    At most `max_in_flight` requests run at once. Results keep the order of `paths`.
    """
    slots = asyncio.Semaphore(max_in_flight)

    async def one(path: str) -> Any:
        async with slots:
            return await get_json(client, path)

    return await asyncio.gather(*(one(path) for path in paths))


if __name__ == "__main__":

    async def main() -> None:
        transport = httpx.MockTransport(lambda request: httpx.Response(200, json={"ok": True}))
        async with build_client("http://service.local", transport) as client:
            print(await get_json(client, "/status"))

    asyncio.run(main())
