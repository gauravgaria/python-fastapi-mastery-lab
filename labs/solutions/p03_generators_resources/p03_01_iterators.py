"""P03.01: Iterables and iterators (reference solution)

Concept: `for x in obj` calls `iter(obj)` once, then `next()` until StopIteration. An iterable
returns a fresh iterator from `__iter__`; an iterator returns itself and is consumed by use.

Java/Spring comparison: `Iterable` / `Iterator`, except that there is no `hasNext()`: the end is
signalled by raising StopIteration. PagedResults is like paging through a Spring Data `Slice`.

Common mistakes: making a collection its own iterator, so it can be traversed only once;
continuing to return values after StopIteration has been raised.

Production note: lazy paging keeps memory flat, but the data may change between pages.

Complexity: each step is O(1) amortised; PagedResults holds at most one page in memory.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_01_iterators.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p03_generators_resources.p03_01_iterators
"""

from collections.abc import Callable


class Countdown:
    """Iterator over start, start - 1, ..., 1. Once exhausted it stays exhausted."""

    def __init__(self, start: int) -> None:
        self._current = start

    def __iter__(self) -> "Countdown":
        return self

    def __next__(self) -> int:
        if self._current <= 0:
            raise StopIteration
        value = self._current
        self._current -= 1
        return value


class PlaylistIterator:
    """Walks over a list of songs, keeping its own position."""

    def __init__(self, songs: list[str]) -> None:
        self._songs = songs
        self._index = 0

    def __iter__(self) -> "PlaylistIterator":
        return self

    def __next__(self) -> str:
        if self._index >= len(self._songs):
            raise StopIteration
        song = self._songs[self._index]
        self._index += 1
        return song


class Playlist:
    """A reusable iterable of songs: every loop starts from the beginning."""

    def __init__(self, songs: list[str]) -> None:
        self._songs = list(songs)

    def __iter__(self) -> PlaylistIterator:
        return PlaylistIterator(self._songs)


class PagedResults:
    """Iterator over all items of a paged source.

    `fetch_page(number)` returns the items of page 0, 1, 2, ...; an empty list means there are
    no more pages. A page must be fetched only when its first item is requested, and nothing is
    fetched again after the end.
    """

    def __init__(self, fetch_page: Callable[[int], list[str]]) -> None:
        self._fetch_page = fetch_page
        self._page_number = 0
        self._buffer: list[str] = []
        self._position = 0
        self._finished = False

    def __iter__(self) -> "PagedResults":
        return self

    def __next__(self) -> str:
        if self._position >= len(self._buffer):
            if self._finished:
                raise StopIteration
            self._buffer = self._fetch_page(self._page_number)
            self._page_number += 1
            self._position = 0
            if not self._buffer:
                self._finished = True
                raise StopIteration
        item = self._buffer[self._position]
        self._position += 1
        return item


if __name__ == "__main__":
    print(list(Countdown(3)))
    print(list(Playlist(["a", "b"])))
