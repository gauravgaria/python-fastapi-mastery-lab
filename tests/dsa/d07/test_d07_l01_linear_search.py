import pytest

from tests.dsa.helpers import CountingSequence, method_calls


@pytest.mark.parametrize(
    ("values", "target", "first", "every"),
    [
        ([4, 2, 4], 4, 0, [0, 2]),
        ([4, 2, 7], 7, 2, [2]),
        ([1, 2], 3, -1, []),
        ([], 4, -1, []),
    ],
)
def test_linear_search(impl, values, target, first, every):
    assert impl.linear_search(values, target) == first
    assert impl.linear_search_all(values, target) == every
    for function in (impl.linear_search, impl.linear_search_all):
        assert not method_calls(function) & {"index", "count"}


def test_stops_at_first_match(impl):
    values = CountingSequence(range(1000))
    assert impl.linear_search(values, 3) == 3
    assert values.reads == 4
