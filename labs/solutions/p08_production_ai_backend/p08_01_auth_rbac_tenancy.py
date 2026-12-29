"""P08.01: JWT, OAuth2 password flow, RBAC and tenant isolation (reference solution)

Concept: authentication establishes who is calling; authorisation decides what they may do. A
JWT is signed, not encrypted: anyone can read it, only the key holder can create it. OAuth2
defines how clients obtain tokens; the password flow shown here is for learning, and new
systems should use the authorization code flow with PKCE through an identity provider.

Java/Spring comparison: Spring Security filter chain, `JwtDecoder`, `@PreAuthorize`. Here the
chain is explicit dependencies.

Common mistakes: accepting any algorithm; not requiring `exp`; comparing hashes with `==`;
taking the tenant id from the request; checking the role but not the object's owner.

Production note: keys live in a secret manager and rotate; prefer asymmetric signing across
services, add `iss` and `aud`, and rate-limit the login endpoint.

Complexity: O(1) per request; scrypt is deliberately slow.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_01_auth_rbac_tenancy.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p08_production_ai_backend.p08_01_auth_rbac_tenancy
"""

import hashlib
import hmac
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from itertools import count
from typing import Annotated, Any

import jwt
from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, ConfigDict, Field

ALGORITHM = "HS256"
SCRYPT = {"n": 2**14, "r": 8, "p": 1}


@dataclass(frozen=True)
class Principal:
    """The authenticated caller."""

    username: str
    tenant_id: str
    roles: frozenset[str]


@dataclass(frozen=True)
class UserRecord:
    principal: Principal
    salt: bytes
    password_hash: bytes


class AuthError(Exception):
    """The token cannot be trusted."""


class DocumentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=100)


def hash_password(password: str, salt: bytes) -> bytes:
    """Derive the stored hash of a password."""
    return hashlib.scrypt(password.encode(), salt=salt, **SCRYPT)


def verify_password(password: str, salt: bytes, expected: bytes) -> bool:
    """Check a password without leaking information through timing."""
    return hmac.compare_digest(hash_password(password, salt), expected)


def create_access_token(
    principal: Principal,
    secret: str,
    *,
    now: datetime | None = None,
    ttl: timedelta = timedelta(minutes=15),
) -> str:
    """Sign a token for `principal` that expires `ttl` after `now` (default: current UTC time)."""
    issued = now or datetime.now(UTC)
    claims = {
        "sub": principal.username,
        "tenant": principal.tenant_id,
        "roles": sorted(principal.roles),
        "iat": issued,
        "exp": issued + ttl,
    }
    return jwt.encode(claims, secret, algorithm=ALGORITHM)


def decode_access_token(token: str, secret: str) -> Principal:
    """Verify signature and expiry and return the principal.

    Raises:
        AuthError: for any invalid, expired or incomplete token.
    """
    try:
        claims = jwt.decode(
            token,
            secret,
            algorithms=[ALGORITHM],
            options={"require": ["sub", "tenant", "roles", "exp"]},
        )
    except jwt.InvalidTokenError as error:
        raise AuthError("invalid token") from error
    return Principal(claims["sub"], claims["tenant"], frozenset(claims["roles"]))


def _unauthorized() -> HTTPException:
    """The 401 response described in the header (provided)."""
    return HTTPException(
        status.HTTP_401_UNAUTHORIZED,
        "not authenticated",
        headers={"WWW-Authenticate": "Bearer"},
    )


def create_app(
    users: dict[str, UserRecord], secret: str, documents: dict[int, dict[str, Any]]
) -> FastAPI:
    """Create the API. `documents` maps id -> {"id", "tenant_id", "title"}."""
    app = FastAPI()
    oauth2 = OAuth2PasswordBearer(tokenUrl="token")
    ids = count(max(documents, default=0) + 1)

    def current_principal(token: Annotated[str, Depends(oauth2)]) -> Principal:
        """Turn the bearer token into a Principal or answer 401."""
        try:
            return decode_access_token(token, secret)
        except AuthError:
            raise _unauthorized() from None

    Caller = Annotated[Principal, Depends(current_principal)]

    def require_role(role: str) -> Callable[[Principal], Principal]:
        """Build a dependency that answers 403 unless the caller has `role`."""

        def check(principal: Caller) -> Principal:
            if role not in principal.roles:
                raise HTTPException(status.HTTP_403_FORBIDDEN, "insufficient role")
            return principal

        return check

    def owned_document(document_id: int, principal: Principal) -> dict[str, Any]:
        """Return the caller's tenant's document or raise 404."""
        document = documents.get(document_id)
        if document is None or document["tenant_id"] != principal.tenant_id:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "document not found")
        return document

    @app.post("/token")
    def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]) -> dict[str, str]:
        record = users.get(form.username)
        if record is None or not verify_password(form.password, record.salt, record.password_hash):
            raise _unauthorized()
        token = create_access_token(record.principal, secret)
        return {"access_token": token, "token_type": "bearer"}

    @app.get("/documents/{document_id}")
    def read_document(document_id: int, principal: Caller) -> dict[str, Any]:
        return owned_document(document_id, principal)

    @app.post("/documents", status_code=status.HTTP_201_CREATED)
    def create_document(data: DocumentCreate, principal: Caller) -> dict[str, Any]:
        document_id = next(ids)
        documents[document_id] = {
            "id": document_id,
            "tenant_id": principal.tenant_id,
            "title": data.title,
        }
        return documents[document_id]

    @app.delete("/documents/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_document(
        document_id: int, principal: Annotated[Principal, Depends(require_role("admin"))]
    ) -> Response:
        owned_document(document_id, principal)
        del documents[document_id]
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return app


if __name__ == "__main__":
    import secrets

    key = secrets.token_hex(32)
    print(decode_access_token(create_access_token(Principal("ada", "t1", frozenset()), key), key))
