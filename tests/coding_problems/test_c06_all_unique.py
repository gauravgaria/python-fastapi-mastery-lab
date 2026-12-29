import pytest


@pytest.mark.parametrize(
    ("items", "expected"), [([1, 2, 3], True), ([1, 2, 1], False), ([], True), ("abc", True)]
)
def test_all_unique(impl, items, expected):
    assert impl.all_unique(items) is expected


def test_stops_at_first_duplicate(impl):
    def source():
        yield 1
        yield 1
        raise AssertionError("read past the first duplicate")

    assert impl.all_unique(source()) is False
