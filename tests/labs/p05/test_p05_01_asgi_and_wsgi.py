import asyncio
from wsgiref.util import setup_testing_defaults

import pytest
from fastapi.testclient import TestClient


def call_wsgi(app, method, path):
    environ = {"REQUEST_METHOD": method, "PATH_INFO": path}
    setup_testing_defaults(environ)
    seen = {}

    def start_response(status, headers):
        seen.update(status=status, headers=dict(headers))

    body = b"".join(app(environ, start_response))
    return seen["status"], seen["headers"]["content-type"], body


@pytest.mark.parametrize(
    ("method", "path", "status", "body"),
    [
        ("GET", "/", "200 OK", b"hello from WSGI"),
        ("GET", "/nope", "404 Not Found", b"not found"),
        ("POST", "/", "404 Not Found", b"not found"),
    ],
)
def test_wsgi_app(impl, method, path, status, body):
    assert call_wsgi(impl.wsgi_app, method, path) == (status, "text/plain; charset=utf-8", body)


def test_asgi_app_messages(impl):
    sent = []

    async def receive():
        return {"type": "http.request", "body": b""}

    async def send(message):
        sent.append(message)

    scope = {"type": "http", "method": "GET", "path": "/hello", "headers": []}
    asyncio.run(impl.asgi_app(scope, receive, send))
    assert [message["type"] for message in sent] == ["http.response.start", "http.response.body"]
    assert sent[0]["status"] == 200
    assert sent[1]["body"] == b"hello from ASGI"


def test_asgi_app_over_test_client(impl):
    client = TestClient(impl.asgi_app)
    assert client.get("/hello").text == "hello from ASGI"
    assert client.post("/hello").status_code == 404


def test_asgi_app_rejects_other_scopes(impl):
    with pytest.raises(ValueError):
        asyncio.run(impl.asgi_app({"type": "websocket"}, None, None))


@pytest.mark.parametrize("framework", ["starlette", "fastapi"])
def test_framework_apps(impl, framework):
    app = getattr(impl, f"create_{framework}_app")()
    assert TestClient(app).get("/ping").json() == {"framework": framework}


def test_server_config(impl):
    app = object()
    config = impl.server_config(app)
    assert (config.app, config.host, config.port, config.log_level) == (
        app,
        "127.0.0.1",
        8000,
        "info",
    )
