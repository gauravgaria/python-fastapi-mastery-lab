import random

import pytest

from tests.dsa.helpers import CountingSequence


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [([1, 1, 1], 2, 2), ([1, -1, 0], 0, 3), ([3], 3, 1), ([0, 0], 0, 3), ([], 0, 0)],
)
def test_count_subarrays_with_sum(impl, values, target, expected):
    assert impl.count_subarrays_with_sum(values, target) == expected


def test_random_against_all_ranges(impl):
    generator = random.Random(26)
    for _ in range(300):
        values = generator.choices(range(-3, 4), k=generator.randint(0, 10))
        target = generator.randrange(-4, 5)
        expected = sum(
            sum(values[i:j]) == target
            for i in range(len(values))
            for j in range(i + 1, len(values) + 1)
        )
        assert impl.count_subarrays_with_sum(values, target) == expected


def test_single_pass(impl):
    values = CountingSequence([1] * 3000)
    assert impl.count_subarrays_with_sum(values, 1) == 3000
    assert values.reads <= len(values) + 1
