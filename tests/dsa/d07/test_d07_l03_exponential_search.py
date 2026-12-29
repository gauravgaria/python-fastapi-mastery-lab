import pytest

from tests.dsa.helpers import CountingSequence, uses_slicing


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [
        (range(1, 11), 6, (4, 8)),
        (range(1, 11), 1, (0, 1)),
        (range(1, 11), 99, (8, 9)),
        ([7], 7, (0, 0)),
        ([], 7, (0, -1)),
    ],
)
def test_find_range(impl, values, target, expected):
    assert impl.find_range(values, target) == expected


def test_every_target_and_gap(impl):
    for size in range(12):
        values = [2 * i for i in range(size)]
        for target in range(-1, 2 * size + 1):
            expected = values.index(target) if target in values else -1
            assert impl.exponential_search(values, target) == expected
    assert not uses_slicing(impl.exponential_search)


def test_cost_depends_on_the_position_not_the_length(impl):
    values = CountingSequence(range(10_000_000))
    assert impl.exponential_search(values, 5) == 5
    assert values.reads <= 12
