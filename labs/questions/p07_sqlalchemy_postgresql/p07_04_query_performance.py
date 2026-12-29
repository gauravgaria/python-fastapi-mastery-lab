"""P07.04: N+1 queries, eager loading, indexes and pagination

Difficulty: Advanced   Estimated time: 25 minutes
Concepts: lazy loading, selectinload, joinedload, Index, offset and keyset pagination

Models are provided. Tests count the SQL statements your functions send.

Level 1 (syntax):   titles_by_author_lazy (deliberately N+1)
Level 2 (concept):  titles_by_author_eager (2 statements), book_author_pairs (1 statement)
Level 3 (backend):  page_books, books_after, add_author_index (name "ix_books_author_id")

Run the tests:
    uv run pytest tests/labs/p07/test_p07_04_query_performance.py --target=questions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_04 --target=questions -v
Run this file:
    uv run python -m labs.questions.p07_sqlalchemy_postgresql.p07_04_query_performance
"""

from sqlalchemy import Engine, ForeignKey, Index, String, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    joinedload,
    mapped_column,
    relationship,
    selectinload,
)


class Base(DeclarativeBase):
    pass


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    books: Mapped[list["Book"]] = relationship(back_populates="author", order_by="Book.id")


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    author: Mapped[Author] = relationship(back_populates="books")


def titles_by_author_lazy(session: Session) -> dict[str, list[str]]:
    """Map author name to book titles, relying on lazy loading (1 + number of authors)."""
    # TODO: select the authors, then touch author.books
    raise NotImplementedError("P07.04 titles_by_author_lazy: not implemented yet")


def titles_by_author_eager(session: Session) -> dict[str, list[str]]:
    """Same result as the lazy version using exactly 2 statements."""
    # TODO: load the collections with a loader option
    raise NotImplementedError("P07.04 titles_by_author_eager: not implemented yet")


def book_author_pairs(session: Session) -> list[tuple[str, str]]:
    """Return (title, author name) ordered by book id using exactly 1 statement."""
    # TODO: a many-to-one relationship is a good fit for a JOIN
    raise NotImplementedError("P07.04 book_author_pairs: not implemented yet")


def page_books(session: Session, page: int, size: int) -> list[str]:
    """Return the titles on 1-based `page` of `size` books ordered by id (offset pagination).

    Raises:
        ValueError: if page or size is below 1.
    """
    # TODO: order, offset, limit
    raise NotImplementedError("P07.04 page_books: not implemented yet")


def books_after(session: Session, after_id: int, limit: int) -> tuple[list[str], int | None]:
    """Keyset pagination: titles of up to `limit` books with id greater than `after_id`.

    Returns:
        (titles, cursor). The cursor is the last returned id when more books follow,
        otherwise None.
    """
    # TODO: fetch one row more than needed to know whether another page exists
    raise NotImplementedError("P07.04 books_after: not implemented yet")


def add_author_index(engine: Engine) -> None:
    """Create an index named "ix_books_author_id" on books.author_id if it does not exist."""
    # TODO: build an Index object and create it with checkfirst
    raise NotImplementedError("P07.04 add_author_index: not implemented yet")


if __name__ == "__main__":
    from sqlalchemy import create_engine

    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Author(name="Ada", books=[Book(title="Notes"), Book(title="Engines")]))
        session.commit()
        print(titles_by_author_eager(session), books_after(session, 0, 1))
