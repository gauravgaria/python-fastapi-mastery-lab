import asyncio

import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


@pytest.fixture
def run(impl, tmp_path):
    """Run `scenario(factory)` against a fresh SQLite database."""

    def runner(scenario):
        async def main():
            engine = create_async_engine(f"sqlite+aiosqlite:///{tmp_path / 'lab.db'}")
            try:
                async with engine.begin() as connection:
                    await connection.run_sync(impl.Base.metadata.create_all)
                return await scenario(async_sessionmaker(engine, expire_on_commit=False))
            finally:
                await engine.dispose()

        return asyncio.run(main())

    return runner


def test_create_read_rename_delete(impl, run):
    async def scenario(factory):
        account_id = await impl.create_account(factory, "ada", 100)
        assert await impl.get_balance(factory, account_id) == 100
        await impl.rename_account(factory, account_id, "Ada L")
        async with factory() as session:
            assert (await session.get(impl.Account, account_id)).owner == "Ada L"
        assert await impl.delete_account(factory, account_id) is True
        assert await impl.delete_account(factory, account_id) is False
        with pytest.raises(impl.AccountNotFound):
            await impl.get_balance(factory, account_id)
        with pytest.raises(impl.AccountNotFound):
            await impl.rename_account(factory, account_id, "x")

    run(scenario)


def test_flush_assigns_id_but_rollback_discards(impl, run):
    async def scenario(factory):
        account_id, exists = await impl.flush_then_rollback(factory, "ghost")
        assert isinstance(account_id, int)
        assert exists is False

    run(scenario)


def test_transfer(impl, run):
    async def scenario(factory):
        source = await impl.create_account(factory, "a", 100)
        target = await impl.create_account(factory, "b", 0)
        await impl.transfer(factory, source, target, 40)
        assert await impl.get_balance(factory, source) == 60
        assert await impl.get_balance(factory, target) == 40

        with pytest.raises(impl.InsufficientFunds):
            await impl.transfer(factory, source, target, 61)
        with pytest.raises(impl.AccountNotFound):
            await impl.transfer(factory, source, 999, 1)
        for bad in [(source, target, 0), (source, target, -5), (source, source, 1)]:
            with pytest.raises(ValueError):
                await impl.transfer(factory, *bad)
        assert await impl.get_balance(factory, source) == 60
        assert await impl.get_balance(factory, target) == 40

    run(scenario)
