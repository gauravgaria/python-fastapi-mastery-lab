"""PostgreSQL lane: each test gets its own schema in the database named by LAB_POSTGRES_URL."""

import os
from collections.abc import Iterator
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, make_url, text


@pytest.fixture
def pg_url() -> Iterator[str]:
    """A URL whose search_path is a throwaway schema, dropped after the test."""
    base = os.environ.get("LAB_POSTGRES_URL")
    if not base:
        pytest.skip("PostgreSQL lane not run: LAB_POSTGRES_URL is not set")
    schema = f"lab_test_{uuid4().hex}"
    admin = create_engine(base)
    with admin.begin() as connection:
        connection.execute(text(f'CREATE SCHEMA "{schema}"'))
    # The timeouts turn a deadlock or forgotten transaction into an error instead of a hang.
    options = f"-csearch_path={schema} -clock_timeout=10000 -cstatement_timeout=20000"
    try:
        yield (
            make_url(base)
            .update_query_dict({"options": options})
            .render_as_string(hide_password=False)
        )
    finally:
        with admin.begin() as connection:
            connection.execute(text("SET LOCAL lock_timeout = '10s'"))
            connection.execute(text(f'DROP SCHEMA "{schema}" CASCADE'))
        admin.dispose()
