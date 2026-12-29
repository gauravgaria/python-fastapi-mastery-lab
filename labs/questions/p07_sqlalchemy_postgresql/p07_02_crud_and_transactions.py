"""P07.02: AsyncSession CRUD, flush, commit and rollback

Difficulty: Intermediate   Estimated time: 25 minutes
Concepts: AsyncSession, session.begin, flush, commit, rollback, atomic transfer

Level 1 (syntax):   create_account, get_balance
Level 2 (concept):  rename_account, delete_account, flush_then_rollback
Level 3 (backend):  transfer (all or nothing)

The `Account` model is provided. Portable tests use SQLite through aiosqlite; the PostgreSQL
test runs concurrent transfers, where row locking (`with_for_update`) matters.

Run the tests:
    uv run pytest tests/labs/p07/test_p07_02_crud_and_transactions.py --target=questions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_02 --target=questions -v
Run this file:
    uv run python -m labs.questions.p07_sqlalchemy_postgresql.p07_02_crud_and_transactions
"""

from sqlalchemy import CheckConstraint, String
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

type SessionFactory = async_sessionmaker[AsyncSession]


class Base(DeclarativeBase):
    pass


class Account(Base):
    __tablename__ = "accounts"
    __table_args__ = (CheckConstraint("balance_cents >= 0", name="balance_not_negative"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    owner: Mapped[str] = mapped_column(String(100))
    balance_cents: Mapped[int]


class AccountNotFound(LookupError):
    pass


class InsufficientFunds(Exception):
    pass


async def create_account(factory: SessionFactory, owner: str, balance_cents: int) -> int:
    """Insert an account, commit, and return its id."""
    # TODO: add inside a transaction block
    raise NotImplementedError("P07.02 create_account: not implemented yet")


async def get_balance(factory: SessionFactory, account_id: int) -> int:
    """Return the balance.

    Raises:
        AccountNotFound: for an unknown id.
    """
    # TODO: session.get loads by primary key
    raise NotImplementedError("P07.02 get_balance: not implemented yet")


async def rename_account(factory: SessionFactory, account_id: int, owner: str) -> None:
    """Change the owner and commit. Raises AccountNotFound for an unknown id."""
    # TODO: load, assign, let the transaction block commit
    raise NotImplementedError("P07.02 rename_account: not implemented yet")


async def delete_account(factory: SessionFactory, account_id: int) -> bool:
    """Delete the account. Return False if it did not exist."""
    # TODO: load first, then session.delete
    raise NotImplementedError("P07.02 delete_account: not implemented yet")


async def flush_then_rollback(factory: SessionFactory, owner: str) -> tuple[int, bool]:
    """Add an account, flush, roll back, and report what survived.

    Returns:
        (id assigned by the flush, whether a row with that id exists afterwards)
    """
    # TODO: call flush and rollback yourself, then look the id up in a new session
    raise NotImplementedError("P07.02 flush_then_rollback: not implemented yet")


async def transfer(
    factory: SessionFactory, source_id: int, target_id: int, amount_cents: int
) -> None:
    """Move money from one account to another atomically.

    Must stay exact when many transfers run at the same time on PostgreSQL.

    Raises:
        ValueError: if the amount is not positive or both ids are the same.
        AccountNotFound: if either account does not exist.
        InsufficientFunds: if the source balance is too low.
    """
    # TODO: one transaction; lock both rows before reading balances
    raise NotImplementedError("P07.02 transfer: not implemented yet")


if __name__ == "__main__":
    import asyncio

    from sqlalchemy.ext.asyncio import create_async_engine

    async def main() -> None:
        engine = create_async_engine("sqlite+aiosqlite://")
        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)
        factory = async_sessionmaker(engine, expire_on_commit=False)
        first = await create_account(factory, "ada", 100)
        second = await create_account(factory, "bo", 0)
        await transfer(factory, first, second, 40)
        print(await get_balance(factory, first), await get_balance(factory, second))
        await engine.dispose()

    asyncio.run(main())
