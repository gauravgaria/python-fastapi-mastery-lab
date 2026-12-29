import asyncio
import threading

import httpx
import pytest


def scripted_transport(*outcomes):
    """Answer successive requests with the given statuses or exceptions."""
    remaining = list(outcomes)
    requests = []

    def handler(request):
        requests.append(request)
        outcome = remaining.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return httpx.Response(outcome, json={"status": outcome})

    return httpx.MockTransport(handler), requests


def call_get_json(impl, transport, **options):
    delays = []

    async def sleep(seconds):
        delays.append(seconds)

    async def scenario():
        async with httpx.AsyncClient(base_url="http://svc", transport=transport) as client:
            return await impl.get_json(client, "/x", sleep=sleep, **options)

    return asyncio.run(scenario()), delays


def test_build_client_settings(impl):
    async def scenario():
        async with impl.build_client("http://svc") as client:
            return client.base_url.host, client.timeout

    host, timeout = asyncio.run(scenario())
    assert host == "svc"
    assert (timeout.connect, timeout.read, timeout.write, timeout.pool) == (1.0, 2.0, 2.0, 1.0)


def test_get_json_retries_transient_failures_with_backoff(impl):
    transport, requests = scripted_transport(503, httpx.ConnectTimeout("slow"), 200)
    body, delays = call_get_json(impl, transport, backoff=0.5)
    assert body == {"status": 200}
    assert delays == [0.5, 1.0]
    assert len(requests) == 3


@pytest.mark.parametrize("status", [400, 404, 500])
def test_get_json_does_not_retry_permanent_errors(impl, status):
    transport, requests = scripted_transport(status)
    with pytest.raises(httpx.HTTPStatusError):
        call_get_json(impl, transport)
    assert len(requests) == 1


@pytest.mark.parametrize(
    ("outcome", "error"),
    [(503, httpx.HTTPStatusError), (httpx.ConnectError("down"), httpx.ConnectError)],
)
def test_get_json_gives_up_after_retries(impl, outcome, error):
    transport, requests = scripted_transport(outcome, outcome, outcome)
    with pytest.raises(error):
        call_get_json(impl, transport, retries=2)
    assert len(requests) == 3


def test_with_deadline(impl):
    cancelled = []

    async def fast():
        return "done"

    async def never():
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.append(True)
            raise

    assert asyncio.run(impl.with_deadline(fast, 5)) == "done"
    with pytest.raises(TimeoutError):
        asyncio.run(impl.with_deadline(never, 0.01))
    assert cancelled == [True]


def test_offload_runs_outside_the_event_loop_thread(impl):
    async def scenario():
        return await impl.offload(lambda a, b: (a + b, threading.get_ident()), 1, 2)

    total, thread_id = asyncio.run(scenario())
    assert total == 3
    assert thread_id != threading.get_ident()


def test_fetch_all_is_bounded_and_keeps_the_client_open(impl):
    running, peak = 0, 0

    async def handler(request):
        nonlocal running, peak
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0)
        running -= 1
        return httpx.Response(200, json={"path": request.url.path})

    async def scenario():
        transport = httpx.MockTransport(handler)
        async with httpx.AsyncClient(base_url="http://svc", transport=transport) as client:
            results = await impl.fetch_all(client, [f"/{n}" for n in range(6)], max_in_flight=2)
            return results, client.is_closed

    results, closed = asyncio.run(scenario())
    assert results == [{"path": f"/{n}"} for n in range(6)]
    assert peak == 2
    assert closed is False
