"""P08.03: Idempotency keys and HTTP correctness (reference solution)

Concept: a client that times out cannot know whether the server acted. An idempotency key lets
it retry: the server stores the outcome under the key and replays it. The fingerprint detects a
key reused for a different request.

Java/Spring comparison: typically a filter or interceptor backed by a table with a unique
constraint on the key.

Common mistakes: check-then-act without a lock; caching failures, so a retry can never succeed;
hashing raw JSON text, so key order changes the fingerprint.

Production note: use a database unique constraint or Redis SET NX shared by all workers, record
"in progress" state (and answer 409), and expire old keys. Holding one global lock while
charging, as here, serialises all payments.

Complexity: O(size of payload) to fingerprint; O(1) lookup.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_03_idempotency.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p08_production_ai_backend.p08_03_idempotency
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
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


class IdempotencyStore:
    """Remembers the result of each successful operation by key."""

    def __init__(self) -> None:
        self._results: dict[str, tuple[str, Any]] = {}
        self._lock = threading.Lock()

    def execute(
        self, key: str, request_fingerprint: str, operation: Callable[[], Any]
    ) -> tuple[Any, bool]:
        """Run `operation` once per key and return `(result, replayed)`.

        A failed operation is not remembered. Safe for concurrent callers.

        Raises:
            IdempotencyConflict: if the key was stored with a different fingerprint.
        """
        with self._lock:
            if key in self._results:
                stored_fingerprint, result = self._results[key]
                if stored_fingerprint != request_fingerprint:
                    raise IdempotencyConflict(key)
                return result, True
            result = operation()  # an exception leaves nothing stored
            self._results[key] = (request_fingerprint, result)
            return result, False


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
        if idempotency_key is None or not idempotency_key.strip():
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "Idempotency-Key is required")
        try:
            payment, replayed = store.execute(
                idempotency_key, fingerprint(data.model_dump()), lambda: charge(data)
            )
        except IdempotencyConflict:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_CONTENT,
                "Idempotency-Key was used for a different request",
            ) from None
        response.headers["Location"] = f"/payments/{payment['id']}"
        response.headers["Idempotent-Replayed"] = str(replayed).lower()
        return payment

    @app.get("/payments/{payment_id}")
    def read_payment(payment_id: int) -> dict[str, Any]:
        if payment_id not in payments:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "payment not found")
        return payments[payment_id]

    return app


if __name__ == "__main__":
    store = IdempotencyStore()
    print(store.execute("k", "f", lambda: "charged"), store.execute("k", "f", lambda: "again"))
