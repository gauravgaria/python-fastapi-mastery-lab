import asyncio
import json
import logging

import pytest
from fastapi.testclient import TestClient

LOGGER = logging.getLogger("lab.p08")


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


@pytest.fixture
def clock():
    return FakeClock()


def test_ttl_expiry(impl, clock):
    cache = impl.TTLCache(10, clock)
    cache.set("a", 1)
    clock.now = 9.9
    assert cache.get("a") == 1
    clock.now = 10.0
    assert cache.get("a") is None
    assert cache.get("missing") is None


def test_ttl_eviction(impl, clock):
    cache = impl.TTLCache(10, clock, max_size=2)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("a", 3)  # "b" is now the oldest
    cache.set("c", 4)
    assert (cache.get("a"), cache.get("b"), cache.get("c")) == (3, None, 4)


def test_token_bucket(impl, clock):
    bucket = impl.TokenBucket(2, 0.5, clock)
    assert [bucket.allow() for _ in range(3)] == [True, True, False]
    clock.now = 1.0
    assert bucket.allow() is False
    clock.now = 2.0
    assert bucket.allow() is True
    clock.now = 100.0
    assert [bucket.allow() for _ in range(3)] == [True, True, False]


def test_in_flight_limiter(impl):
    async def scenario():
        limiter = impl.InFlightLimiter(1)
        release = asyncio.Event()

        async def slow():
            await release.wait()
            return "slow"

        async def quick():
            return "quick"

        async def broken():
            raise KeyError

        running = asyncio.create_task(limiter.run(slow))
        await asyncio.sleep(0)
        with pytest.raises(impl.Overloaded):
            await limiter.run(quick)
        release.set()
        assert await running == "slow"
        with pytest.raises(KeyError):
            await limiter.run(broken)
        assert await limiter.run(quick) == "quick"

    asyncio.run(scenario())


def test_json_formatter(impl):
    record = logging.LogRecord("svc", logging.INFO, __file__, 1, "hello %s", ("bo",), None)
    expected = {"level": "INFO", "logger": "svc", "message": "hello bo"}
    assert json.loads(impl.JsonFormatter().format(record)) == expected
    record.request_id = "r1"
    assert json.loads(impl.JsonFormatter().format(record)) == expected | {"request_id": "r1"}


def test_health(impl, clock):
    state = {"db": True}

    def cache_check():
        raise ConnectionError

    bucket = impl.TokenBucket(1, 1, clock)
    ready = TestClient(impl.create_app(bucket, {"db": lambda: state["db"]}, LOGGER))
    assert ready.get("/health/ready").json() == {"status": "ready"}
    state["db"] = False
    assert ready.get("/health/ready").status_code == 503
    assert ready.get("/health/live").json() == {"status": "alive"}

    failing = TestClient(impl.create_app(bucket, {"cache": cache_check}, LOGGER))
    response = failing.get("/health/ready")
    assert response.status_code == 503
    assert response.json() == {"status": "not_ready", "failed": ["cache"]}


def test_work_is_rate_limited_and_logged(impl, clock, caplog):
    caplog.set_level(logging.INFO, logger="lab.p08")
    client = TestClient(impl.create_app(impl.TokenBucket(1, 1, clock), {}, LOGGER))
    assert client.get("/work", headers={"X-Request-ID": "r-7"}).json() == {"status": "done"}
    limited = client.get("/work")
    assert (limited.status_code, limited.headers["Retry-After"]) == (429, "1")
    [record] = [record for record in caplog.records if record.name == "lab.p08"]
    assert (record.getMessage(), record.request_id) == ("work served", "r-7")
