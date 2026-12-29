"""P05.02: Ticket CRUD with APIRouter and OpenAPI

Difficulty: Intermediate   Estimated time: 30 minutes
Concepts: APIRouter, path operations, status codes, HTTPException, OpenAPI and Swagger

Schemas and an in-memory repository are provided. Implement the five route handlers and wire
the router into the application.

Level 1 (syntax):   list and create
Level 2 (concept):  get and delete (404 handling)
Level 3 (backend):  partial update, router registration

Error body for unknown ids: {"detail": "ticket not found"} with status 404.
To explore Swagger UI, serve the app and open http://127.0.0.1:8000/docs:
    uv run uvicorn --factory labs.questions.p05_fastapi_pydantic.p05_02_ticket_crud:create_app

Run the tests:
    uv run pytest tests/labs/p05/test_p05_02_ticket_crud.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p05_fastapi_pydantic.p05_02_ticket_crud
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
        # TODO: look it up and raise HTTPException when missing
        raise NotImplementedError("P05.02 require: not implemented yet")

    @router.post("", status_code=status.HTTP_201_CREATED)
    def create_ticket(data: TicketCreate) -> Ticket:
        """Store a new open ticket and return it."""
        # TODO: delegate to the repository
        raise NotImplementedError("P05.02 create_ticket: not implemented yet")

    @router.get("")
    def list_tickets() -> list[Ticket]:
        """Return all tickets in creation order."""
        # TODO: delegate to the repository
        raise NotImplementedError("P05.02 list_tickets: not implemented yet")

    @router.get("/{ticket_id}")
    def get_ticket(ticket_id: int) -> Ticket:
        """Return one ticket or 404."""
        # TODO: reuse require()
        raise NotImplementedError("P05.02 get_ticket: not implemented yet")

    @router.patch("/{ticket_id}")
    def update_ticket(ticket_id: int, changes: TicketUpdate) -> Ticket:
        """Change only the fields the client sent (null values are ignored)."""
        # TODO: model_dump can leave out unset and None fields; model_copy can apply the rest
        raise NotImplementedError("P05.02 update_ticket: not implemented yet")

    @router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_ticket(ticket_id: int) -> Response:
        """Delete the ticket (204 with no body) or return 404."""
        # TODO: raise for unknown ids, otherwise return an empty Response
        raise NotImplementedError("P05.02 delete_ticket: not implemented yet")

    return router


def create_app(repository: TicketRepository | None = None) -> FastAPI:
    """Create the application. Each call without a repository gets its own empty one."""
    app = FastAPI(title="Ticket Lab")
    # TODO: include the router built by create_ticket_router
    raise NotImplementedError("P05.02 create_app: not implemented yet")

    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    client = TestClient(create_app())
    print(client.post("/tickets", json={"title": "Printer on fire"}).json())
