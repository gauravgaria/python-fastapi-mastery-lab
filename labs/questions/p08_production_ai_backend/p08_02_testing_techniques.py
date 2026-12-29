"""P08.02: Fixtures, parametrization, mocks, clients and overrides

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: create_autospec, AsyncMock, dependency_overrides, TestClient, AsyncClient, parametrize

The application under test is provided. You write the testing tools.

Level 1 (syntax):   quote_cases (data for a parametrized test)
Level 2 (concept):  make_fake_gateway, overridden_dependencies, get_async
Level 3 (backend):  client_with_gateway (the body of a yield-style fixture)

Afterwards, open the test file to see how fixtures and parametrize use these pieces.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_02_testing_techniques.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p08_production_ai_backend.p08_02_testing_techniques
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
    # TODO: think in equivalence classes and boundaries
    raise NotImplementedError("P08.02 quote_cases: not implemented yet")


def make_fake_gateway(rates: dict[str, float]) -> Any:
    """Return an autospecced mock of RateGateway.

    `await fake.rate(code)` returns rates[code] and raises KeyError for unknown codes. Using an
    attribute that RateGateway does not have must raise AttributeError.
    """
    # TODO: create_autospec with instance=True; set a side_effect
    raise NotImplementedError("P08.02 make_fake_gateway: not implemented yet")


@contextmanager
def overridden_dependencies(
    app: FastAPI, overrides: dict[Callable[..., Any], Callable[..., Any]]
) -> Iterator[None]:
    """Apply dependency overrides for the duration of the block, then restore the previous ones,
    even if the block fails.
    """
    # TODO: copy the current mapping, update, restore in finally
    raise NotImplementedError("P08.02 overridden_dependencies: not implemented yet")


@contextmanager
def client_with_gateway(app: FastAPI, gateway: RateGateway) -> Iterator[TestClient]:
    """Yield a TestClient whose app uses `gateway`; clean up afterwards."""
    # TODO: combine overridden_dependencies with TestClient
    raise NotImplementedError("P08.02 client_with_gateway: not implemented yet")


async def get_async(app: FastAPI, path: str, params: dict[str, str]) -> httpx.Response:
    """Call the app in-process with httpx.AsyncClient and return the response."""
    # TODO: AsyncClient accepts an ASGITransport and needs a base_url
    raise NotImplementedError("P08.02 get_async: not implemented yet")


if __name__ == "__main__":
    with client_with_gateway(create_app(), make_fake_gateway({"EUR": 0.5})) as client:
        print(client.get("/quote", params={"amount": 10, "currency": "EUR"}).json())
