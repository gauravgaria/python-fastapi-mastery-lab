import asyncio

import pytest


def succeed(value):
    async def operation():
        await asyncio.sleep(0)
        return value

    return operation


async def fail():
    raise ValueError("boom")


def test_gather_settled(impl):
    results = asyncio.run(impl.gather_settled([succeed(1), fail, succeed(2)]))
    assert results[0] == 1 and results[2] == 2
    assert isinstance(results[1], ValueError)
    assert asyncio.run(impl.gather_settled([])) == []


def test_run_all_or_cancel_success(impl):
    assert asyncio.run(impl.run_all_or_cancel([succeed(1), succeed(2)])) == [1, 2]


def test_run_all_or_cancel_cancels_siblings(impl):
    cancelled = []

    async def wait_forever():
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.append(True)
            raise

    async def scenario():
        async with asyncio.timeout(2):
            await impl.run_all_or_cancel([wait_forever, fail])

    with pytest.raises(ExceptionGroup) as raised:
        asyncio.run(scenario())
    assert raised.group_contains(ValueError)
    assert cancelled == [True]


def test_start_background(impl):
    async def scenario():
        registry = set()
        release = asyncio.Event()
        task = impl.start_background(release.wait(), registry)
        assert task in registry
        release.set()
        await task
        await asyncio.sleep(0)
        return registry

    assert asyncio.run(scenario()) == set()


def test_bounded_map_respects_and_uses_the_limit(impl):
    running, peak = 0, 0

    async def work(number):
        nonlocal running, peak
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0)
        running -= 1
        return number * 2

    assert asyncio.run(impl.bounded_map(work, list(range(10)), limit=3)) == list(range(0, 20, 2))
    assert peak == 3


def test_bounded_map_rejects_bad_limit(impl):
    with pytest.raises(ValueError):
        asyncio.run(impl.bounded_map(succeed, [1], limit=0))
