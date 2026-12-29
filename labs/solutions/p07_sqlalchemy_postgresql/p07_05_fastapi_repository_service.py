"""P07.05: FastAPI with a repository and service layer (reference solution)

Concept: the repository knows queries, the service knows rules and transaction boundaries, the
route knows HTTP. A session is opened per request by a yield dependency. The unique constraint
is the real guard against duplicates; checking first only gives a friendlier message.

Java/Spring comparison: `@Repository`, `@Service`, `@RestController`, with the explicit
`session.commit()` standing in for `@Transactional`.

Common mistakes: committing inside the repository; returning ORM objects without a response
schema; check-then-insert without handling IntegrityError.

Production note: for PostgreSQL, size the pool against worker count and use migrations
(Alembic) instead of `create_all`.

Complexity: indexed lookups; listing O(offset + limit).

Run the tests:
    uv run pytest tests/labs/p07/test_p07_05_fastapi_repository_service.py --target=solutions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_05 --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p07_sqlalchemy_postgresql.p07_05_fastapi_repository_service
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
        task = Task(title=title)
        self.session.add(task)
        self.session.flush()
        return task

    def get(self, task_id: int) -> Task | None:
        return self.session.get(Task, task_id)

    def title_exists(self, title: str) -> bool:
        return self.session.scalar(select(Task.id).where(Task.title == title)) is not None

    def list(self, limit: int, offset: int) -> list[Task]:
        statement = select(Task).order_by(Task.id).limit(limit).offset(offset)
        return [*self.session.scalars(statement)]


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
        if self.tasks.title_exists(title):
            raise DuplicateTitle(title)
        try:
            task = self.tasks.add(title)
            self.session.commit()
        except IntegrityError as error:
            self.session.rollback()
            raise DuplicateTitle(title) from error
        return task

    def get(self, task_id: int) -> Task:
        """Return the task or raise TaskNotFound."""
        task = self.tasks.get(task_id)
        if task is None:
            raise TaskNotFound(task_id)
        return task

    def complete(self, task_id: int) -> Task:
        """Mark as done and commit.

        Raises:
            TaskNotFound, TaskAlreadyDone.
        """
        task = self.get(task_id)
        if task.done:
            raise TaskAlreadyDone(task_id)
        task.done = True
        self.session.commit()
        return task


def get_session(request: Request) -> Iterator[Session]:
    """Yield one session per request from `request.app.state.factory`, then close it."""
    with request.app.state.factory() as session:
        yield session


def get_service(session: Annotated[Session, Depends(get_session)]) -> TaskService:
    return TaskService(session)


type Service = Annotated[TaskService, Depends(get_service)]


def create_app(factory: sessionmaker[Session]) -> FastAPI:
    app = FastAPI()
    app.state.factory = factory

    @app.post("/tasks", status_code=status.HTTP_201_CREATED, response_model=TaskRead)
    def create_task(data: TaskCreate, service: Service) -> Task:
        try:
            return service.create(data.title)
        except DuplicateTitle:
            raise HTTPException(status.HTTP_409_CONFLICT, "title already exists") from None

    @app.get("/tasks/{task_id}", response_model=TaskRead)
    def read_task(task_id: int, service: Service) -> Task:
        try:
            return service.get(task_id)
        except TaskNotFound:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "task not found") from None

    @app.get("/tasks", response_model=list[TaskRead])
    def list_tasks(
        service: Service,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
    ) -> list[Task]:
        return service.tasks.list(limit, offset)

    @app.post("/tasks/{task_id}/complete", response_model=TaskRead)
    def complete_task(task_id: int, service: Service) -> Task:
        try:
            return service.complete(task_id)
        except TaskNotFound:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "task not found") from None
        except TaskAlreadyDone:
            raise HTTPException(status.HTTP_409_CONFLICT, "task already done") from None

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
