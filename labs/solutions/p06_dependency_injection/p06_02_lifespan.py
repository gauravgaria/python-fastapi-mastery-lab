"""P06.02: Application lifespan and shutdown cleanup (reference solution)

Concept: the lifespan is an async context manager around the whole serving period: code before
`yield` runs before the first request, code after it on shutdown.

Java/Spring comparison: `@PostConstruct` / `@PreDestroy` and `SmartLifecycle`. Here the order
is explicit code rather than inferred from bean dependencies.

Common mistakes: the deprecated `on_event` handlers; opening clients per request; stopping
resources that never started; no cleanup when startup fails halfway.

Production note: each worker process runs its own lifespan, so pool sizes multiply by the
number of workers and replicas.

Complexity: O(n) in the number of resources.

Run the tests:
    uv run pytest tests/labs/p06/test_p06_02_lifespan.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p06_dependency_injection.p06_02_lifespan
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

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        started: list[FakeResource] = []
        try:
            for resource in resources:
                await resource.start()
                started.append(resource)
            app.state.resources = {resource.name: resource for resource in started}
            yield
        finally:
            for resource in reversed(started):
                await resource.stop()

    return lifespan


def get_resources(request: Request) -> dict[str, FakeResource]:
    """Dependency returning the resources published at startup."""
    return request.app.state.resources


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
