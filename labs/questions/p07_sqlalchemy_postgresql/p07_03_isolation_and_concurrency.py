"""P07.03: Isolation levels, concurrent updates and session safety

Difficulty: Advanced   Estimated time: 25 minutes
Concepts: lost update, optimistic version check, SELECT FOR UPDATE, isolation levels

Level 1 (syntax):   lock_wallet_statement
Level 2 (concept):  update_if_unchanged, add_with_lock
Level 3 (backend):  add_with_retry, read_twice, update_after_snapshot

`Wallet`, `create_wallet` and `read_wallet` are provided. Use one session per operation and per
thread. The last two functions describe PostgreSQL behaviour and are tested only there.

Run the tests:
    uv run pytest tests/labs/p07/test_p07_03_isolation_and_concurrency.py --target=questions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_03 --target=questions -v
Run this file:
    uv run python -m labs.questions.p07_sqlalchemy_postgresql.p07_03_isolation_and_concurrency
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
    # TODO: a Select has a method for row locks
    raise NotImplementedError("P07.03 lock_wallet_statement: not implemented yet")


def update_if_unchanged(
    factory: sessionmaker[Session], wallet_id: int, expected_version: int, new_balance: int
) -> bool:
    """Set the balance and increase the version only if the version still matches.

    Do it with a single UPDATE. Return True when a row was changed.
    """
    # TODO: put the version in the WHERE clause and check rowcount
    raise NotImplementedError("P07.03 update_if_unchanged: not implemented yet")


def add_with_lock(factory: sessionmaker[Session], wallet_id: int, amount: int) -> int:
    """Add `amount` while holding a row lock and return the new balance."""
    # TODO: read through lock_wallet_statement and change the object in the same transaction
    raise NotImplementedError("P07.03 add_with_lock: not implemented yet")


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
    # TODO: loop, re-reading fresh values on every attempt
    raise NotImplementedError("P07.03 add_with_retry: not implemented yet")


def read_twice(
    engine: Engine, wallet_id: int, isolation_level: str, between: Callable[[], None]
) -> tuple[int, int]:
    """In one transaction at `isolation_level`: read the balance, call `between()`, read it
    again from the database, and return both values.
    """
    # TODO: set the level on the connection; select the column so nothing is served from the session
    raise NotImplementedError("P07.03 read_twice: not implemented yet")


def update_after_snapshot(engine: Engine, wallet_id: int, between: Callable[[], None]) -> str:
    """In a REPEATABLE READ transaction: read the wallet, call `between()`, then add 1 to it.

    Returns:
        "updated" if the transaction committed, "serialization_failure" if PostgreSQL
        rejected it with SQLSTATE 40001. Other errors propagate.
    """
    # TODO: catch OperationalError and inspect error.orig.sqlstate
    raise NotImplementedError("P07.03 update_after_snapshot: not implemented yet")


if __name__ == "__main__":
    from sqlalchemy import create_engine

    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    factory = sessionmaker(engine)
    wallet_id = create_wallet(factory, 100)
    print(add_with_retry(factory, wallet_id, 25), add_with_lock(factory, wallet_id, 5))
