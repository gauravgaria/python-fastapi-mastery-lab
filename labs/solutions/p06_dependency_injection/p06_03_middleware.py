"""P06.03: Middleware order and correlation ids (reference solution)

Concept: middleware wraps the application like layers of an onion. Each calls `call_next` to
continue inward and then sees the response on the way out. The middleware added last with
`add_middleware` is the outermost. A ContextVar carries per-request data without passing it
through every function, and is isolated between concurrent tasks.

Java/Spring comparison: servlet filters or `HandlerInterceptor`, with the MDC for correlation
ids.

Common mistakes: assuming registration order is execution order; trusting client-supplied ids
in logs without validating them; using a global variable instead of a ContextVar.

Production note: BaseHTTPMiddleware has overhead and limitations with context changes made by
the handler; pure ASGI middleware suits hot paths and streaming.

Complexity: O(number of middleware) per request.

Run the tests:
    uv run pytest tests/labs/p06/test_p06_03_middleware.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p06_dependency_injection.p06_03_middleware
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
    if supplied and re.fullmatch(r"[A-Za-z0-9-]{1,64}", supplied):
        return supplied
    return uuid4().hex


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    """Make the id available in `correlation_id_var` and echo it in the response header."""

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        correlation_id = resolve_correlation_id(request.headers.get(HEADER))
        token = correlation_id_var.set(correlation_id)
        try:
            response = await call_next(request)
        finally:
            correlation_id_var.reset(token)
        response.headers[HEADER] = correlation_id
        return response


class TraceMiddleware(BaseHTTPMiddleware):
    """Append "before:<name>" and "after:<name>" to `events` around the rest of the stack."""

    def __init__(self, app: ASGIApp, name: str, events: list[str]) -> None:
        super().__init__(app)
        self.name = name
        self.events = events

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        self.events.append(f"before:{self.name}")
        response = await call_next(request)
        self.events.append(f"after:{self.name}")
        return response


def create_app(events: list[str]) -> FastAPI:
    app = FastAPI()

    @app.get("/echo")
    def echo() -> dict[str, str]:
        events.append("handler")
        return {"correlation_id": correlation_id_var.get()}

    app.add_middleware(TraceMiddleware, name="inner", events=events)
    app.add_middleware(TraceMiddleware, name="outer", events=events)
    app.add_middleware(CorrelationIdMiddleware)
    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    log: list[str] = []
    print(TestClient(create_app(log)).get("/echo").json(), log)
