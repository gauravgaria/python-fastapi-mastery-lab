"""P07.04: N+1 queries, eager loading, indexes and pagination (reference solution)

Concept: lazy loading runs one query per parent when a relationship is first touched (1 + N).
`selectinload` fetches all children with one extra IN query, suited to collections;
`joinedload` adds a JOIN, suited to many-to-one. Offset pagination still reads and discards
skipped rows; keyset pagination seeks past the last seen key through an index.

Java/Spring comparison: Hibernate's N+1 problem, `@EntityGraph` / `JOIN FETCH`, `Pageable`
versus keyset (`ScrollPosition`).

Common mistakes: no ORDER BY with pagination; joinedload on large collections; assuming a
foreign key creates an index (PostgreSQL does not).

Production note: verify with EXPLAIN; every index slows writes.

Complexity: offset page O(offset + size); keyset page O(log n + size) with an index.

Run the tests:
    uv run pytest tests/labs/p07/test_p07_04_query_performance.py --target=solutions -v
PostgreSQL lane (see docs/roadmap/postgresql_setup.md):
    uv run pytest tests/labs/p07 -m postgres -k p07_04 --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p07_sqlalchemy_postgresql.p07_04_query_performance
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
    authors = session.scalars(select(Author).order_by(Author.id))
    return {author.name: [book.title for book in author.books] for author in authors}


def titles_by_author_eager(session: Session) -> dict[str, list[str]]:
    """Same result as the lazy version using exactly 2 statements."""
    statement = select(Author).options(selectinload(Author.books)).order_by(Author.id)
    return {
        author.name: [book.title for book in author.books] for author in session.scalars(statement)
    }


def book_author_pairs(session: Session) -> list[tuple[str, str]]:
    """Return (title, author name) ordered by book id using exactly 1 statement."""
    statement = select(Book).options(joinedload(Book.author)).order_by(Book.id)
    return [(book.title, book.author.name) for book in session.scalars(statement)]


def page_books(session: Session, page: int, size: int) -> list[str]:
    """Return the titles on 1-based `page` of `size` books ordered by id (offset pagination).

    Raises:
        ValueError: if page or size is below 1.
    """
    if page < 1 or size < 1:
        raise ValueError("page and size must be at least 1")
    statement = select(Book.title).order_by(Book.id).offset((page - 1) * size).limit(size)
    return list(session.scalars(statement))


def books_after(session: Session, after_id: int, limit: int) -> tuple[list[str], int | None]:
    """Keyset pagination: titles of up to `limit` books with id greater than `after_id`.

    Returns:
        (titles, cursor). The cursor is the last returned id when more books follow,
        otherwise None.
    """
    statement = (
        select(Book.id, Book.title).where(Book.id > after_id).order_by(Book.id).limit(limit + 1)
    )
    rows = session.execute(statement).all()
    page = rows[:limit]
    cursor = page[-1].id if len(rows) > limit else None
    return [row.title for row in page], cursor


def add_author_index(engine: Engine) -> None:
    """Create an index named "ix_books_author_id" on books.author_id if it does not exist."""
    index = Index("ix_books_author_id", Book.__table__.c.author_id)
    try:
        index.create(engine, checkfirst=True)
    finally:
        # Constructing an Index attaches it to the table metadata; detach to stay repeatable.
        Book.__table__.indexes.discard(index)


if __name__ == "__main__":
    from sqlalchemy import create_engine

    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Author(name="Ada", books=[Book(title="Notes"), Book(title="Engines")]))
        session.commit()
        print(titles_by_author_eager(session), books_after(session, 0, 1))
