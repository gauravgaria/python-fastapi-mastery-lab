import threading
from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi.testclient import TestClient

BODY = {"amount_cents": 500, "currency": "EUR"}


@pytest.fixture
def charges():
    return []


@pytest.fixture
def client(impl, charges):
    return TestClient(impl.create_app(impl.IdempotencyStore(), charges))


def pay(client, key="k1", body=BODY):
    return client.post("/payments", json=body, headers={"Idempotency-Key": key})


def test_fingerprint_ignores_key_order(impl):
    assert impl.fingerprint({"a": 1, "b": 2}) == impl.fingerprint({"b": 2, "a": 1})
    assert impl.fingerprint({"a": 1}) != impl.fingerprint({"a": 2})
    assert len(impl.fingerprint({})) == 64


def test_first_and_replayed_request(client, charges):
    first, second = pay(client), pay(client)
    assert first.status_code == second.status_code == 201
    assert first.json() == second.json() == {"id": 1, **BODY}
    assert first.headers["Location"] == "/payments/1"
    assert first.headers["Idempotent-Replayed"] == "false"
    assert second.headers["Idempotent-Replayed"] == "true"
    assert len(charges) == 1
    assert client.get("/payments/1").json() == first.json()


def test_reused_key_with_different_body(client, charges):
    pay(client)
    assert pay(client, body={**BODY, "amount_cents": 900}).status_code == 422
    assert len(charges) == 1


@pytest.mark.parametrize("headers", [{}, {"Idempotency-Key": "   "}])
def test_key_is_required(client, charges, headers):
    assert client.post("/payments", json=BODY, headers=headers).status_code == 400
    assert charges == []


def test_unknown_payment(client):
    assert client.get("/payments/9").status_code == 404


def test_failures_are_not_cached(impl):
    store = impl.IdempotencyStore()

    def decline():
        raise RuntimeError("card declined")

    with pytest.raises(RuntimeError, match="card declined"):
        store.execute("k", "f", decline)
    assert store.execute("k", "f", lambda: "ok") == ("ok", False)


def test_concurrent_duplicates_execute_once(impl):
    store = impl.IdempotencyStore()
    calls = []
    start = threading.Barrier(8, timeout=5)

    def request(_):
        start.wait()
        return store.execute("k", "f", lambda: calls.append(1) or "ok")

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(request, range(8)))
    assert len(calls) == 1
    assert sorted(results) == [("ok", False)] + [("ok", True)] * 7
