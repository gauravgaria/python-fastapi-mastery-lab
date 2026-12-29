import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


@pytest.fixture
def client(impl, tmp_path):
    engine = create_engine(
        f"sqlite:///{tmp_path / 'lab.db'}", connect_args={"check_same_thread": False}
    )
    impl.Base.metadata.create_all(engine)
    yield TestClient(impl.create_app(sessionmaker(engine)))
    engine.dispose()


def test_create_read_complete(client):
    created = client.post("/tasks", json={"title": "a"})
    assert created.status_code == 201
    assert created.json() == {"id": 1, "title": "a", "done": False}
    assert client.get("/tasks/1").json() == created.json()
    assert client.post("/tasks/1/complete").json()["done"] is True
    assert client.get("/tasks/1").json()["done"] is True
    assert client.post("/tasks/1/complete").status_code == 409


def test_errors(client):
    client.post("/tasks", json={"title": "a"})
    assert client.post("/tasks", json={"title": "a"}).status_code == 409
    assert client.post("/tasks", json={"title": ""}).status_code == 422
    assert client.get("/tasks/9").status_code == 404
    assert client.post("/tasks/9/complete").status_code == 404


def test_listing(client):
    for title in "abc":
        client.post("/tasks", json={"title": title})
    response = client.get("/tasks", params={"limit": 2, "offset": 1})
    assert [task["title"] for task in response.json()] == ["b", "c"]
    assert client.get("/tasks", params={"limit": 101}).status_code == 422


def test_service_translates_a_race_into_duplicate_title(impl, tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'race.db'}")
    impl.Base.metadata.create_all(engine)
    with sessionmaker(engine)() as session:
        service = impl.TaskService(session)
        service.create("a")
        # Pretend the pre-check ran before another request inserted the same title.
        monkeypatch.setattr(service.tasks, "title_exists", lambda title: False)
        with pytest.raises(impl.DuplicateTitle):
            service.create("a")
    engine.dispose()
