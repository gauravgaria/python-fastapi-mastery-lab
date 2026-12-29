import itertools

import pytest

from tests.dsa.helpers import CountingSequence


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [
        ([5, 7, 7, 8, 8, 10], 8, (3, 4)),
        ([5, 7, 7, 8, 8, 10], 6, (-1, -1)),
        ([2, 2, 2], 2, (0, 2)),
        ([1], 2, (-1, -1)),
        ([], 0, (-1, -1)),
    ],
)
def test_search_range(impl, values, target, expected):
    assert impl.search_range(values, target) == expected


def test_every_short_sorted_input(impl):
    for length in range(6):
        for values in itertools.combinations_with_replacement(range(4), length):
            for target in range(-1, 5):
                matches = [i for i, value in enumerate(values) if value == target]
                expected = (matches[0], matches[-1]) if matches else (-1, -1)
                assert impl.search_range(values, target) == expected


def test_logarithmic_even_when_everything_matches(impl):
    values = CountingSequence([7] * 100_000)
    assert impl.search_range(values, 7) == (0, 99_999)
    assert values.reads <= 50
