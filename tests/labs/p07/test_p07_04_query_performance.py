from contextlib import contextmanager

import pytest
from sqlalchemy import create_engine, event, inspect
from sqlalchemy.orm import Session


@contextmanager
def counted_statements(engine):
    statements = []

    def record(conn, cursor, statement, parameters, context, executemany):
        statements.append(statement)

    event.listen(engine, "before_cursor_execute", record)
    try:
        yield statements
    finally:
        event.remove(engine, "before_cursor_execute", record)


@pytest.fixture
def engine(impl, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'lab.db'}")
    impl.Base.metadata.create_all(engine)
    with Session(engine) as session:
        for name in ("ann", "ben", "cat"):
            books = [impl.Book(title=f"{name}-{n}") for n in (1, 2)]
            session.add(impl.Author(name=name, books=books))
            session.flush()
        session.commit()
    yield engine
    engine.dispose()


EXPECTED = {name: [f"{name}-1", f"{name}-2"] for name in ("ann", "ben", "cat")}


@pytest.mark.parametrize(("function", "count"), [("lazy", 4), ("eager", 2)])
def test_titles_by_author_statement_count(impl, engine, function, count):
    with Session(engine) as session, counted_statements(engine) as statements:
        assert getattr(impl, f"titles_by_author_{function}")(session) == EXPECTED
    assert len(statements) == count


def test_book_author_pairs_single_statement(impl, engine):
    with Session(engine) as session, counted_statements(engine) as statements:
        pairs = impl.book_author_pairs(session)
    assert pairs[:3] == [("ann-1", "ann"), ("ann-2", "ann"), ("ben-1", "ben")]
    assert len(pairs) == 6
    assert len(statements) == 1


def test_offset_pagination(impl, engine):
    with Session(engine) as session:
        assert impl.page_books(session, 2, 4) == ["cat-1", "cat-2"]
        assert impl.page_books(session, 3, 4) == []
        for page, size in [(0, 1), (1, 0)]:
            with pytest.raises(ValueError):
                impl.page_books(session, page, size)


def test_keyset_pagination(impl, engine):
    with Session(engine) as session:
        first, cursor = impl.books_after(session, 0, 4)
        assert (first, cursor) == (["ann-1", "ann-2", "ben-1", "ben-2"], 4)
        assert impl.books_after(session, cursor, 4) == (["cat-1", "cat-2"], None)
        assert impl.books_after(session, 4, 2) == (["cat-1", "cat-2"], None)


def test_add_author_index_is_repeatable(impl, engine):
    assert inspect(engine).get_indexes("books") == []
    impl.add_author_index(engine)
    impl.add_author_index(engine)
    [index] = inspect(engine).get_indexes("books")
    assert (index["name"], index["column_names"]) == ("ix_books_author_id", ["author_id"])
