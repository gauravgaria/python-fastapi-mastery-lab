import random

import pytest

from tests.dsa.helpers import uses_hash_containers, uses_slicing


@pytest.mark.parametrize(
    "values", [[], [1], [1, 1, 2, 3, 3], [2, 2, 2], [1, 2, 3], [-3, -3, 0, 0, 9]]
)
def test_dedupe_sorted(impl, values):
    original, expected = values, sorted(set(values))
    size = len(values)
    k = impl.dedupe_sorted(values)
    assert values is original and len(values) == size
    assert k == len(expected) and values[:k] == expected
    assert not uses_hash_containers(impl.dedupe_sorted)
    assert not uses_slicing(impl.dedupe_sorted)


def test_random(impl):
    generator = random.Random(22)
    for _ in range(200):
        values = sorted(generator.choices(range(6), k=generator.randint(0, 15)))
        expected = sorted(set(values))
        assert values[: impl.dedupe_sorted(values)] == expected
