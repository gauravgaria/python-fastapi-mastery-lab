"""P06.01: Depends, nested dependencies, caching and yield

Difficulty: Intermediate   Estimated time: 30 minutes
Concepts: Depends, sub-dependencies, per-request caching, yield dependencies, cleanup

Level 1 (syntax):   get_pagination
Level 2 (concept):  next_dependency_number (observe per-request caching)
Level 3 (backend):  get_session, get_repository and the two /items handlers

`FakeSession` and `ItemRepository` are provided. Every request that needs a session must
produce "open", then "commit" or "rollback", then "close" in `app.state.events`.

Run the tests:
    uv run pytest tests/labs/p06/test_p06_01_dependency_injection.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p06_dependency_injection.p06_01_dependency_injection
"""

from collections.abc import Iterator
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, Request, status
from pydantic import BaseModel


class FakeSession:
    """Records the life cycle of a database-like session (provided)."""

    def __init__(self, events: list[str]) -> None:
        self.events = events
        events.append("open")

    def commit(self) -> None:
        self.events.append("commit")

    def rollback(self) -> None:
        self.events.append("rollback")

    def close(self) -> None:
        self.events.append("close")


@dataclass
class ItemRepository:
    """Data access over a list (provided)."""

    session: FakeSession
    items: list[str]

    def add(self, name: str) -> None:
        self.items.append(name)

    def page(self, limit: int, offset: int) -> list[str]:
        return self.items[offset : offset + limit]


@dataclass(frozen=True)
class Pagination:
    limit: int
    offset: int


class ItemCreate(BaseModel):
    name: str


def get_pagination(
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> Pagination:
    """Turn the validated query parameters into a Pagination."""
    # TODO: construct and return the value object
    raise NotImplementedError("P06.01 get_pagination: not implemented yet")


def get_session(request: Request) -> Iterator[FakeSession]:
    """Yield a FakeSession; commit on success, roll back on failure, always close."""
    # TODO: try / except (re-raise) / else / finally around a yield
    raise NotImplementedError("P06.01 get_session: not implemented yet")


def get_repository(
    request: Request, session: Annotated[FakeSession, Depends(get_session)]
) -> ItemRepository:
    """Build a repository from the session and `request.app.state.items`."""
    # TODO: a dependency may depend on another one
    raise NotImplementedError("P06.01 get_repository: not implemented yet")


def next_dependency_number(request: Request) -> int:
    """Increment `request.app.state.calls` and return the new value."""
    # TODO: mutate the application state
    raise NotImplementedError("P06.01 next_dependency_number: not implemented yet")


def create_app(events: list[str]) -> FastAPI:
    app = FastAPI()
    app.state.events = events
    app.state.items = []
    app.state.calls = 0

    @app.get("/items")
    def list_items(
        page: Annotated[Pagination, Depends(get_pagination)],
        repository: Annotated[ItemRepository, Depends(get_repository)],
    ) -> list[str]:
        """Return the requested page of item names."""
        # TODO: combine the two dependencies
        raise NotImplementedError("P06.01 list_items: not implemented yet")

    @app.post("/items", status_code=status.HTTP_201_CREATED)
    def add_item(
        data: ItemCreate, repository: Annotated[ItemRepository, Depends(get_repository)]
    ) -> ItemCreate:
        """Store the name; a blank name is a 400 and must roll the session back."""
        # TODO: raising HTTPException here reaches the yield dependency
        raise NotImplementedError("P06.01 add_item: not implemented yet")

    @app.get("/cached")
    def cached(
        first: Annotated[int, Depends(next_dependency_number)],
        second: Annotated[int, Depends(next_dependency_number)],
    ) -> list[int]:
        """Both parameters share one call per request."""
        return [first, second]

    @app.get("/uncached")
    def uncached(
        first: Annotated[int, Depends(next_dependency_number, use_cache=False)],
        second: Annotated[int, Depends(next_dependency_number, use_cache=False)],
    ) -> list[int]:
        """Each parameter triggers its own call."""
        return [first, second]

    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    log: list[str] = []
    client = TestClient(create_app(log))
    client.post("/items", json={"name": "keyboard"})
    print(client.get("/items").json(), log)
