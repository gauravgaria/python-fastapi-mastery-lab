import asyncio

import pytest
from fastapi.testclient import TestClient


class StubGateway:
    async def rate(self, currency):
        return {"EUR": 0.5}[currency]


@pytest.fixture
def app(impl):
    return impl.create_app()


def test_quote_cases_cover_and_match_the_behaviour(impl, app):
    cases = impl.quote_cases()
    assert len(cases) >= 4
    assert {200, 404, 422} <= {status for _, status, _ in cases}
    assert any(float(params["amount"]) == 0 for params, _, _ in cases)
    app.dependency_overrides[impl.get_gateway] = StubGateway
    client = TestClient(app)
    for params, status, total in cases:
        response = client.get("/quote", params=params)
        assert response.status_code == status, params
        if status == 200:
            assert response.json() == {"total": total}, params


def test_fake_gateway_is_specced_and_awaitable(impl):
    fake = impl.make_fake_gateway({"EUR": 2.0})
    assert asyncio.run(fake.rate("EUR")) == 2.0
    fake.rate.assert_awaited_once_with("EUR")
    with pytest.raises(KeyError):
        asyncio.run(fake.rate("XXX"))
    with pytest.raises(AttributeError):
        _ = fake.refund


def test_overrides_are_restored_even_after_errors(impl, app):
    def original():
        return "original"

    app.dependency_overrides[original] = original
    with (
        pytest.raises(ZeroDivisionError),
        impl.overridden_dependencies(app, {impl.get_gateway: StubGateway}),
    ):
        assert impl.get_gateway in app.dependency_overrides
        _ = 1 / 0
    assert app.dependency_overrides == {original: original}


def test_client_with_gateway(impl, app):
    with impl.client_with_gateway(app, StubGateway()) as client:
        assert client.get("/quote?amount=4&currency=EUR").json() == {"total": 2.0}
    assert app.dependency_overrides == {}


def test_get_async(impl, app):
    app.dependency_overrides[impl.get_gateway] = StubGateway
    response = asyncio.run(impl.get_async(app, "/quote", {"amount": "8", "currency": "EUR"}))
    assert (response.status_code, response.json()) == (200, {"total": 4.0})
