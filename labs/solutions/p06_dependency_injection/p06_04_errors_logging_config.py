"""P06.04: Exception handlers, logging and configuration (reference solution)

Concept: handlers registered per exception type translate failures into responses in one
place, so business code raises domain errors and stays free of HTTP details. Configuration is
read from the environment once, at startup, and rejected immediately if invalid.

Java/Spring comparison: `@RestControllerAdvice` with `@ExceptionHandler`;
`@ConfigurationProperties` with validation. `pydantic-settings` is the usual library for the
latter; the standard library is enough here.

Common mistakes: returning `str(exception)` to the client; swallowing tracebacks; reading
environment variables all over the code; accepting bad configuration until the first request.

Production note: log to stdout and let the platform collect; never log secrets.

Complexity: O(1) per error.

Run the tests:
    uv run pytest tests/labs/p06/test_p06_04_errors_logging_config.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p06_dependency_injection.p06_04_errors_logging_config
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
        level = env.get("LOG_LEVEL", cls.log_level).upper()
        if level not in LOG_LEVELS:
            raise ValueError(f"unknown LOG_LEVEL: {level}")
        max_item_id = int(env.get("MAX_ITEM_ID", cls.max_item_id))
        if max_item_id <= 0:
            raise ValueError("MAX_ITEM_ID must be positive")
        return cls(env.get("APP_NAME", cls.app_name), level, max_item_id)


def _error(status_code: int, code: str, message: str) -> JSONResponse:
    """Build the error envelope (provided)."""
    return JSONResponse({"error": {"code": code, "message": message}}, status_code=status_code)


def register_exception_handlers(app: FastAPI, logger: logging.Logger) -> None:
    """Register the three handlers from the table in the header."""

    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, error: AppError) -> JSONResponse:
        return _error(error.status_code, error.code, error.message)

    @app.exception_handler(RequestValidationError)
    async def handle_validation(request: Request, error: RequestValidationError) -> JSONResponse:
        return _error(
            status.HTTP_422_UNPROCESSABLE_CONTENT, "validation_error", "request validation failed"
        )

    @app.exception_handler(Exception)
    async def handle_unexpected(request: Request, error: Exception) -> JSONResponse:
        logger.error("unhandled error on %s", request.url.path, exc_info=error)
        return _error(500, "internal_error", "internal server error")


def create_app(settings: Settings, logger: logging.Logger) -> FastAPI:
    app = FastAPI(title=settings.app_name)
    register_exception_handlers(app, logger)

    @app.get("/items/{item_id}")
    def get_item(item_id: int) -> dict[str, int]:
        """Return {"id": item_id}; ids above settings.max_item_id do not exist."""
        if item_id > settings.max_item_id:
            raise ItemNotFoundError(f"item {item_id} does not exist")
        return {"id": item_id}

    @app.get("/boom")
    def boom() -> None:
        raise RuntimeError("internal detail that must not leak")

    return app


if __name__ == "__main__":
    import os

    from fastapi.testclient import TestClient

    app = create_app(Settings.from_env(os.environ), logging.getLogger("lab"))
    print(TestClient(app).get("/items/5000").json())
