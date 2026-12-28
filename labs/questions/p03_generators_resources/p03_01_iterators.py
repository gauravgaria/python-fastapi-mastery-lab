"""P03.01: Iterables and iterators

Difficulty: Beginner   Estimated time: 15 minutes
Concepts: __iter__, __next__, StopIteration, iterable vs iterator, lazy pagination

Level 1 (syntax):   Countdown (an iterator)
Level 2 (concept):  Playlist and PlaylistIterator (a reusable iterable)
Level 3 (backend):  PagedResults (fetch pages only when needed)

Write the protocol methods yourself; do not use `yield` in this exercise.
Edge cases: empty sources, iterating twice, calling next() on an exhausted iterator.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_01_iterators.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p03_generators_resources.p03_01_iterators
"""

from collections.abc import Callable


class Countdown:
    """Iterator over start, start - 1, ..., 1. Once exhausted it stays exhausted."""

    def __init__(self, start: int) -> None:
        # TODO: remember where you are
        raise NotImplementedError("P03.01 __init__: not implemented yet")

    def __iter__(self) -> "Countdown":
        # TODO: an iterator returns itself
        raise NotImplementedError("P03.01 __iter__: not implemented yet")

    def __next__(self) -> int:
        # TODO: raise StopIteration when done, otherwise return and move on
        raise NotImplementedError("P03.01 __next__: not implemented yet")


class PlaylistIterator:
    """Walks over a list of songs, keeping its own position."""

    def __init__(self, songs: list[str]) -> None:
        # TODO: store the songs and a position
        raise NotImplementedError("P03.01 __init__: not implemented yet")

    def __iter__(self) -> "PlaylistIterator":
        # TODO: an iterator returns itself
        raise NotImplementedError("P03.01 __iter__: not implemented yet")

    def __next__(self) -> str:
        # TODO: return the song at the position or raise StopIteration
        raise NotImplementedError("P03.01 __next__: not implemented yet")


class Playlist:
    """A reusable iterable of songs: every loop starts from the beginning."""

    def __init__(self, songs: list[str]) -> None:
        # TODO: keep a private copy of the list
        raise NotImplementedError("P03.01 __init__: not implemented yet")

    def __iter__(self) -> PlaylistIterator:
        # TODO: hand out a new iterator each time
        raise NotImplementedError("P03.01 __iter__: not implemented yet")


class PagedResults:
    """Iterator over all items of a paged source.

    `fetch_page(number)` returns the items of page 0, 1, 2, ...; an empty list means there are
    no more pages. A page must be fetched only when its first item is requested, and nothing is
    fetched again after the end.
    """

    def __init__(self, fetch_page: Callable[[int], list[str]]) -> None:
        # TODO: do not fetch anything here
        raise NotImplementedError("P03.01 __init__: not implemented yet")

    def __iter__(self) -> "PagedResults":
        # TODO: an iterator returns itself
        raise NotImplementedError("P03.01 __iter__: not implemented yet")

    def __next__(self) -> str:
        # TODO: refill the buffer only when it is used up
        raise NotImplementedError("P03.01 __next__: not implemented yet")


if __name__ == "__main__":
    print(list(Countdown(3)))
    print(list(Playlist(["a", "b"])))
