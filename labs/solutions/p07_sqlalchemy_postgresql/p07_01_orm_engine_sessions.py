"""P07.01: ORM models, Engine, connection pool and sessions (reference solution)

Concept: the Engine owns a pool of database connections and is created once per process. A
Session is a short-lived unit of work holding an identity map; it borrows a connection when
needed. `Mapped[...]` annotations declare columns, `relationship` navigates between objects.

Java/Spring comparison: Engine + pool ~ DataSource with HikariCP; Session ~ EntityManager;
sessionmaker ~ EntityManagerFactory. SQLAlchemy has no automatic transaction proxy.

Common mistakes: one global session; an engine per request; reading a lazy relationship after
the session closed (DetachedInstanceError).

Production note: total connections = processes x (pool_size + max_overflow).

Complexity: the sum runs in the database, O(k) in the customer's orders.

Run the tests:
    uv run pytest tests/labs/p07/test_p07_01_orm_engine_sessions.py --target=solutions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_01 --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p07_sqlalchemy_postgresql.p07_01_orm_engine_sessions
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
    email: Mapped[str] = mapped_column(String(255), unique=True)
    name: Mapped[str] = mapped_column(String(100))
    orders: Mapped[list["Order"]] = relationship(
        back_populates="customer", cascade="all, delete-orphan"
    )


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))
    total_cents: Mapped[int]
    customer: Mapped[Customer] = relationship(back_populates="orders")


def create_engine_for(url: str) -> Engine:
    """Create an engine that checks connections before using them (pre-ping).

    For every backend except SQLite also use a pool of 5 connections, no overflow and a
    10 second wait for a free connection. Creating an engine must not connect yet.
    """
    options: dict[str, object] = {"pool_pre_ping": True}
    if not url.startswith("sqlite"):
        options |= {"pool_size": 5, "max_overflow": 0, "pool_timeout": 10}
    return create_engine(url, **options)


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Return a sessionmaker bound to `engine` whose objects stay readable after commit."""
    return sessionmaker(engine, expire_on_commit=False)


def add_customer(
    factory: sessionmaker[Session], email: str, name: str, order_totals: list[int]
) -> int:
    """Insert a customer with one order per total, in one transaction, and return the id.

    Raises:
        sqlalchemy.exc.IntegrityError: if the email is already used.
    """
    with factory.begin() as session:
        customer = Customer(email=email, name=name)
        customer.orders = [Order(total_cents=total) for total in order_totals]
        session.add(customer)
    return customer.id


def order_total_cents(factory: sessionmaker[Session], customer_id: int) -> int:
    """Return the sum of the customer's order totals (0 if there are none)."""
    statement = select(func.coalesce(func.sum(Order.total_cents), 0)).where(
        Order.customer_id == customer_id
    )
    with factory() as session:
        return session.scalar(statement)


def find_customer(factory: sessionmaker[Session], email: str) -> Customer | None:
    """Return the customer with `email`, with `orders` usable after the session is closed."""
    statement = (
        select(Customer).where(Customer.email == email).options(selectinload(Customer.orders))
    )
    with factory() as session:
        return session.scalar(statement)


if __name__ == "__main__":
    engine = create_engine_for("sqlite://")
    Base.metadata.create_all(engine)
    factory = create_session_factory(engine)
    customer_id = add_customer(factory, "ada@example.com", "Ada", [500, 250])
    print(order_total_cents(factory, customer_id))
