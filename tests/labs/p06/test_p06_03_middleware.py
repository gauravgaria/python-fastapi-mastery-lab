import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize("supplied", [None, "", "a b", "x" * 65, "bad\nid", "é"])
def test_resolve_generates_for_unacceptable_values(impl, supplied):
    generated = impl.resolve_correlation_id(supplied)
    assert generated != supplied
    assert len(generated) == 32 and int(generated, 16) >= 0


def test_resolve_keeps_valid_values(impl):
    assert impl.resolve_correlation_id("req-42") == "req-42"


def test_request_order_and_header(impl):
    events = []
    client = TestClient(impl.create_app(events))
    response = client.get("/echo", headers={"X-Correlation-ID": "abc-1"})
    assert response.json() == {"correlation_id": "abc-1"}
    assert response.headers["X-Correlation-ID"] == "abc-1"
    assert events == ["before:outer", "before:inner", "handler", "after:inner", "after:outer"]


def test_each_request_gets_its_own_id(impl):
    client = TestClient(impl.create_app([]))
    first, second = client.get("/echo"), client.get("/echo")
    assert first.json()["correlation_id"] != second.json()["correlation_id"]
    assert first.headers["X-Correlation-ID"] == first.json()["correlation_id"]
    assert impl.correlation_id_var.get() == "-"


def test_correlation_middleware_is_outermost(impl):
    app = impl.create_app([])
    assert app.user_middleware[0].cls is impl.CorrelationIdMiddleware
