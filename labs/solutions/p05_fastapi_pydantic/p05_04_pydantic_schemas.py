"""P05.04: Pydantic v2 schemas, validators and serialization (reference solution)

Concept: a model declares the shape of data; construction parses and validates it (by default
coercing compatible values, such as "20" to 20). Field validators check one value; model
validators check combinations. `model_dump` serialises; a separate response model is the
allow-list of what leaves the service.

Java/Spring comparison: DTO records with Bean Validation and `@Valid`, plus Jackson. Response
models play the role of output DTOs and `@JsonIgnore`.

Common mistakes: Pydantic v1 APIs (`@validator`, `.dict()`, `orm_mode`); forgetting to return
the value from a validator; reusing the input model as the response and leaking the password.

Production note: 422 responses echo the rejected input, so review them when the input is
sensitive.

Complexity: validation is O(n) in the size of the payload.

Run the tests:
    uv run pytest tests/labs/p05/test_p05_04_pydantic_schemas.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p05_fastapi_pydantic.p05_04_pydantic_schemas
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

    username: str = Field(min_length=3, max_length=20, pattern=r"^[a-z0-9_]+$")
    email: str
    password: SecretStr = Field(min_length=8)
    age: int = Field(ge=13)
    tags: list[str] = Field(default_factory=list)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        """Return the cleaned email or raise ValueError."""
        cleaned = value.strip().lower()
        local, _, domain = cleaned.partition("@")
        if not local or not domain or "@" in domain:
            raise ValueError("invalid email address")
        return cleaned

    @model_validator(mode="after")
    def password_must_not_contain_username(self) -> Self:
        """Reject passwords containing the username (case-insensitive)."""
        if self.username in self.password.get_secret_value().lower():
            raise ValueError("password must not contain the username")
        return self


class UserResponse(BaseModel):
    """Outgoing representation, buildable from any object with matching attributes."""

    model_config = ConfigDict(from_attributes=True)

    username: str
    email: str
    age: int
    tags: list[str]


def to_response(record: object) -> UserResponse:
    """Convert a stored record (any object with attributes) into a UserResponse."""
    return UserResponse.model_validate(record)


def validation_messages(payload: dict[str, Any]) -> list[str]:
    """Validate `payload` as a UserCreate and describe the problems.

    Returns:
        [] when valid, otherwise one "<field>: <message>" string per error, where <field> is
        the dotted location, or "body" for whole-model errors.
    """
    try:
        UserCreate.model_validate(payload)
    except ValidationError as error:
        return [
            f"{'.'.join(map(str, item['loc'])) or 'body'}: {item['msg']}" for item in error.errors()
        ]
    return []


def create_app() -> FastAPI:
    """POST /users accepts UserCreate and answers 201 with a UserResponse."""
    app = FastAPI()

    @app.post("/users", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
    def register(user: UserCreate) -> object:
        return user  # response_model keeps only its own fields, dropping the password

    return app


if __name__ == "__main__":
    print(validation_messages({"username": "A", "email": "x", "password": "1", "age": 1}))
