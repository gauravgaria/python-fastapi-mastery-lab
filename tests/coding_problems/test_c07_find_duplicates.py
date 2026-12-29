import pytest


@pytest.mark.parametrize(
    ("items", "expected"),
    [([2, 1, 3, 1, 2, 2], [2, 1]), ([1, 2], []), ([], []), ("abcb", ["b"])],
)
def test_find_duplicates(impl, items, expected):
    assert impl.find_duplicates(items) == expected
