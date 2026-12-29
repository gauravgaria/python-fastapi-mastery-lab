import pytest

from tests.dsa.helpers import CountingSequence, calls


@pytest.mark.parametrize(
    ("values", "expected"),
    [([3, 9, 2], 9), ([-5, -2, -8], -2), ([7], 7), ([4, 4], 4), ([9, 1], 9)],
)
def test_find_max(impl, values, expected):
    assert impl.find_max(values) == expected
    assert not calls(impl.find_max) & {"max", "min", "sorted", "sort"}


def test_empty(impl):
    with pytest.raises(ValueError):
        impl.find_max([])


def test_single_pass(impl):
    values = CountingSequence(range(1000))
    assert impl.find_max(values) == 999
    assert values.reads <= 1002
