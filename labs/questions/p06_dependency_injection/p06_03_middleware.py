"""P06.03: Middleware order and correlation ids

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: BaseHTTPMiddleware, call_next, registration order, contextvars, request headers

Level 1 (syntax):   resolve_correlation_id
Level 2 (concept):  TraceMiddleware, CorrelationIdMiddleware
Level 3 (backend):  register the middleware so a request passes through, in order:
                    CorrelationIdMiddleware -> trace "outer" -> trace "inner" -> handler

A correlation id from the client is accepted when it is 1 to 64 ASCII letters, digits or "-".

Run the tests:
    uv run pytest tests/labs/p06/test_p06_03_middleware.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p06_dependency_injection.p06_03_middleware
"""

import re
from contextvars import ContextVar
from uuid import uuid4

from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.responses import Response
from starlette.types import ASGIApp

HEADER = "X-Correlation-ID"
correlation_id_var: ContextVar[str] = ContextVar("correlation_id", default="-")


def resolve_correlation_id(supplied: str | None) -> str:
    """Return `supplied` if acceptable, otherwise a new random id (32 hex characters)."""
    # TODO: validate with a full match; uuid4 provides random ids
    raise NotImplementedError("P06.03 resolve_correlation_id: not implemented yet")


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    """Make the id available in `correlation_id_var` and echo it in the response header."""

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # TODO: set the context variable, call onward, add the header, reset the variable
        raise NotImplementedError("P06.03 dispatch: not implemented yet")


class TraceMiddleware(BaseHTTPMiddleware):
    """Append "before:<name>" and "after:<name>" to `events` around the rest of the stack."""

    def __init__(self, app: ASGIApp, name: str, events: list[str]) -> None:
        super().__init__(app)
        self.name = name
        self.events = events

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # TODO: record, await call_next, record
        raise NotImplementedError("P06.03 dispatch: not implemented yet")


def create_app(events: list[str]) -> FastAPI:
    app = FastAPI()

    @app.get("/echo")
    def echo() -> dict[str, str]:
        events.append("handler")
        return {"correlation_id": correlation_id_var.get()}

    # TODO: add the three middleware; think about which one must be added last
    raise NotImplementedError("P06.03 create_app: not implemented yet")

    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    log: list[str] = []
    print(TestClient(create_app(log)).get("/echo").json(), log)
