"""P07.01: ORM models, Engine, connection pool and sessions

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: DeclarativeBase, Mapped, mapped_column, relationship, Engine, pool, sessionmaker

Level 1 (syntax):   finish the Customer and Order models
Level 2 (concept):  create_engine_for, create_session_factory
Level 3 (backend):  add_customer, order_total_cents, find_customer

Model rules:
    customers: id, email (at most 255 characters, unique), name (at most 100), orders
    orders:    id, customer_id (foreign key to customers.id), total_cents (int), customer
Deleting a customer deletes their orders. Money is stored as integer cents.

Run the tests:
    uv run pytest tests/labs/p07/test_p07_01_orm_engine_sessions.py --target=questions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_01 --target=questions -v
Run this file:
    uv run python -m labs.questions.p07_sqlalchemy_postgresql.p07_01_orm_engine_sessions
"""

from sqlalchemy import Engine, ForeignKey, String, create_engine, func, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    mapped_column,
    relationship,
    selectinload,
    sessionmaker,
)


class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True)
    # TODO: declare email, name and the orders relationship (see the model rules)
    # Add the remaining attributes here.


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    # TODO: declare customer_id, total_cents and the customer relationship
    # Add the remaining attributes here.


def create_engine_for(url: str) -> Engine:
    """Create an engine that checks connections before using them (pre-ping).

    For every backend except SQLite also use a pool of 5 connections, no overflow and a
    10 second wait for a free connection. Creating an engine must not connect yet.
    """
    # TODO: the URL tells you the backend; pool options are create_engine keyword arguments
    raise NotImplementedError("P07.01 create_engine_for: not implemented yet")


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Return a sessionmaker bound to `engine` whose objects stay readable after commit."""
    # TODO: look at expire_on_commit
    raise NotImplementedError("P07.01 create_session_factory: not implemented yet")


def add_customer(
    factory: sessionmaker[Session], email: str, name: str, order_totals: list[int]
) -> int:
    """Insert a customer with one order per total, in one transaction, and return the id.

    Raises:
        sqlalchemy.exc.IntegrityError: if the email is already used.
    """
    # TODO: factory.begin() commits on success and rolls back on error
    raise NotImplementedError("P07.01 add_customer: not implemented yet")


def order_total_cents(factory: sessionmaker[Session], customer_id: int) -> int:
    """Return the sum of the customer's order totals (0 if there are none)."""
    # TODO: let the database do the sum; COALESCE turns NULL into 0
    raise NotImplementedError("P07.01 order_total_cents: not implemented yet")


def find_customer(factory: sessionmaker[Session], email: str) -> Customer | None:
    """Return the customer with `email`, with `orders` usable after the session is closed."""
    # TODO: select the entity and load the relationship eagerly
    raise NotImplementedError("P07.01 find_customer: not implemented yet")


if __name__ == "__main__":
    engine = create_engine_for("sqlite://")
    Base.metadata.create_all(engine)
    factory = create_session_factory(engine)
    customer_id = add_customer(factory, "ada@example.com", "Ada", [500, 250])
    print(order_total_cents(factory, customer_id))
