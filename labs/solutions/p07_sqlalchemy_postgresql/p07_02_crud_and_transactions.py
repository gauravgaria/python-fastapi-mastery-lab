"""P07.02: AsyncSession CRUD, flush, commit and rollback (reference solution)

Concept: changes are collected in the session. `flush` sends the SQL inside the current
transaction (so generated ids exist), `commit` makes it durable, `rollback` discards it.
`async with session.begin()` commits on success and rolls back on any exception.

Java/Spring comparison: `@Transactional` boundaries written explicitly; `flush` matches
`EntityManager.flush()`. There is no dirty-check across sessions and no lazy load in async code
without an explicit await.

Common mistakes: committing between the two halves of a transfer; believing flush commits;
sharing one AsyncSession between concurrent tasks.

Production note: lock rows in a consistent order (by id) to avoid deadlocks, and keep
transactions short.

Complexity: O(1) rows per operation.

Run the tests:
    uv run pytest tests/labs/p07/test_p07_02_crud_and_transactions.py --target=solutions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_02 --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p07_sqlalchemy_postgresql.p07_02_crud_and_transactions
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
    async with factory() as session, session.begin():
        account = Account(owner=owner, balance_cents=balance_cents)
        session.add(account)
        await session.flush()  # assigns the primary key
        account_id = account.id
    return account_id


async def _require(session: AsyncSession, account_id: int, lock: bool = False) -> Account:
    account = await session.get(Account, account_id, with_for_update=lock)
    if account is None:
        raise AccountNotFound(account_id)
    return account


async def get_balance(factory: SessionFactory, account_id: int) -> int:
    """Return the balance.

    Raises:
        AccountNotFound: for an unknown id.
    """
    async with factory() as session:
        return (await _require(session, account_id)).balance_cents


async def rename_account(factory: SessionFactory, account_id: int, owner: str) -> None:
    """Change the owner and commit. Raises AccountNotFound for an unknown id."""
    async with factory() as session, session.begin():
        (await _require(session, account_id)).owner = owner


async def delete_account(factory: SessionFactory, account_id: int) -> bool:
    """Delete the account. Return False if it did not exist."""
    async with factory() as session, session.begin():
        account = await session.get(Account, account_id)
        if account is None:
            return False
        await session.delete(account)
    return True


async def flush_then_rollback(factory: SessionFactory, owner: str) -> tuple[int, bool]:
    """Add an account, flush, roll back, and report what survived.

    Returns:
        (id assigned by the flush, whether a row with that id exists afterwards)
    """
    async with factory() as session:
        account = Account(owner=owner, balance_cents=0)
        session.add(account)
        await session.flush()
        account_id = account.id
        await session.rollback()
    async with factory() as session:
        return account_id, await session.get(Account, account_id) is not None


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
    if amount_cents <= 0 or source_id == target_id:
        raise ValueError("amount must be positive and accounts must differ")
    async with factory() as session, session.begin():
        # Locking in id order prevents two opposite transfers from deadlocking.
        locked = {
            account_id: await _require(session, account_id, lock=True)
            for account_id in sorted((source_id, target_id))
        }
        if locked[source_id].balance_cents < amount_cents:
            raise InsufficientFunds(source_id)
        locked[source_id].balance_cents -= amount_cents
        locked[target_id].balance_cents += amount_cents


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
