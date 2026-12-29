import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

pytestmark = pytest.mark.postgres


def test_api_on_postgresql(impl, pg_url):
    engine = create_engine(pg_url)
    try:
        impl.Base.metadata.create_all(engine)
        client = TestClient(impl.create_app(sessionmaker(engine)))
        assert client.post("/tasks", json={"title": "a"}).status_code == 201
        assert client.post("/tasks", json={"title": "a"}).status_code == 409
        assert client.post("/tasks/1/complete").json() == {"id": 1, "title": "a", "done": True}
        assert len(client.get("/tasks").json()) == 1
    finally:
        engine.dispose()
