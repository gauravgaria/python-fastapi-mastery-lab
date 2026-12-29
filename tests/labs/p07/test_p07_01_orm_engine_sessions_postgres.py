import pytest

pytestmark = pytest.mark.postgres


def test_round_trip_on_postgresql(impl, pg_url):
    engine = impl.create_engine_for(pg_url)
    try:
        impl.Base.metadata.create_all(engine)
        factory = impl.create_session_factory(engine)
        customer_id = impl.add_customer(factory, "ada@example.com", "Ada", [500, 250])
        assert impl.order_total_cents(factory, customer_id) == 750
        assert len(impl.find_customer(factory, "ada@example.com").orders) == 2
    finally:
        engine.dispose()
