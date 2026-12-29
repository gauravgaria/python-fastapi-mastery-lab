import asyncio

import pytest
from fastapi.testclient import TestClient


def on_event_loop() -> bool:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return False
    return True


@pytest.fixture
def calls():
    return []


@pytest.fixture
def client(impl, calls):
    def blocking_lookup(item_id):
        calls.append(("blocking", on_event_loop()))
        return f"b-{item_id}"

    async def async_lookup(item_id):
        calls.append(("async", on_event_loop()))
        return f"a-{item_id}"

    return TestClient(impl.create_app(blocking_lookup, async_lookup))


@pytest.mark.parametrize(
    ("path", "value", "call"),
    [
        ("/sync/1", "b-1", ("blocking", False)),
        ("/async/2", "a-2", ("async", True)),
        ("/offload/3", "b-3", ("blocking", False)),
    ],
)
def test_single_lookups(client, calls, path, value, call):
    assert client.get(path).json() == {"value": value}
    assert calls == [call]


def test_combined_lookups_overlap(impl):
    started = []

    async def async_lookup(item_id):
        started.append(item_id)
        async with asyncio.timeout(2):
            while len(started) < 3:  # only finishes if all three are in progress together
                await asyncio.sleep(0)
        return item_id.upper()

    client = TestClient(impl.create_app(str, async_lookup))
    response = client.get("/combined", params={"ids": ["x", "y", "z"]})
    assert response.json() == {"values": ["X", "Y", "Z"]}
