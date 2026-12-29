import pytest


@pytest.mark.parametrize(
    ("items", "expected"),
    [([3, 1, 3, 2, 1], [3, 1, 2]), ([], []), (["a", "a"], ["a"]), ([1, 1.0, True], [1])],
)
def test_remove_duplicates(impl, items, expected):
    original = list(items)
    assert impl.remove_duplicates(items) == expected
    assert items == original
