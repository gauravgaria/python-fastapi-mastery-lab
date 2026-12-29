"""P08.03: Idempotency keys and HTTP correctness

Difficulty: Advanced   Estimated time: 20 minutes
Concepts: idempotency key, request fingerprint, replay, 201 and Location, 400, 404, 422

Level 1 (syntax):   fingerprint
Level 2 (concept):  IdempotencyStore.execute
Level 3 (backend):  the two payment endpoints

    POST /payments  requires header Idempotency-Key (400 if missing or blank)
                    first time:  201, Location "/payments/<id>", Idempotent-Replayed "false"
                    same key and same body:   same status and body, Idempotent-Replayed "true"
                    same key, different body: 422
    GET /payments/{id}  200 or 404

`charges` receives one entry per real charge. Ten concurrent identical requests charge once.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_03_idempotency.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p08_production_ai_backend.p08_03_idempotency
"""

import hashlib
import json
import threading
from collections.abc import Callable
from typing import Annotated, Any

from fastapi import FastAPI, Header, HTTPException, Response, status
from pydantic import BaseModel, Field


class IdempotencyConflict(Exception):
    """A key was reused for a different request."""


class PaymentCreate(BaseModel):
    amount_cents: int = Field(gt=0)
    currency: str = Field(pattern=r"^[A-Z]{3}$")


def fingerprint(payload: dict[str, Any]) -> str:
    """Return a hex SHA-256 of the payload that ignores dictionary key order."""
    # TODO: serialise canonically, then hash
    raise NotImplementedError("P08.03 fingerprint: not implemented yet")


class IdempotencyStore:
    """Remembers the result of each successful operation by key."""

    def __init__(self) -> None:
        # TODO: you need a mapping and a lock
        raise NotImplementedError("P08.03 __init__: not implemented yet")

    def execute(
        self, key: str, request_fingerprint: str, operation: Callable[[], Any]
    ) -> tuple[Any, bool]:
        """Run `operation` once per key and return `(result, replayed)`.

        A failed operation is not remembered. Safe for concurrent callers.

        Raises:
            IdempotencyConflict: if the key was stored with a different fingerprint.
        """
        # TODO: look up, verify the fingerprint, otherwise run and store, all under the lock
        raise NotImplementedError("P08.03 execute: not implemented yet")


def create_app(store: IdempotencyStore, charges: list[dict[str, Any]]) -> FastAPI:
    app = FastAPI()
    payments: dict[int, dict[str, Any]] = {}

    def charge(data: PaymentCreate) -> dict[str, Any]:
        charges.append(data.model_dump())
        payment = {"id": len(charges), **data.model_dump()}
        payments[payment["id"]] = payment
        return payment

    @app.post("/payments", status_code=status.HTTP_201_CREATED)
    def create_payment(
        data: PaymentCreate,
        response: Response,
        idempotency_key: Annotated[str | None, Header()] = None,
    ) -> dict[str, Any]:
        # TODO: validate the header, execute through the store, map the conflict, set headers
        raise NotImplementedError("P08.03 create_payment: not implemented yet")

    @app.get("/payments/{payment_id}")
    def read_payment(payment_id: int) -> dict[str, Any]:
        # TODO: 404 when unknown
        raise NotImplementedError("P08.03 read_payment: not implemented yet")

    return app


if __name__ == "__main__":
    store = IdempotencyStore()
    print(store.execute("k", "f", lambda: "charged"), store.execute("k", "f", lambda: "again"))
