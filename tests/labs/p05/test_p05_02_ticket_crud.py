import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(impl):
    return TestClient(impl.create_app())


def create(client, title="Broken printer"):
    return client.post("/tickets", json={"title": title})


def test_create_and_read(client):
    response = create(client)
    assert response.status_code == 201
    ticket = response.json()
    assert ticket == {"id": 1, "title": "Broken printer", "description": "", "status": "open"}
    assert client.get("/tickets/1").json() == ticket
    assert client.get("/tickets").json() == [ticket]


def test_apps_do_not_share_state(impl):
    create(TestClient(impl.create_app()))
    assert TestClient(impl.create_app()).get("/tickets").json() == []


def test_partial_update(client):
    create(client)
    response = client.patch("/tickets/1", json={"status": "closed", "title": None})
    assert response.status_code == 200
    assert response.json()["status"] == "closed"
    assert response.json()["title"] == "Broken printer"
    assert client.get("/tickets/1").json()["status"] == "closed"


def test_delete(client):
    create(client)
    response = client.delete("/tickets/1")
    assert (response.status_code, response.content) == (204, b"")
    assert client.get("/tickets/1").status_code == 404


@pytest.mark.parametrize(
    ("method", "body"), [("get", None), ("patch", {"title": "x"}), ("delete", None)]
)
def test_unknown_ticket(client, method, body):
    response = client.request(method, "/tickets/99", json=body)
    assert response.status_code == 404
    assert response.json() == {"detail": "ticket not found"}


@pytest.mark.parametrize("body", [{}, {"title": ""}, {"title": "x" * 101}])
def test_invalid_input(client, body):
    assert client.post("/tickets", json=body).status_code == 422


def test_openapi_contract(client):
    paths = client.get("/openapi.json").json()["paths"]
    assert set(paths["/tickets"]) == {"get", "post"}
    assert set(paths["/tickets/{ticket_id}"]) == {"get", "patch", "delete"}
    assert paths["/tickets"]["post"]["tags"] == ["tickets"]
    assert client.get("/docs").status_code == 200
