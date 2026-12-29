import logging

import pytest
from fastapi.testclient import TestClient

LOGGER = logging.getLogger("lab.p06")


@pytest.fixture
def client(impl):
    app = impl.create_app(impl.Settings(max_item_id=10), LOGGER)
    return TestClient(app, raise_server_exceptions=False)


def test_settings_defaults_and_values(impl):
    assert impl.Settings.from_env({}) == impl.Settings("lab", "INFO", 1000)
    env = {"APP_NAME": "api", "LOG_LEVEL": "debug", "MAX_ITEM_ID": "5"}
    assert impl.Settings.from_env(env) == impl.Settings("api", "DEBUG", 5)


@pytest.mark.parametrize(
    "env", [{"LOG_LEVEL": "LOUD"}, {"MAX_ITEM_ID": "0"}, {"MAX_ITEM_ID": "ten"}]
)
def test_settings_fail_fast(impl, env):
    with pytest.raises(ValueError):
        impl.Settings.from_env(env)


def test_success(client):
    assert client.get("/items/10").json() == {"id": 10}


def test_domain_error(client):
    response = client.get("/items/11")
    assert response.status_code == 404
    assert response.json() == {
        "error": {"code": "item_not_found", "message": "item 11 does not exist"}
    }


def test_validation_error(client):
    response = client.get("/items/abc")
    assert response.status_code == 422
    assert response.json() == {
        "error": {"code": "validation_error", "message": "request validation failed"}
    }


def test_unexpected_error_is_logged_not_leaked(client, caplog):
    response = client.get("/boom")
    assert response.status_code == 500
    assert response.json() == {
        "error": {"code": "internal_error", "message": "internal server error"}
    }
    [record] = [record for record in caplog.records if record.name == "lab.p06"]
    assert record.levelno == logging.ERROR
    assert "must not leak" in str(record.exc_info[1])
