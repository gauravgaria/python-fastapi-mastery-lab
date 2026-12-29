import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def events():
    return []


@pytest.fixture
def client(impl, events):
    return TestClient(impl.create_app(events))


def test_success_commits_and_closes(client, events):
    assert client.post("/items", json={"name": "a"}).status_code == 201
    assert events == ["open", "commit", "close"]


def test_failure_rolls_back_and_closes(client, events):
    assert client.post("/items", json={"name": "  "}).status_code == 400
    assert events == ["open", "rollback", "close"]


def test_pagination(client):
    for name in "abcde":
        client.post("/items", json={"name": name})
    assert client.get("/items").json() == list("abcde")
    assert client.get("/items", params={"limit": 2, "offset": 1}).json() == ["b", "c"]


@pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 101}, {"offset": -1}])
def test_pagination_validation(client, params):
    assert client.get("/items", params=params).status_code == 422


def test_pagination_dependency(impl):
    assert impl.get_pagination(5, 2) == impl.Pagination(limit=5, offset=2)


def test_dependency_caching_is_per_request(client):
    assert client.get("/cached").json() == [1, 1]
    assert client.get("/cached").json() == [2, 2]
    assert client.get("/uncached").json() == [3, 4]


def test_session_can_be_overridden(impl, events):
    app = impl.create_app(events)
    app.dependency_overrides[impl.get_session] = lambda: None
    assert TestClient(app).get("/items").json() == []
    assert events == []
