"""P05.04: Pydantic v2 schemas, validators and serialization

Difficulty: Intermediate   Estimated time: 25 minutes
Concepts: BaseModel, Field, field_validator, model_validator, SecretStr, from_attributes, 422

Level 1 (syntax):   add the field constraints to UserCreate
Level 2 (concept):  the two validators, UserResponse and to_response
Level 3 (backend):  validation_messages and the POST /users endpoint

UserCreate rules:
    username  3 to 20 characters, lower-case letters, digits and "_" only
    email     surrounding spaces removed, lower-cased, exactly one "@" with text on both sides
    password  SecretStr of at least 8 characters that must not contain the username
    age       integer of at least 13
    tags      list of strings, empty by default
    unknown fields are rejected

UserResponse has exactly: username, email, age, tags.

Run the tests:
    uv run pytest tests/labs/p05/test_p05_04_pydantic_schemas.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p05_fastapi_pydantic.p05_04_pydantic_schemas
"""

from typing import Any, Self

from fastapi import FastAPI, status
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    SecretStr,
    ValidationError,
    field_validator,
    model_validator,
)


class UserCreate(BaseModel):
    """Incoming registration data. See the rules in the file header."""

    model_config = ConfigDict(extra="forbid")

    # TODO: add the constraints listed in the header (Field has min_length, pattern, ge, ...)
    username: str
    email: str
    password: SecretStr
    age: int
    tags: list[str] = Field(default_factory=list)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        """Return the cleaned email or raise ValueError."""
        # TODO: strip, lower-case, check the "@" rule, return the new value
        raise NotImplementedError("P05.04 normalize_email: not implemented yet")

    @model_validator(mode="after")
    def password_must_not_contain_username(self) -> Self:
        """Reject passwords containing the username (case-insensitive)."""
        # TODO: read the secret with get_secret_value(); return self when valid
        raise NotImplementedError("P05.04 password_must_not_contain_username: not implemented yet")


class UserResponse(BaseModel):
    """Outgoing representation, buildable from any object with matching attributes."""

    # TODO: declare the four public fields and allow reading attributes
    pass


def to_response(record: object) -> UserResponse:
    """Convert a stored record (any object with attributes) into a UserResponse."""
    # TODO: use model_validate
    raise NotImplementedError("P05.04 to_response: not implemented yet")


def validation_messages(payload: dict[str, Any]) -> list[str]:
    """Validate `payload` as a UserCreate and describe the problems.

    Returns:
        [] when valid, otherwise one "<field>: <message>" string per error, where <field> is
        the dotted location, or "body" for whole-model errors.
    """
    # TODO: catch ValidationError and walk its errors() list
    raise NotImplementedError("P05.04 validation_messages: not implemented yet")


def create_app() -> FastAPI:
    """POST /users accepts UserCreate and answers 201 with a UserResponse."""
    app = FastAPI()

    @app.post("/users", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
    def register(user: UserCreate) -> object:
        # TODO: return something the response model can read; the password must not appear
        raise NotImplementedError("P05.04 register: not implemented yet")

    return app


if __name__ == "__main__":
    print(validation_messages({"username": "A", "email": "x", "password": "1", "age": 1}))
