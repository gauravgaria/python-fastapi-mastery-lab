"""P07.03: Isolation levels, concurrent updates and session safety (reference solution)

Concept: two transactions that read a value and write it back can silently lose one update.
Pessimistic locking (`FOR UPDATE`) makes the second wait; optimistic locking adds a version to
the WHERE clause and retries when no row matched. In PostgreSQL, READ COMMITTED (default)
takes a new snapshot per statement; REPEATABLE READ keeps one snapshot per transaction and
raises a serialization failure (SQLSTATE 40001) on a conflicting update.

Java/Spring comparison: `@Version` and `OptimisticLockException`,
`@Lock(PESSIMISTIC_WRITE)`, `@Transactional(isolation = ...)`. SQLAlchemy's
`version_id_col` automates the version check.

Common mistakes: retrying inside the same stale transaction; assuming READ COMMITTED prevents
lost updates; sharing a Session across threads.

Production note: retries must be bounded and the whole transaction repeated. A single
`UPDATE ... SET balance = balance + :amount` is often the best solution of all.

Complexity: O(1) per attempt.

Run the tests:
    uv run pytest tests/labs/p07/test_p07_03_isolation_and_concurrency.py --target=solutions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_03 --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p07_sqlalchemy_postgresql.p07_03_isolation_and_concurrency
"""

from collections.abc import Callable

from sqlalchemy import Engine, Select, select, update
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker


class Base(DeclarativeBase):
    pass


class Wallet(Base):
    __tablename__ = "wallets"

    id: Mapped[int] = mapped_column(primary_key=True)
    balance: Mapped[int]
    version: Mapped[int] = mapped_column(default=0)


class ConcurrentUpdateError(Exception):
    pass


def create_wallet(factory: sessionmaker[Session], balance: int) -> int:
    """Insert a wallet and return its id (provided)."""
    with factory.begin() as session:
        wallet = Wallet(balance=balance)
        session.add(wallet)
        session.flush()
        return wallet.id


def read_wallet(factory: sessionmaker[Session], wallet_id: int) -> tuple[int, int]:
    """Return (balance, version) from a fresh session (provided)."""
    with factory() as session:
        wallet = session.get_one(Wallet, wallet_id)
        return wallet.balance, wallet.version


def lock_wallet_statement(wallet_id: int) -> Select[tuple[Wallet]]:
    """Return a SELECT for the wallet that locks its row until the transaction ends."""
    return select(Wallet).where(Wallet.id == wallet_id).with_for_update()


def update_if_unchanged(
    factory: sessionmaker[Session], wallet_id: int, expected_version: int, new_balance: int
) -> bool:
    """Set the balance and increase the version only if the version still matches.

    Do it with a single UPDATE. Return True when a row was changed.
    """
    statement = (
        update(Wallet)
        .where(Wallet.id == wallet_id, Wallet.version == expected_version)
        .values(balance=new_balance, version=Wallet.version + 1)
    )
    with factory.begin() as session:
        return session.execute(statement).rowcount == 1


def add_with_lock(factory: sessionmaker[Session], wallet_id: int, amount: int) -> int:
    """Add `amount` while holding a row lock and return the new balance."""
    with factory.begin() as session:
        wallet = session.scalars(lock_wallet_statement(wallet_id)).one()
        wallet.balance += amount
        wallet.version += 1
        return wallet.balance


def add_with_retry(
    factory: sessionmaker[Session],
    wallet_id: int,
    amount: int,
    *,
    max_attempts: int = 3,
    before_write: Callable[[], None] = lambda: None,
) -> int:
    """Add `amount` using optimistic locking and return the new balance.

    Each attempt reads balance and version, calls `before_write()`, then calls
    update_if_unchanged.

    Raises:
        ConcurrentUpdateError: when all attempts lost the race.
    """
    for _ in range(max_attempts):
        balance, version = read_wallet(factory, wallet_id)
        before_write()
        if update_if_unchanged(factory, wallet_id, version, balance + amount):
            return balance + amount
    raise ConcurrentUpdateError(f"wallet {wallet_id} kept changing")


def read_twice(
    engine: Engine, wallet_id: int, isolation_level: str, between: Callable[[], None]
) -> tuple[int, int]:
    """In one transaction at `isolation_level`: read the balance, call `between()`, read it
    again from the database, and return both values.
    """
    statement = select(Wallet.balance).where(Wallet.id == wallet_id)
    isolated = engine.execution_options(isolation_level=isolation_level)
    with isolated.connect() as connection, connection.begin():
        first = connection.scalar(statement)
        between()
        return first, connection.scalar(statement)


def update_after_snapshot(engine: Engine, wallet_id: int, between: Callable[[], None]) -> str:
    """In a REPEATABLE READ transaction: read the wallet, call `between()`, then add 1 to it.

    Returns:
        "updated" if the transaction committed, "serialization_failure" if PostgreSQL
        rejected it with SQLSTATE 40001. Other errors propagate.
    """
    isolated = engine.execution_options(isolation_level="REPEATABLE READ")
    try:
        with isolated.connect() as connection, connection.begin():
            connection.scalar(select(Wallet.balance).where(Wallet.id == wallet_id))
            between()
            connection.execute(
                update(Wallet).where(Wallet.id == wallet_id).values(balance=Wallet.balance + 1)
            )
    except OperationalError as error:
        if getattr(error.orig, "sqlstate", None) != "40001":
            raise
        return "serialization_failure"
    return "updated"


if __name__ == "__main__":
    from sqlalchemy import create_engine

    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    factory = sessionmaker(engine)
    wallet_id = create_wallet(factory, 100)
    print(add_with_retry(factory, wallet_id, 25), add_with_lock(factory, wallet_id, 5))
