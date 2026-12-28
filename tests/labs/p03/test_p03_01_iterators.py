import pytest


def test_countdown(impl):
    countdown = impl.Countdown(3)
    assert iter(countdown) is countdown
    assert list(countdown) == [3, 2, 1]
    with pytest.raises(StopIteration):
        next(countdown)
    assert list(impl.Countdown(0)) == []


def test_playlist_is_reusable(impl):
    songs = ["a", "b"]
    playlist = impl.Playlist(songs)
    songs.append("c")
    assert list(playlist) == ["a", "b"]
    assert list(playlist) == ["a", "b"]
    assert iter(playlist) is not iter(playlist)


def test_playlist_iterator(impl):
    iterator = iter(impl.Playlist(["only"]))
    assert iter(iterator) is iterator
    assert next(iterator) == "only"
    with pytest.raises(StopIteration):
        next(iterator)
    assert list(impl.Playlist([])) == []


def test_paged_results_fetches_lazily(impl):
    pages = [["a", "b"], ["c"]]
    fetched = []

    def fetch(number):
        fetched.append(number)
        return pages[number] if number < len(pages) else []

    results = impl.PagedResults(fetch)
    assert fetched == []
    assert next(results) == "a"
    assert next(results) == "b"
    assert fetched == [0]
    assert list(results) == ["c"]
    assert fetched == [0, 1, 2]
    assert list(results) == []
    assert fetched == [0, 1, 2]
