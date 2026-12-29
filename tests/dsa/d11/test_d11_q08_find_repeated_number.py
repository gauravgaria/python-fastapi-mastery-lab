import random

import pytest

from tests.dsa.helpers import CountingSequence, calls, uses_hash_containers


@pytest.mark.parametrize(
    ("values", "expected"),
    [([1, 3, 4, 2, 2], 2), ([3, 1, 3, 4, 2], 3), ([3, 3, 3, 3], 3), ([1, 1], 1)],
)
def test_find_repeated_number(impl, values, expected):
    before = list(values)
    assert impl.find_repeated_number(values) == expected
    assert values == before
    assert not uses_hash_containers(impl.find_repeated_number)
    assert not calls(impl.find_repeated_number) & {"sorted", "sort", "count"}


def test_random(impl):
    generator = random.Random(25)
    for _ in range(300):
        n = generator.randint(1, 12)
        repeated = generator.randint(1, n)
        copies = generator.randint(2, n + 1)
        others = [value for value in range(1, n + 1) if value != repeated]
        values = [repeated] * copies + generator.sample(others, n + 1 - copies)
        generator.shuffle(values)
        assert impl.find_repeated_number(values) == repeated


@pytest.mark.parametrize("values", [[], [1], [0, 1], [2, 2], [1, 5, 1]])
def test_invalid_input(impl, values):
    with pytest.raises(ValueError):
        impl.find_repeated_number(values)


def test_linear_reads(impl):
    values = CountingSequence([*range(1, 5000), 4999])
    assert impl.find_repeated_number(values) == 4999
    assert values.reads <= 8 * len(values)
