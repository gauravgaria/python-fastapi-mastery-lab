"""P08.05: BackgroundTasks versus a durable queue

Difficulty: Advanced   Estimated time: 20 minutes
Concepts: BackgroundTasks, job persistence, claim/ack/retry, dead jobs, at-least-once delivery

Level 1 (syntax):   the two signup endpoints
Level 2 (concept):  enqueue, claim, complete
Level 3 (backend):  fail (retry then "dead"), recover, run_worker

Job states: pending -> processing -> done, or back to pending on failure until `max_attempts`
claims have failed, then dead. `recover` returns jobs left "processing" by a crashed worker to
pending.

    POST /signups/background  202 {"mode": "in-process"}; send_email runs after the response
    POST /signups/queued      202 {"job_id": <id>}; nothing is sent by the web request

Run the tests:
    uv run pytest tests/labs/p08/test_p08_05_background_and_queues.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p08_production_ai_backend.p08_05_background_and_queues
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
        # TODO: a parameterised INSERT; the cursor knows the new row id
        raise NotImplementedError("P08.05 enqueue: not implemented yet")

    def claim(self) -> Job | None:
        """Mark the oldest pending job "processing", count the attempt and return it.

        Two workers must never receive the same job.
        """
        # TODO: select and update in one statement (UPDATE ... RETURNING)
        raise NotImplementedError("P08.05 claim: not implemented yet")

    def complete(self, job_id: int) -> None:
        """Acknowledge a finished job."""
        # TODO: set the status
        raise NotImplementedError("P08.05 complete: not implemented yet")

    def fail(self, job_id: int) -> None:
        """Put the job back to "pending", or "dead" once it used all its attempts."""
        # TODO: CASE on attempts does it in one statement
        raise NotImplementedError("P08.05 fail: not implemented yet")

    def recover(self) -> int:
        """Return every "processing" job to "pending" and report how many there were."""
        # TODO: an UPDATE knows its rowcount
        raise NotImplementedError("P08.05 recover: not implemented yet")


def run_worker(queue: SqliteJobQueue, handler: Callable[[str], None]) -> int:
    """Process jobs until none is pending and return how many succeeded.

    An exception from `handler` counts as a failed attempt and must not stop the worker.
    """
    # TODO: loop on claim; complete or fail each job
    raise NotImplementedError("P08.05 run_worker: not implemented yet")


class Signup(BaseModel):
    email: str


def create_app(send_email: Callable[[str], None], queue: SqliteJobQueue) -> FastAPI:
    app = FastAPI()

    @app.post("/signups/background", status_code=status.HTTP_202_ACCEPTED)
    def signup_background(data: Signup, tasks: BackgroundTasks) -> dict[str, str]:
        # TODO: schedule send_email with the address
        raise NotImplementedError("P08.05 signup_background: not implemented yet")

    @app.post("/signups/queued", status_code=status.HTTP_202_ACCEPTED)
    def signup_queued(data: Signup) -> dict[str, int]:
        # TODO: persist the job before answering
        raise NotImplementedError("P08.05 signup_queued: not implemented yet")

    return app


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        jobs = SqliteJobQueue(Path(folder) / "jobs.db")
        jobs.enqueue("ada@example.com")
        print(run_worker(jobs, print))
