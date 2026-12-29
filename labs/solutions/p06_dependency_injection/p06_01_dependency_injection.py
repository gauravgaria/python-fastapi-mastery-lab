"""P06.01: Depends, nested dependencies, caching and yield (reference solution)

Concept: a dependency is any callable whose parameters FastAPI resolves the same way as an
endpoint's. Dependencies form a graph; within one request each is called once and the result is
reused unless `use_cache=False`. Code after `yield` is the cleanup half, and an exception from
the handler is raised at the `yield`.

Execution flow: get_session -> get_repository -> handler -> session commit/rollback/close.

Java/Spring comparison: constructor injection is container-managed and mostly singleton;
`Depends` is resolved per request, closer to request-scoped beans plus `@Transactional`.

Common mistakes: catching the exception at the `yield` and not re-raising; creating one global
session; expecting instances to be shared across requests.

Production note: swap implementations in tests with `app.dependency_overrides`.

Complexity: resolution is O(number of dependencies) per request.

Run the tests:
    uv run pytest tests/labs/p06/test_p06_01_dependency_injection.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p06_dependency_injection.p06_01_dependency_injection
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
    return Pagination(limit, offset)


def get_session(request: Request) -> Iterator[FakeSession]:
    """Yield a FakeSession; commit on success, roll back on failure, always close."""
    session = FakeSession(request.app.state.events)
    try:
        yield session
    except Exception:
        session.rollback()
        raise
    else:
        session.commit()
    finally:
        session.close()


def get_repository(
    request: Request, session: Annotated[FakeSession, Depends(get_session)]
) -> ItemRepository:
    """Build a repository from the session and `request.app.state.items`."""
    return ItemRepository(session, request.app.state.items)


def next_dependency_number(request: Request) -> int:
    """Increment `request.app.state.calls` and return the new value."""
    request.app.state.calls += 1
    return request.app.state.calls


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
        return repository.page(page.limit, page.offset)

    @app.post("/items", status_code=status.HTTP_201_CREATED)
    def add_item(
        data: ItemCreate, repository: Annotated[ItemRepository, Depends(get_repository)]
    ) -> ItemCreate:
        """Store the name; a blank name is a 400 and must roll the session back."""
        if not data.name.strip():
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "name must not be blank")
        repository.add(data.name)
        return data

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
