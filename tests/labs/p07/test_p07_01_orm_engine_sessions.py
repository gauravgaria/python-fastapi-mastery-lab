import pytest
from sqlalchemy import create_engine, inspect
from sqlalchemy.exc import IntegrityError


@pytest.fixture
def factory(impl, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'lab.db'}")
    impl.Base.metadata.create_all(engine)
    yield impl.create_session_factory(engine)
    engine.dispose()


def test_schema(impl):
    customers = impl.Base.metadata.tables["customers"]
    orders = impl.Base.metadata.tables["orders"]
    assert set(customers.columns.keys()) == {"id", "email", "name"}
    assert set(orders.columns.keys()) == {"id", "customer_id", "total_cents"}
    assert customers.columns["email"].unique
    assert (customers.columns["email"].type.length, customers.columns["name"].type.length) == (
        255,
        100,
    )
    [foreign_key] = orders.foreign_keys
    assert foreign_key.target_fullname == "customers.id"


def test_engine_pool_settings(impl):
    engine = impl.create_engine_for("postgresql+psycopg://lab@localhost:1/lab")  # never connects
    assert engine.pool.size() == 5
    assert engine.pool.timeout() == 10
    engine.dispose()
    sqlite_engine = impl.create_engine_for("sqlite://")
    assert inspect(sqlite_engine).get_table_names() == []
    sqlite_engine.dispose()


def test_add_find_and_total(impl, factory):
    customer_id = impl.add_customer(factory, "ada@example.com", "Ada", [500, 250])
    assert impl.order_total_cents(factory, customer_id) == 750
    assert impl.order_total_cents(factory, customer_id + 1) == 0
    found = impl.find_customer(factory, "ada@example.com")
    assert sorted(order.total_cents for order in found.orders) == [250, 500]
    assert impl.find_customer(factory, "missing@example.com") is None


def test_duplicate_email_is_rejected_atomically(impl, factory):
    first = impl.add_customer(factory, "ada@example.com", "Ada", [1])
    with pytest.raises(IntegrityError):
        impl.add_customer(factory, "ada@example.com", "Other", [99])
    assert impl.order_total_cents(factory, first) == 1


def test_deleting_a_customer_deletes_orders(impl, factory):
    customer_id = impl.add_customer(factory, "ada@example.com", "Ada", [500])
    with factory.begin() as session:
        session.delete(session.get(impl.Customer, customer_id))
    assert impl.order_total_cents(factory, customer_id) == 0
