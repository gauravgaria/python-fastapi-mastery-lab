"""P08.02: Fixtures, parametrization, mocks, clients and overrides (reference solution)

Concept: a fixture provides setup and teardown to tests that ask for it by name;
`parametrize` runs one test body over many cases; an autospecced mock fails when used in a way
the real interface does not allow; dependency overrides replace a provider without patching.

A typical fixture built from these tools:

    @pytest.fixture
    def client():
        with client_with_gateway(create_app(), make_fake_gateway({"EUR": 0.9})) as client:
            yield client

Java/Spring comparison: `@BeforeEach`, `@ParameterizedTest`, Mockito, `@MockitoBean`,
MockMvc / WebTestClient.

Common mistakes: overrides left in place for the next test; plain `Mock` accepting calls that
do not exist; mocking the code under test instead of its collaborators.

Production note: keep a few tests against real infrastructure as well; mocks only prove your
assumptions.

Complexity: not applicable.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_02_testing_techniques.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p08_production_ai_backend.p08_02_testing_techniques
"""

from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import Annotated, Any, Protocol
from unittest.mock import create_autospec

import httpx
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.testclient import TestClient


class RateGateway(Protocol):
    async def rate(self, currency: str) -> float: ...


def get_gateway() -> RateGateway:
    raise RuntimeError("there is no real gateway in this lab; override the dependency")


def create_app() -> FastAPI:
    """The application under test (provided)."""
    app = FastAPI()

    @app.get("/quote")
    async def quote(
        amount: Annotated[float, Query(ge=0)],
        currency: str,
        gateway: Annotated[RateGateway, Depends(get_gateway)],
    ) -> dict[str, float]:
        try:
            rate = await gateway.rate(currency)
        except KeyError:
            raise HTTPException(404, "unknown currency") from None
        return {"total": round(amount * rate, 2)}

    return app


def quote_cases() -> list[tuple[dict[str, str], int, float | None]]:
    """Return at least four `(query_params, expected_status, expected_total)` cases.

    The fake in use knows only "EUR" at rate 0.5. Cover a normal quote, a zero amount, an
    unknown currency (404) and a negative amount (422). `expected_total` is None for errors.
    """
    return [
        ({"amount": "10", "currency": "EUR"}, 200, 5.0),
        ({"amount": "0", "currency": "EUR"}, 200, 0.0),
        ({"amount": "10", "currency": "XXX"}, 404, None),
        ({"amount": "-1", "currency": "EUR"}, 422, None),
    ]


def make_fake_gateway(rates: dict[str, float]) -> Any:
    """Return an autospecced mock of RateGateway.

    `await fake.rate(code)` returns rates[code] and raises KeyError for unknown codes. Using an
    attribute that RateGateway does not have must raise AttributeError.
    """
    fake = create_autospec(RateGateway, instance=True)
    fake.rate.side_effect = rates.__getitem__  # autospec already made `rate` awaitable
    return fake


@contextmanager
def overridden_dependencies(
    app: FastAPI, overrides: dict[Callable[..., Any], Callable[..., Any]]
) -> Iterator[None]:
    """Apply dependency overrides for the duration of the block, then restore the previous ones,
    even if the block fails.
    """
    previous = dict(app.dependency_overrides)
    app.dependency_overrides.update(overrides)
    try:
        yield
    finally:
        app.dependency_overrides = previous


@contextmanager
def client_with_gateway(app: FastAPI, gateway: RateGateway) -> Iterator[TestClient]:
    """Yield a TestClient whose app uses `gateway`; clean up afterwards."""
    with overridden_dependencies(app, {get_gateway: lambda: gateway}), TestClient(app) as client:
        yield client


async def get_async(app: FastAPI, path: str, params: dict[str, str]) -> httpx.Response:
    """Call the app in-process with httpx.AsyncClient and return the response."""
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        return await client.get(path, params=params)


if __name__ == "__main__":
    with client_with_gateway(create_app(), make_fake_gateway({"EUR": 0.5})) as client:
        print(client.get("/quote", params={"amount": 10, "currency": "EUR"}).json())
