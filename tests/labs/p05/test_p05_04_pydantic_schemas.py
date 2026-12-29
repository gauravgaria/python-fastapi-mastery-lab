from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

VALID = {"username": "ada_1", "email": " Ada@Example.COM ", "password": "s3cure-pass", "age": 36}


def test_valid_user_is_normalised(impl):
    user = impl.UserCreate.model_validate(VALID)
    assert user.email == "ada@example.com"
    assert user.tags == []
    assert "s3cure-pass" not in repr(user)


@pytest.mark.parametrize(
    "override",
    [
        {"username": "ab"},
        {"username": "x" * 21},
        {"username": "Ada!"},
        {"email": "no-at-sign"},
        {"email": "a@@b"},
        {"email": "@b"},
        {"password": "short"},
        {"password": "xxADA_1xxx"},
        {"age": 12},
        {"admin": True},
    ],
)
def test_invalid_user(impl, override):
    with pytest.raises(ValidationError):
        impl.UserCreate.model_validate(VALID | override)


def test_to_response_reads_attributes_and_drops_extras(impl):
    record = SimpleNamespace(username="ada", email="a@x.io", age=36, tags=["x"], password="secret")
    assert impl.to_response(record).model_dump() == {
        "username": "ada",
        "email": "a@x.io",
        "age": 36,
        "tags": ["x"],
    }


def test_validation_messages(impl):
    assert impl.validation_messages(VALID) == []
    messages = impl.validation_messages(VALID | {"age": 1, "email": "bad"})
    assert sorted(message.split(":")[0] for message in messages) == ["age", "email"]
    [model_level] = impl.validation_messages(VALID | {"password": "ada_1-password"})
    assert model_level.startswith("body: ")


def test_endpoint(impl):
    client = TestClient(impl.create_app())
    response = client.post("/users", json=VALID)
    assert response.status_code == 201
    assert response.json() == {
        "username": "ada_1",
        "email": "ada@example.com",
        "age": 36,
        "tags": [],
    }
    assert client.post("/users", json=VALID | {"age": "x"}).status_code == 422
