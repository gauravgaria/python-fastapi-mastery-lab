import random

import pytest

from tests.dsa.helpers import CountingSequence


@pytest.mark.parametrize(
    ("values", "size", "expected"),
    [([2, 1, 5, 1, 3, 2], 3, 9), ([-4, -2, -7], 2, -6), ([5], 1, 5), ([1, 2, 3], 3, 6)],
)
def test_max_window_sum(impl, values, size, expected):
    assert impl.max_window_sum(values, size) == expected


def test_random_against_every_window(impl):
    generator = random.Random(20)
    for _ in range(200):
        values = [generator.randrange(-9, 10) for _ in range(generator.randint(1, 12))]
        size = generator.randint(1, len(values))
        expected = max(sum(values[i : i + size]) for i in range(len(values) - size + 1))
        assert impl.max_window_sum(values, size) == expected


@pytest.mark.parametrize("size", [0, -1, 4])
def test_invalid_size(impl, size):
    with pytest.raises(ValueError):
        impl.max_window_sum([1, 2, 3], size)


def test_linear_reads(impl):
    values = CountingSequence(range(2000))
    assert impl.max_window_sum(values, 1000) == sum(range(1000, 2000))
    assert values.reads <= 2 * len(values) + 2
