import asyncio

import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

pytestmark = pytest.mark.postgres


def test_concurrent_transfers_stay_exact(impl, pg_url):
    async def scenario():
        engine = create_async_engine(pg_url, pool_size=10)
        try:
            async with engine.begin() as connection:
                await connection.run_sync(impl.Base.metadata.create_all)
            factory = async_sessionmaker(engine, expire_on_commit=False)
            first = await impl.create_account(factory, "a", 1_000)
            second = await impl.create_account(factory, "b", 1_000)
            # Opposite directions at once: lost updates or deadlocks would show here.
            await asyncio.gather(
                *(impl.transfer(factory, first, second, 10) for _ in range(20)),
                *(impl.transfer(factory, second, first, 5) for _ in range(20)),
            )
            return (
                await impl.get_balance(factory, first),
                await impl.get_balance(factory, second),
            )
        finally:
            await engine.dispose()

    assert asyncio.run(scenario()) == (900, 1_100)
