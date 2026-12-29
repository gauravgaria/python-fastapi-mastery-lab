"""P05.01: WSGI, ASGI, Uvicorn, Starlette and FastAPI

Difficulty: Intermediate   Estimated time: 15 minutes
Concepts: WSGI callable, ASGI scope/receive/send, Starlette, FastAPI, uvicorn.Config

Level 1 (syntax):   wsgi_app
Level 2 (concept):  asgi_app
Level 3 (backend):  create_starlette_app, create_fastapi_app, server_config

Write the first two without any framework. No server is started by the tests.
Edge cases: unknown paths and methods; an ASGI scope that is not HTTP.

Run the tests:
    uv run pytest tests/labs/p05/test_p05_01_asgi_and_wsgi.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p05_fastapi_pydantic.p05_01_asgi_and_wsgi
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
    # TODO: read REQUEST_METHOD and PATH_INFO, call start_response, return an iterable of bytes
    raise NotImplementedError("P05.01 wsgi_app: not implemented yet")


async def asgi_app(scope: dict[str, Any], receive: Receive, send: Send) -> None:
    """A raw ASGI application.

    GET /hello answers 200 with body b"hello from ASGI"; other HTTP requests answer 404 with
    b"not found". Both send a content-type of TEXT_PLAIN.

    Raises:
        ValueError: if scope["type"] is not "http".
    """
    # TODO: send two messages: http.response.start, then http.response.body
    raise NotImplementedError("P05.01 asgi_app: not implemented yet")


def create_starlette_app() -> Starlette:
    """Return a Starlette app where GET /ping answers {"framework": "starlette"}."""
    # TODO: define an async endpoint taking a Request and register it with Route
    raise NotImplementedError("P05.01 create_starlette_app: not implemented yet")


def create_fastapi_app() -> FastAPI:
    """Return a FastAPI app where GET /ping answers {"framework": "fastapi"}."""
    # TODO: create the app and decorate one function
    raise NotImplementedError("P05.01 create_fastapi_app: not implemented yet")


def server_config(app: FastAPI) -> uvicorn.Config:
    """Return a Uvicorn configuration serving `app` on 127.0.0.1:8000 with log level "info"."""
    # TODO: build a uvicorn.Config; do not start a server
    raise NotImplementedError("P05.01 server_config: not implemented yet")


if __name__ == "__main__":
    # To serve for real: uvicorn.Server(server_config(create_fastapi_app())).run()
    from fastapi.testclient import TestClient

    print(TestClient(create_fastapi_app()).get("/ping").json())
