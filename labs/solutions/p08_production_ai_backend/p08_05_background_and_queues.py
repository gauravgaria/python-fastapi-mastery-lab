"""P08.05: BackgroundTasks versus a durable queue (reference solution)

Concept: BackgroundTasks runs a function in the same process after the response. If the
process dies or the function fails, the work is simply lost. A durable queue persists the job
before acknowledging the request, and a separate worker claims, processes and acknowledges it.

Delivery is at least once: a worker may crash after doing the work but before recording it, so
handlers must be idempotent.

Java/Spring comparison: `@Async` versus a JMS, RabbitMQ or Kafka consumer. Production Python
uses Celery, RQ, Dramatiq or a cloud queue.

Common mistakes: payments or emails that matter in BackgroundTasks; non-atomic claiming;
endless retries of a poison message.

Production note: this file-backed queue survives a restart, but not loss of the disk, and
`recover` must only run when no worker is active. Real systems use leases.

Complexity: O(n) scan to claim without an index on status.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_05_background_and_queues.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p08_production_ai_backend.p08_05_background_and_queues
"""

import sqlite3
from collections.abc import Callable, Iterator
from contextlib import closing, contextmanager
from dataclasses import dataclass
from pathlib import Path

from fastapi import BackgroundTasks, FastAPI, status
from pydantic import BaseModel


@dataclass(frozen=True)
class Job:
    id: int
    payload: str
    attempts: int


class SqliteJobQueue:
    """Jobs stored in a SQLite file."""

    def __init__(self, path: Path, max_attempts: int = 3) -> None:
        self.path = path
        self.max_attempts = max_attempts
        with self._transaction() as db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS jobs ("
                "id INTEGER PRIMARY KEY, payload TEXT NOT NULL, "
                "status TEXT NOT NULL DEFAULT 'pending', attempts INTEGER NOT NULL DEFAULT 0)"
            )

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        """A connection that commits on success, rolls back on error and is closed (provided)."""
        with closing(sqlite3.connect(self.path)) as connection, connection:
            yield connection

    def status(self, job_id: int) -> str:
        """Return the state of a job (provided)."""
        with self._transaction() as db:
            return db.execute("SELECT status FROM jobs WHERE id = ?", (job_id,)).fetchone()[0]

    def enqueue(self, payload: str) -> int:
        """Persist a pending job and return its id."""
        with self._transaction() as db:
            return db.execute("INSERT INTO jobs (payload) VALUES (?)", (payload,)).lastrowid

    def claim(self) -> Job | None:
        """Mark the oldest pending job "processing", count the attempt and return it.

        Two workers must never receive the same job.
        """
        with self._transaction() as db:
            row = db.execute(
                "UPDATE jobs SET status = 'processing', attempts = attempts + 1 "
                "WHERE id = (SELECT id FROM jobs WHERE status = 'pending' ORDER BY id LIMIT 1) "
                "RETURNING id, payload, attempts"
            ).fetchone()
        return Job(*row) if row else None

    def complete(self, job_id: int) -> None:
        """Acknowledge a finished job."""
        with self._transaction() as db:
            db.execute("UPDATE jobs SET status = 'done' WHERE id = ?", (job_id,))

    def fail(self, job_id: int) -> None:
        """Put the job back to "pending", or "dead" once it used all its attempts."""
        with self._transaction() as db:
            db.execute(
                "UPDATE jobs SET status = CASE WHEN attempts >= ? THEN 'dead' ELSE 'pending' END "
                "WHERE id = ?",
                (self.max_attempts, job_id),
            )

    def recover(self) -> int:
        """Return every "processing" job to "pending" and report how many there were."""
        with self._transaction() as db:
            return db.execute(
                "UPDATE jobs SET status = 'pending' WHERE status = 'processing'"
            ).rowcount


def run_worker(queue: SqliteJobQueue, handler: Callable[[str], None]) -> int:
    """Process jobs until none is pending and return how many succeeded.

    An exception from `handler` counts as a failed attempt and must not stop the worker.
    """
    succeeded = 0
    while job := queue.claim():
        try:
            handler(job.payload)
        except Exception:
            queue.fail(job.id)
        else:
            queue.complete(job.id)
            succeeded += 1
    return succeeded


class Signup(BaseModel):
    email: str


def create_app(send_email: Callable[[str], None], queue: SqliteJobQueue) -> FastAPI:
    app = FastAPI()

    @app.post("/signups/background", status_code=status.HTTP_202_ACCEPTED)
    def signup_background(data: Signup, tasks: BackgroundTasks) -> dict[str, str]:
        tasks.add_task(send_email, data.email)
        return {"mode": "in-process"}

    @app.post("/signups/queued", status_code=status.HTTP_202_ACCEPTED)
    def signup_queued(data: Signup) -> dict[str, int]:
        return {"job_id": queue.enqueue(data.email)}

    return app


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        jobs = SqliteJobQueue(Path(folder) / "jobs.db")
        jobs.enqueue("ada@example.com")
        print(run_worker(jobs, print))
