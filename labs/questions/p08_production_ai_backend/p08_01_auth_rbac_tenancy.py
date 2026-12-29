"""P08.01: JWT, OAuth2 password flow, RBAC and tenant isolation

Difficulty: Advanced   Estimated time: 30 minutes
Concepts: password hashing, JWT claims, OAuth2PasswordBearer, roles, tenant scoping, validation

Level 1 (syntax):   hash_password, verify_password
Level 2 (concept):  create_access_token, decode_access_token
Level 3 (backend):  the authentication dependency, role check and document endpoints

Password hashing: hashlib.scrypt with n=2**14, r=8, p=1 (constants provided).
Tokens: HS256 with claims sub, tenant, roles (sorted list), iat, exp.

    POST   /token           form fields username, password -> {"access_token", "token_type"}; 401
    GET    /documents/{id}  any authenticated user of the owning tenant
    POST   /documents       201; the tenant comes from the token, never from the body
    DELETE /documents/{id}  204; requires role "admin" (403 otherwise)

401 responses carry the header "WWW-Authenticate: Bearer". A document of another tenant is
reported exactly like a missing one (404).

No secret is stored in the repository: callers pass one in.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_01_auth_rbac_tenancy.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p08_production_ai_backend.p08_01_auth_rbac_tenancy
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
    # TODO: hashlib.scrypt with the SCRYPT parameters
    raise NotImplementedError("P08.01 hash_password: not implemented yet")


def verify_password(password: str, salt: bytes, expected: bytes) -> bool:
    """Check a password without leaking information through timing."""
    # TODO: hash again and use a constant-time comparison
    raise NotImplementedError("P08.01 verify_password: not implemented yet")


def create_access_token(
    principal: Principal,
    secret: str,
    *,
    now: datetime | None = None,
    ttl: timedelta = timedelta(minutes=15),
) -> str:
    """Sign a token for `principal` that expires `ttl` after `now` (default: current UTC time)."""
    # TODO: build the claims dict and call jwt.encode
    raise NotImplementedError("P08.01 create_access_token: not implemented yet")


def decode_access_token(token: str, secret: str) -> Principal:
    """Verify signature and expiry and return the principal.

    Raises:
        AuthError: for any invalid, expired or incomplete token.
    """
    # TODO: restrict the algorithms, require the claims, translate jwt.InvalidTokenError
    raise NotImplementedError("P08.01 decode_access_token: not implemented yet")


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
        # TODO: decode and translate AuthError
        raise NotImplementedError("P08.01 current_principal: not implemented yet")

    Caller = Annotated[Principal, Depends(current_principal)]

    def require_role(role: str) -> Callable[[Principal], Principal]:
        """Build a dependency that answers 403 unless the caller has `role`."""
        # TODO: return an inner dependency that checks the roles
        raise NotImplementedError("P08.01 require_role: not implemented yet")

    def owned_document(document_id: int, principal: Principal) -> dict[str, Any]:
        """Return the caller's tenant's document or raise 404."""
        # TODO: missing and foreign documents must be indistinguishable
        raise NotImplementedError("P08.01 owned_document: not implemented yet")

    @app.post("/token")
    def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]) -> dict[str, str]:
        # TODO: verify the credentials; give the same error for unknown user and wrong password
        raise NotImplementedError("P08.01 login: not implemented yet")

    @app.get("/documents/{document_id}")
    def read_document(document_id: int, principal: Caller) -> dict[str, Any]:
        # TODO: use owned_document
        raise NotImplementedError("P08.01 read_document: not implemented yet")

    @app.post("/documents", status_code=status.HTTP_201_CREATED)
    def create_document(data: DocumentCreate, principal: Caller) -> dict[str, Any]:
        # TODO: store it under the caller's tenant
        raise NotImplementedError("P08.01 create_document: not implemented yet")

    @app.delete("/documents/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_document(
        document_id: int, principal: Annotated[Principal, Depends(require_role("admin"))]
    ) -> Response:
        # TODO: role is checked by the dependency; ownership is still your job
        raise NotImplementedError("P08.01 delete_document: not implemented yet")

    return app


if __name__ == "__main__":
    import secrets

    key = secrets.token_hex(32)
    print(decode_access_token(create_access_token(Principal("ada", "t1", frozenset()), key), key))
