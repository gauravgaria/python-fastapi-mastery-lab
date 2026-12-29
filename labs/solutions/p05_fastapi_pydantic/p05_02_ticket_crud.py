"""P05.02: Ticket CRUD with APIRouter and OpenAPI (reference solution)

Concept: path operation decorators map method and path to a function. FastAPI reads the
signature to parse path, query and body parameters, validates them, serialises the return
value through the response model and publishes all of it as OpenAPI (Swagger UI at /docs).

Request lifecycle: server -> middleware -> routing -> dependencies and validation -> handler
-> response model serialisation -> middleware -> client.

Java/Spring comparison: `APIRouter` ~ `@RestController` with `@RequestMapping`;
`HTTPException` ~ `ResponseStatusException`; springdoc is built in.

Common mistakes: returning 200 for creation; applying unset PATCH fields and wiping data; a
response body with 204; module-level mutable state that leaks between tests.

Production note: replace the dictionary with a database; it is per process and not thread-safe.

Complexity: get, update and delete are O(1); list is O(n).

Run the tests:
    uv run pytest tests/labs/p05/test_p05_02_ticket_crud.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p05_fastapi_pydantic.p05_02_ticket_crud
"""

from dataclasses import dataclass, field
from itertools import count
from typing import Literal

from fastapi import APIRouter, FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""


class TicketUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    status: Literal["open", "closed"] | None = None


class Ticket(BaseModel):
    id: int
    title: str
    description: str
    status: Literal["open", "closed"] = "open"


@dataclass
class TicketRepository:
    """In-memory storage (provided)."""

    _items: dict[int, Ticket] = field(default_factory=dict)
    _ids: count = field(default_factory=lambda: count(1))

    def add(self, data: TicketCreate) -> Ticket:
        ticket = Ticket(id=next(self._ids), **data.model_dump())
        self._items[ticket.id] = ticket
        return ticket

    def list(self) -> list[Ticket]:
        return [*self._items.values()]

    def get(self, ticket_id: int) -> Ticket | None:
        return self._items.get(ticket_id)

    def replace(self, ticket: Ticket) -> None:
        self._items[ticket.id] = ticket

    def delete(self, ticket_id: int) -> bool:
        return self._items.pop(ticket_id, None) is not None


def create_ticket_router(repository: TicketRepository) -> APIRouter:
    """Build the /tickets router (tag "tickets") on top of `repository`."""
    router = APIRouter(prefix="/tickets", tags=["tickets"])

    def require(ticket_id: int) -> Ticket:
        """Return the ticket or raise the 404 described in the header."""
        ticket = repository.get(ticket_id)
        if ticket is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "ticket not found")
        return ticket

    @router.post("", status_code=status.HTTP_201_CREATED)
    def create_ticket(data: TicketCreate) -> Ticket:
        """Store a new open ticket and return it."""
        return repository.add(data)

    @router.get("")
    def list_tickets() -> list[Ticket]:
        """Return all tickets in creation order."""
        return repository.list()

    @router.get("/{ticket_id}")
    def get_ticket(ticket_id: int) -> Ticket:
        """Return one ticket or 404."""
        return require(ticket_id)

    @router.patch("/{ticket_id}")
    def update_ticket(ticket_id: int, changes: TicketUpdate) -> Ticket:
        """Change only the fields the client sent (null values are ignored)."""
        updates = changes.model_dump(exclude_unset=True, exclude_none=True)
        updated = require(ticket_id).model_copy(update=updates)
        repository.replace(updated)
        return updated

    @router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_ticket(ticket_id: int) -> Response:
        """Delete the ticket (204 with no body) or return 404."""
        require(ticket_id)
        repository.delete(ticket_id)
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return router


def create_app(repository: TicketRepository | None = None) -> FastAPI:
    """Create the application. Each call without a repository gets its own empty one."""
    app = FastAPI(title="Ticket Lab")
    app.include_router(create_ticket_router(repository or TicketRepository()))
    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    client = TestClient(create_app())
    print(client.post("/tickets", json={"title": "Printer on fire"}).json())
