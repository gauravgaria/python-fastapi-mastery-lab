import pytest
from fastapi.testclient import TestClient


def test_start_and_stop_order(impl):
    events = []
    resources = [impl.FakeResource("db", events), impl.FakeResource("cache", events)]
    app = impl.create_app(resources)
    assert events == []
    with TestClient(app) as client:
        assert events == ["start:db", "start:cache"]
        assert client.get("/status").json() == {"running": ["cache", "db"]}
    assert events == ["start:db", "start:cache", "stop:cache", "stop:db"]


def test_failed_startup_stops_only_started_resources(impl):
    events = []
    resources = [
        impl.FakeResource("db", events),
        impl.FakeResource("broker", events, fail_on_start=True),
        impl.FakeResource("cache", events),
    ]
    with (
        pytest.raises(RuntimeError, match="broker failed to start"),
        TestClient(impl.create_app(resources)),
    ):
        pass
    assert events == ["start:db", "stop:db"]
