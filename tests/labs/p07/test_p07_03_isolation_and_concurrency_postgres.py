from concurrent.futures import ThreadPoolExecutor

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

pytestmark = pytest.mark.postgres


@pytest.fixture
def database(impl, pg_url):
    engine = create_engine(pg_url, pool_size=10)
    impl.Base.metadata.create_all(engine)
    yield engine, sessionmaker(engine)
    engine.dispose()


@pytest.mark.parametrize("operation", ["add_with_lock", "add_with_retry"])
def test_concurrent_additions_are_not_lost(impl, database, operation):
    _, factory = database
    wallet_id = impl.create_wallet(factory, 0)
    add = getattr(impl, operation)
    options = {"max_attempts": 100} if operation == "add_with_retry" else {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda _: add(factory, wallet_id, 1, **options), range(40)))
    assert impl.read_wallet(factory, wallet_id)[0] == 40


@pytest.mark.parametrize(
    ("level", "expected"), [("READ COMMITTED", (100, 150)), ("REPEATABLE READ", (100, 100))]
)
def test_read_twice(impl, database, level, expected):
    engine, factory = database
    wallet_id = impl.create_wallet(factory, 100)

    def commit_elsewhere():
        with factory.begin() as session:
            session.get(impl.Wallet, wallet_id).balance = 150

    assert impl.read_twice(engine, wallet_id, level, commit_elsewhere) == expected


def test_repeatable_read_rejects_a_conflicting_update(impl, database):
    engine, factory = database
    wallet_id = impl.create_wallet(factory, 100)

    def commit_elsewhere():
        with factory.begin() as session:
            session.get(impl.Wallet, wallet_id).balance = 150

    outcome = impl.update_after_snapshot(engine, wallet_id, commit_elsewhere)
    assert outcome == "serialization_failure"
    assert impl.read_wallet(factory, wallet_id)[0] == 150
    assert impl.update_after_snapshot(engine, wallet_id, lambda: None) == "updated"
    assert impl.read_wallet(factory, wallet_id)[0] == 151
