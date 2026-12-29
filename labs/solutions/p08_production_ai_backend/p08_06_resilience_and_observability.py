"""P08.06: TTL cache, rate limiting, backpressure, health and structured logs (reference solution)

Concept: a cache trades freshness for speed; a token bucket allows bursts while limiting the
average rate; an in-flight limit sheds load early instead of queueing without bound. Liveness
answers "should this process be restarted", readiness "should it receive traffic".

Java/Spring comparison: Caffeine, Resilience4j RateLimiter and Bulkhead, Actuator health
groups, Logback JSON encoder with MDC.

Common mistakes: putting database checks in liveness, which restarts healthy pods during a
database outage; unbounded caches; unbounded queues; logging secrets or whole payloads.

Production note: with several workers or replicas these limits apply per process; use a shared
store or the gateway for global limits, and add metrics and tracing (OpenTelemetry).

Complexity: every cache and limiter operation is O(1).

Run the tests:
    uv run pytest tests/labs/p08/test_p08_06_resilience_and_observability.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p08_production_ai_backend.p08_06_resilience_and_observability
"""

import json
import logging
import threading
from collections.abc import Awaitable, Callable
from typing import Annotated, Any

from fastapi import FastAPI, Header, HTTPException, status
from fastapi.responses import JSONResponse

Clock = Callable[[], float]


class TTLCache[K, V]:
    """Entries expire `ttl` seconds after being set; at most `max_size` entries are kept."""

    def __init__(self, ttl: float, clock: Clock, max_size: int = 128) -> None:
        self.ttl = ttl
        self.clock = clock
        self.max_size = max_size
        self._entries: dict[K, tuple[float, V]] = {}

    def get(self, key: K) -> V | None:
        """Return the value, or None if missing or expired (expired means age >= ttl)."""
        entry = self._entries.get(key)
        if entry is None:
            return None
        expires_at, value = entry
        if self.clock() >= expires_at:
            del self._entries[key]
            return None
        return value

    def set(self, key: K, value: V) -> None:
        """Store a value. When full, evict the entry that was set longest ago."""
        self._entries.pop(key, None)  # re-inserting moves the key to the newest position
        if len(self._entries) >= self.max_size:
            del self._entries[next(iter(self._entries))]
        self._entries[key] = (self.clock() + self.ttl, value)


class TokenBucket:
    """Starts full with `capacity` tokens and refills continuously, never above capacity."""

    def __init__(self, capacity: int, refill_per_second: float, clock: Clock) -> None:
        self.capacity = capacity
        self.refill_per_second = refill_per_second
        self.clock = clock
        self._tokens = float(capacity)
        self._updated = clock()
        self._lock = threading.Lock()

    def allow(self) -> bool:
        """Consume one token and return True, or return False when less than one is left."""
        with self._lock:
            now = self.clock()
            earned = (now - self._updated) * self.refill_per_second
            self._tokens = min(self.capacity, self._tokens + earned)
            self._updated = now
            if self._tokens < 1:
                return False
            self._tokens -= 1
            return True


class Overloaded(Exception):
    pass


class InFlightLimiter:
    """Reject work instead of queueing it when `limit` operations are already running."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        self._active = 0

    async def run[T](self, operation: Callable[[], Awaitable[T]]) -> T:
        """Await `operation()`, or raise Overloaded immediately if the limit is reached.

        The slot is released however the operation ends.
        """
        if self._active >= self.limit:
            raise Overloaded
        self._active += 1  # no await between check and increment, so this cannot race
        try:
            return await operation()
        finally:
            self._active -= 1


class JsonFormatter(logging.Formatter):
    """One JSON object per record: "level", "logger", "message", and "request_id" if set."""

    def format(self, record: logging.LogRecord) -> str:
        entry: dict[str, Any] = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if request_id := getattr(record, "request_id", None):
            entry["request_id"] = request_id
        return json.dumps(entry)


def create_app(
    bucket: TokenBucket, checks: dict[str, Callable[[], bool]], logger: logging.Logger
) -> FastAPI:
    app = FastAPI()

    @app.get("/health/live")
    def live() -> dict[str, str]:
        return {"status": "alive"}

    @app.get("/health/ready")
    def ready() -> JSONResponse:

        def passes(check: Callable[[], bool]) -> bool:
            try:
                return check()
            except Exception:
                logger.warning("readiness check raised", exc_info=True)
                return False

        failed = [name for name, check in checks.items() if not passes(check)]
        if failed:
            body = {"status": "not_ready", "failed": failed}
            return JSONResponse(body, status_code=status.HTTP_503_SERVICE_UNAVAILABLE)
        return JSONResponse({"status": "ready"})

    @app.get("/work")
    def work(x_request_id: Annotated[str | None, Header()] = None) -> dict[str, str]:
        if not bucket.allow():
            raise HTTPException(
                status.HTTP_429_TOO_MANY_REQUESTS, "slow down", headers={"Retry-After": "1"}
            )
        logger.info("work served", extra={"request_id": x_request_id})
        return {"status": "done"}

    return app


if __name__ == "__main__":
    import time

    bucket = TokenBucket(2, 1.0, time.monotonic)
    print([bucket.allow() for _ in range(3)])
