"""P05.01: WSGI, ASGI, Uvicorn, Starlette and FastAPI (reference solution)

Concept: WSGI is a synchronous callable: one call per request, one worker busy until it
returns. ASGI is an async callable receiving a `scope` plus `receive` and `send` channels, so
one worker can serve many waiting connections and support streaming and WebSockets.

Execution flow: Uvicorn (server, speaks HTTP) -> ASGI -> Starlette (routing, middleware,
requests and responses) -> FastAPI (validation, dependencies, OpenAPI) -> your function.

Java/Spring comparison: WSGI resembles the blocking Servlet model; ASGI resembles Reactor
Netty with WebFlux. Uvicorn plays the role of embedded Tomcat/Netty; FastAPI the role of
Spring MVC annotations plus validation.

Common mistakes: sending the body before `http.response.start`; str instead of bytes; assuming
FastAPI itself listens on a port.

Production note: run Uvicorn behind a proxy, with workers managed as in P08.04.

Complexity: routing here is O(1); frameworks match routes in registration order.

Run the tests:
    uv run pytest tests/labs/p05/test_p05_01_asgi_and_wsgi.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p05_fastapi_pydantic.p05_01_asgi_and_wsgi
"""

from collections.abc import Awaitable, Callable, Iterable
from typing import Any

import uvicorn
from fastapi import FastAPI
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

type Message = dict[str, Any]
type Receive = Callable[[], Awaitable[Message]]
type Send = Callable[[Message], Awaitable[None]]

TEXT_PLAIN = "text/plain; charset=utf-8"


def wsgi_app(
    environ: dict[str, Any], start_response: Callable[[str, list[tuple[str, str]]], Any]
) -> Iterable[bytes]:
    """A WSGI application.

    GET / answers "200 OK" with body b"hello from WSGI"; everything else answers
    "404 Not Found" with body b"not found". Both send a content-type of TEXT_PLAIN.
    """
    if environ["REQUEST_METHOD"] == "GET" and environ["PATH_INFO"] == "/":
        status, body = "200 OK", b"hello from WSGI"
    else:
        status, body = "404 Not Found", b"not found"
    start_response(status, [("content-type", TEXT_PLAIN)])
    return [body]


async def asgi_app(scope: dict[str, Any], receive: Receive, send: Send) -> None:
    """A raw ASGI application.

    GET /hello answers 200 with body b"hello from ASGI"; other HTTP requests answer 404 with
    b"not found". Both send a content-type of TEXT_PLAIN.

    Raises:
        ValueError: if scope["type"] is not "http".
    """
    if scope["type"] != "http":
        raise ValueError(f"unsupported scope type: {scope['type']}")
    if scope["method"] == "GET" and scope["path"] == "/hello":
        status, body = 200, b"hello from ASGI"
    else:
        status, body = 404, b"not found"
    headers = [(b"content-type", TEXT_PLAIN.encode())]  # ASGI headers are bytes pairs
    await send({"type": "http.response.start", "status": status, "headers": headers})
    await send({"type": "http.response.body", "body": body})


def create_starlette_app() -> Starlette:
    """Return a Starlette app where GET /ping answers {"framework": "starlette"}."""

    async def ping(request: Request) -> JSONResponse:
        return JSONResponse({"framework": "starlette"})

    return Starlette(routes=[Route("/ping", ping)])


def create_fastapi_app() -> FastAPI:
    """Return a FastAPI app where GET /ping answers {"framework": "fastapi"}."""
    app = FastAPI()

    @app.get("/ping")
    async def ping() -> dict[str, str]:
        return {"framework": "fastapi"}

    return app


def server_config(app: FastAPI) -> uvicorn.Config:
    """Return a Uvicorn configuration serving `app` on 127.0.0.1:8000 with log level "info"."""
    return uvicorn.Config(app, host="127.0.0.1", port=8000, log_level="info")


if __name__ == "__main__":
    # To serve for real: uvicorn.Server(server_config(create_fastapi_app())).run()
    from fastapi.testclient import TestClient

    print(TestClient(create_fastapi_app()).get("/ping").json())
