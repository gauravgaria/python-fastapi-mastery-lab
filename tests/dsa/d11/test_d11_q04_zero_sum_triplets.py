import itertools
import random

import pytest


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([-1, 0, 1, 2, -1, -4], [(-1, -1, 2), (-1, 0, 1)]),
        ([0, 0, 0, 0], [(0, 0, 0)]),
        ([-2, 0, 0, 2, 2], [(-2, 0, 2)]),
        ([1, 2, 3], []),
        ([0, 0], []),
        ([], []),
    ],
)
def test_zero_sum_triplets(impl, values, expected):
    before = list(values)
    assert impl.zero_sum_triplets(values) == expected
    assert values == before


def test_random_against_all_triples(impl):
    generator = random.Random(23)
    for _ in range(200):
        values = generator.choices(range(-5, 6), k=generator.randint(0, 10))
        expected = sorted({t for t in itertools.combinations(sorted(values), 3) if sum(t) == 0})
        assert impl.zero_sum_triplets(values) == expected
