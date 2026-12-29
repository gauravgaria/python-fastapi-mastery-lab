"""P07.05: FastAPI with a repository and service layer

Difficulty: Advanced   Estimated time: 25 minutes
Concepts: repository, service, request-scoped session, transaction boundary, error mapping

The model, schemas and errors are provided.

Level 1 (syntax):   TaskRepository
Level 2 (concept):  TaskService (owns transactions and business rules)
Level 3 (backend):  get_session and the route handlers

    POST /tasks                  201 TaskRead; 409 duplicate title
    GET  /tasks/{id}             200; 404
    GET  /tasks?limit=&offset=   200 list ordered by id (limit 1-100, default 20)
    POST /tasks/{id}/complete    200; 404; 409 if already done

Run the tests:
    uv run pytest tests/labs/p07/test_p07_05_fastapi_repository_service.py --target=questions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_05 --target=questions -v
Run this file:
    uv run python -m labs.questions.p07_sqlalchemy_postgresql.p07_05_fastapi_repository_service
"""

from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, Request, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import String, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker


class Base(DeclarativeBase):
    pass


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), unique=True)
    done: Mapped[bool] = mapped_column(default=False)


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    done: bool


class TaskNotFound(LookupError):
    pass


class DuplicateTitle(Exception):
    pass


class TaskAlreadyDone(Exception):
    pass


class TaskRepository:
    """Queries only; never commits."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, title: str) -> Task:
        """Add a task and flush so that it has an id."""
        # TODO: add, flush, return
        raise NotImplementedError("P07.05 add: not implemented yet")

    def get(self, task_id: int) -> Task | None:
        # TODO: look up by primary key
        raise NotImplementedError("P07.05 get: not implemented yet")

    def title_exists(self, title: str) -> bool:
        # TODO: select the id of a matching row
        raise NotImplementedError("P07.05 title_exists: not implemented yet")

    def list(self, limit: int, offset: int) -> list[Task]:
        # TODO: ordered page
        raise NotImplementedError("P07.05 list: not implemented yet")


class TaskService:
    """Business rules and transaction boundaries."""

    def __init__(self, session: Session) -> None:
        self.session = session
        self.tasks = TaskRepository(session)

    def create(self, title: str) -> Task:
        """Create and commit a task.

        Raises:
            DuplicateTitle: also when the database rejects a concurrent duplicate.
        """
        # TODO: check, insert, commit; translate IntegrityError after rolling back
        raise NotImplementedError("P07.05 create: not implemented yet")

    def get(self, task_id: int) -> Task:
        """Return the task or raise TaskNotFound."""
        # TODO: use the repository
        raise NotImplementedError("P07.05 get: not implemented yet")

    def complete(self, task_id: int) -> Task:
        """Mark as done and commit.

        Raises:
            TaskNotFound, TaskAlreadyDone.
        """
        # TODO: load, check the rule, change, commit
        raise NotImplementedError("P07.05 complete: not implemented yet")


def get_session(request: Request) -> Iterator[Session]:
    """Yield one session per request from `request.app.state.factory`, then close it."""
    # TODO: a with-block around the yield closes the session
    raise NotImplementedError("P07.05 get_session: not implemented yet")


def get_service(session: Annotated[Session, Depends(get_session)]) -> TaskService:
    return TaskService(session)


type Service = Annotated[TaskService, Depends(get_service)]


def create_app(factory: sessionmaker[Session]) -> FastAPI:
    app = FastAPI()
    app.state.factory = factory

    @app.post("/tasks", status_code=status.HTTP_201_CREATED, response_model=TaskRead)
    def create_task(data: TaskCreate, service: Service) -> Task:
        # TODO: call the service and map its error to 409
        raise NotImplementedError("P07.05 create_task: not implemented yet")

    @app.get("/tasks/{task_id}", response_model=TaskRead)
    def read_task(task_id: int, service: Service) -> Task:
        # TODO: map TaskNotFound to 404
        raise NotImplementedError("P07.05 read_task: not implemented yet")

    @app.get("/tasks", response_model=list[TaskRead])
    def list_tasks(
        service: Service,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
    ) -> list[Task]:
        # TODO: the repository already pages
        raise NotImplementedError("P07.05 list_tasks: not implemented yet")

    @app.post("/tasks/{task_id}/complete", response_model=TaskRead)
    def complete_task(task_id: int, service: Service) -> Task:
        # TODO: map both errors
        raise NotImplementedError("P07.05 complete_task: not implemented yet")

    return app


if __name__ == "__main__":
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    from sqlalchemy.pool import StaticPool

    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    client = TestClient(create_app(sessionmaker(engine)))
    print(client.post("/tasks", json={"title": "write tests"}).json())
