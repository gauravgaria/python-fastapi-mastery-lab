import pytest


@pytest.mark.parametrize(
    ("items", "expected"), [("aba", {"a": 2, "b": 1}), ([], {}), ([None, None], {None: 2})]
)
def test_frequency_map(impl, items, expected):
    result = impl.frequency_map(items)
    assert type(result) is dict
    assert result == expected


def test_order_of_first_appearance(impl):
    assert list(impl.frequency_map(iter("banana"))) == ["b", "a", "n"]
