import pytest
from sqlalchemy import create_engine
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import sessionmaker


@pytest.fixture
def factory(impl, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'lab.db'}")
    impl.Base.metadata.create_all(engine)
    yield sessionmaker(engine)
    engine.dispose()


def test_lock_statement_uses_for_update(impl):
    sql = str(impl.lock_wallet_statement(1).compile(dialect=postgresql.dialect()))
    assert sql.rstrip().endswith("FOR UPDATE")


def test_update_if_unchanged(impl, factory):
    wallet_id = impl.create_wallet(factory, 10)
    assert impl.update_if_unchanged(factory, wallet_id, 0, 20) is True
    assert impl.update_if_unchanged(factory, wallet_id, 0, 30) is False
    assert impl.read_wallet(factory, wallet_id) == (20, 1)


def test_add_with_lock(impl, factory):
    wallet_id = impl.create_wallet(factory, 10)
    assert impl.add_with_lock(factory, wallet_id, 5) == 15
    assert impl.read_wallet(factory, wallet_id)[0] == 15


def test_add_with_retry_recovers_from_a_conflict(impl, factory):
    wallet_id = impl.create_wallet(factory, 10)
    attempts = []

    def competing_write():
        attempts.append(None)
        if len(attempts) == 1:
            balance, version = impl.read_wallet(factory, wallet_id)
            impl.update_if_unchanged(factory, wallet_id, version, balance + 100)

    assert impl.add_with_retry(factory, wallet_id, 5, before_write=competing_write) == 115
    assert len(attempts) == 2


def test_add_with_retry_gives_up(impl, factory):
    wallet_id = impl.create_wallet(factory, 0)

    def always_compete():
        balance, version = impl.read_wallet(factory, wallet_id)
        impl.update_if_unchanged(factory, wallet_id, version, balance + 1)

    with pytest.raises(impl.ConcurrentUpdateError):
        impl.add_with_retry(factory, wallet_id, 5, max_attempts=2, before_write=always_compete)
    assert impl.read_wallet(factory, wallet_id)[0] == 2
