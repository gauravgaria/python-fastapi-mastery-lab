import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

pytestmark = pytest.mark.postgres


def test_index_is_usable_by_the_postgresql_planner(impl, pg_url):
    engine = create_engine(pg_url)
    try:
        impl.Base.metadata.create_all(engine)
        with Session(engine) as session:
            session.add(impl.Author(name="ann", books=[impl.Book(title="one")]))
            session.commit()
            assert impl.titles_by_author_eager(session) == {"ann": ["one"]}
        impl.add_author_index(engine)
        with engine.begin() as connection:
            # A tiny table would be scanned anyway, so ask the planner to avoid that.
            connection.execute(text("SET LOCAL enable_seqscan = off"))
            plan = connection.scalars(text("EXPLAIN SELECT * FROM books WHERE author_id = 1"))
            assert "ix_books_author_id" in "\n".join(plan)
    finally:
        engine.dispose()
