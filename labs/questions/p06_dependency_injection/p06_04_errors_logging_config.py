"""P06.04: Exception handlers, logging and configuration

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: exception handlers, error envelope, logging, environment configuration, fail fast

Level 1 (syntax):   Settings.from_env
Level 2 (concept):  the /items handler raising a domain error
Level 3 (backend):  register_exception_handlers

Every error response has the shape {"error": {"code": "...", "message": "..."}}.

    source                  status   code                message
    AppError                its own  its own             its own
    request validation      422      "validation_error"  "request validation failed"
    any other exception     500      "internal_error"    "internal server error"

Unexpected exceptions must be logged with their traceback and never described to the client.

Settings come from APP_NAME (default "lab"), LOG_LEVEL (default "INFO"; one of DEBUG, INFO,
WARNING, ERROR, any case) and MAX_ITEM_ID (default 1000; a positive integer).

Run the tests:
    uv run pytest tests/labs/p06/test_p06_04_errors_logging_config.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p06_dependency_injection.p06_04_errors_logging_config
"""

import logging
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Self

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")


class AppError(Exception):
    """Base class for expected, client-visible failures (provided)."""

    status_code = 400
    code = "bad_request"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class ItemNotFoundError(AppError):
    status_code = 404
    code = "item_not_found"


@dataclass(frozen=True)
class Settings:
    app_name: str = "lab"
    log_level: str = "INFO"
    max_item_id: int = 1000

    @classmethod
    def from_env(cls, env: Mapping[str, str]) -> Self:
        """Build settings from environment-style text values.

        Raises:
            ValueError: for an unknown log level or a MAX_ITEM_ID that is not a positive int.
        """
        # TODO: read with defaults, convert, validate
        raise NotImplementedError("P06.04 from_env: not implemented yet")


def _error(status_code: int, code: str, message: str) -> JSONResponse:
    """Build the error envelope (provided)."""
    return JSONResponse({"error": {"code": code, "message": message}}, status_code=status_code)


def register_exception_handlers(app: FastAPI, logger: logging.Logger) -> None:
    """Register the three handlers from the table in the header."""
    # TODO: decorate functions with app.exception_handler(SomeExceptionType)
    raise NotImplementedError("P06.04 register_exception_handlers: not implemented yet")


def create_app(settings: Settings, logger: logging.Logger) -> FastAPI:
    app = FastAPI(title=settings.app_name)
    register_exception_handlers(app, logger)

    @app.get("/items/{item_id}")
    def get_item(item_id: int) -> dict[str, int]:
        """Return {"id": item_id}; ids above settings.max_item_id do not exist."""
        # TODO: raise the domain error, not an HTTPException
        raise NotImplementedError("P06.04 get_item: not implemented yet")

    @app.get("/boom")
    def boom() -> None:
        raise RuntimeError("internal detail that must not leak")

    return app


if __name__ == "__main__":
    import os

    from fastapi.testclient import TestClient

    app = create_app(Settings.from_env(os.environ), logging.getLogger("lab"))
    print(TestClient(app).get("/items/5000").json())
