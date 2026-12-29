"""P06.02: Application lifespan and shutdown cleanup

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: lifespan context manager, startup order, shutdown order, partial failure

Level 1 (syntax):   get_resources
Level 2 (concept):  build_lifespan (start in order, stop in reverse)
Level 3 (backend):  clean up correctly when a later resource fails to start

`FakeResource` stands in for a connection pool or client.
Startup and shutdown only happen when TestClient is used as a context manager.

Run the tests:
    uv run pytest tests/labs/p06/test_p06_02_lifespan.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p06_dependency_injection.p06_02_lifespan
"""

from collections.abc import AsyncIterator, Callable
from contextlib import AbstractAsyncContextManager, asynccontextmanager

from fastapi import Depends, FastAPI, Request


class FakeResource:
    """A startable and stoppable dependency (provided)."""

    def __init__(self, name: str, events: list[str], fail_on_start: bool = False) -> None:
        self.name = name
        self.events = events
        self.fail_on_start = fail_on_start
        self.running = False

    async def start(self) -> None:
        if self.fail_on_start:
            raise RuntimeError(f"{self.name} failed to start")
        self.running = True
        self.events.append(f"start:{self.name}")

    async def stop(self) -> None:
        self.running = False
        self.events.append(f"stop:{self.name}")


def build_lifespan(
    resources: list[FakeResource],
) -> Callable[[FastAPI], AbstractAsyncContextManager[None]]:
    """Return a lifespan function for FastAPI.

    Start the resources in order and publish them as `app.state.resources` (name -> resource).
    On shutdown, or if a start fails, stop every started resource in reverse order.
    """
    # TODO: an asynccontextmanager with try / finally; remember what actually started
    raise NotImplementedError("P06.02 build_lifespan: not implemented yet")


def get_resources(request: Request) -> dict[str, FakeResource]:
    """Dependency returning the resources published at startup."""
    # TODO: read them from the application state
    raise NotImplementedError("P06.02 get_resources: not implemented yet")


def create_app(resources: list[FakeResource]) -> FastAPI:
    app = FastAPI(lifespan=build_lifespan(resources))

    @app.get("/status")
    def read_status(active: dict = Depends(get_resources)) -> dict[str, list[str]]:
        return {"running": sorted(name for name, item in active.items() if item.running)}

    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    log: list[str] = []
    with TestClient(create_app([FakeResource("db", log), FakeResource("cache", log)])) as client:
        print(client.get("/status").json())
    print(log)
