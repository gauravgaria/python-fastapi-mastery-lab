import hashlib
import secrets
from datetime import UTC, datetime, timedelta

import jwt
import pytest
from fastapi.testclient import TestClient

PASSWORD = "lab-only-password"


@pytest.fixture
def secret():
    return secrets.token_hex(32)


@pytest.fixture
def users(impl):
    def record(name, tenant, roles):
        salt = secrets.token_bytes(16)
        password_hash = hashlib.scrypt(PASSWORD.encode(), salt=salt, n=2**14, r=8, p=1)
        principal = impl.Principal(name, tenant, frozenset(roles))
        return impl.UserRecord(principal, salt, password_hash)

    return {
        "admin": record("admin", "acme", ["admin"]),
        "viewer": record("viewer", "acme", []),
        "outsider": record("outsider", "globex", ["admin"]),
    }


@pytest.fixture
def client(impl, users, secret):
    documents = {1: {"id": 1, "tenant_id": "acme", "title": "Plan"}}
    return TestClient(impl.create_app(users, secret, documents))


def auth(client, username):
    response = client.post("/token", data={"username": username, "password": PASSWORD})
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_password_hashing(impl):
    salt = b"0123456789abcdef"
    stored = impl.hash_password("pw", salt)
    assert stored == hashlib.scrypt(b"pw", salt=salt, n=2**14, r=8, p=1)
    assert impl.verify_password("pw", salt, stored) is True
    assert impl.verify_password("PW", salt, stored) is False


def test_token_round_trip(impl, secret):
    principal = impl.Principal("ada", "acme", frozenset({"b", "a"}))
    token = impl.create_access_token(principal, secret)
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    assert (claims["sub"], claims["tenant"], claims["roles"]) == ("ada", "acme", ["a", "b"])
    assert claims["exp"] - claims["iat"] == 900
    assert impl.decode_access_token(token, secret) == principal


def test_untrusted_tokens_are_rejected(impl, secret):
    principal = impl.Principal("ada", "acme", frozenset())
    past = datetime.now(UTC) - timedelta(hours=1)
    claims = {"sub": "ada", "tenant": "acme", "roles": []}
    bad_tokens = [
        impl.create_access_token(principal, secret, now=past),
        impl.create_access_token(principal, secrets.token_hex(32)),
        jwt.encode(claims | {"exp": datetime.now(UTC) + timedelta(hours=1)}, "", algorithm="none"),
        jwt.encode(claims, secret, algorithm="HS256"),  # no expiry
        "not-a-token",
    ]
    for token in bad_tokens:
        with pytest.raises(impl.AuthError):
            impl.decode_access_token(token, secret)


@pytest.mark.parametrize(
    ("username", "password"), [("admin", "wrong"), ("nobody", PASSWORD)], ids=["pw", "user"]
)
def test_bad_credentials(client, username, password):
    response = client.post("/token", data={"username": username, "password": password})
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


@pytest.mark.parametrize("headers", [{}, {"Authorization": "Bearer junk"}])
def test_authentication_required(client, headers):
    response = client.get("/documents/1", headers=headers)
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_tenant_isolation(client):
    assert client.get("/documents/1", headers=auth(client, "viewer")).status_code == 200
    outsider = auth(client, "outsider")
    foreign = client.get("/documents/1", headers=outsider)
    missing = client.get("/documents/99", headers=outsider)
    assert foreign.status_code == missing.status_code == 404
    assert foreign.json() == missing.json()
    assert client.delete("/documents/1", headers=outsider).status_code == 404


def test_create_uses_the_callers_tenant(client):
    viewer = auth(client, "viewer")
    created = client.post("/documents", json={"title": "New"}, headers=viewer)
    assert created.status_code == 201
    assert created.json() == {"id": 2, "tenant_id": "acme", "title": "New"}
    for body in ({"title": ""}, {"title": "x", "tenant_id": "globex"}):
        assert client.post("/documents", json=body, headers=viewer).status_code == 422


def test_delete_requires_admin(client):
    assert client.delete("/documents/1", headers=auth(client, "viewer")).status_code == 403
    assert client.delete("/documents/1", headers=auth(client, "admin")).status_code == 204
    assert client.get("/documents/1", headers=auth(client, "admin")).status_code == 404
