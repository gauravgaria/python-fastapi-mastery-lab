import random

import pytest

from tests.dsa.helpers import CountingSequence, uses_hash_containers


@pytest.mark.parametrize(
    ("numbers", "target", "expected"),
    [
        ([1, 2, 4, 7], 9, (1, 3)),
        ([1, 1, 3, 3], 4, (0, 3)),
        ([-5, -2, 0, 9], -7, (0, 1)),
        ([1, 2], 9, None),
        ([1], 2, None),
        ([], 0, None),
    ],
)
def test_two_sum_sorted(impl, numbers, target, expected):
    assert impl.two_sum_sorted(numbers, target) == expected
    assert not uses_hash_containers(impl.two_sum_sorted)


def test_random_against_all_pairs(impl):
    generator = random.Random(24)
    for _ in range(300):
        numbers = sorted(generator.choices(range(-6, 7), k=generator.randint(0, 10)))
        target = generator.randrange(-10, 11)
        pairs = [
            (i, -j)
            for i in range(len(numbers))
            for j in range(i + 1, len(numbers))
            if numbers[i] + numbers[j] == target
        ]
        expected = None
        if pairs:
            first = min(i for i, _ in pairs)
            expected = (first, max(-j for i, j in pairs if i == first))
        assert impl.two_sum_sorted(numbers, target) == expected


def test_linear_reads(impl):
    numbers = CountingSequence(range(10_000))
    assert impl.two_sum_sorted(numbers, -1) is None
    assert numbers.reads <= 2 * len(numbers)
