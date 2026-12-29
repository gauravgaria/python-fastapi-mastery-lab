import random

import pytest


@pytest.mark.parametrize(
    ("values", "divisor", "expected"),
    [([4, 5, 0, -2, -3, 1], 5, 7), ([-5], 5, 1), ([5], 9, 0), ([1, 2], 1, 3), ([], 3, 0)],
)
def test_count_divisible_subarrays(impl, values, divisor, expected):
    assert impl.count_divisible_subarrays(values, divisor) == expected


def test_random_against_all_ranges(impl):
    generator = random.Random(27)
    for _ in range(300):
        values = generator.choices(range(-9, 10), k=generator.randint(0, 10))
        divisor = generator.randint(1, 7)
        expected = sum(
            sum(values[i:j]) % divisor == 0
            for i in range(len(values))
            for j in range(i + 1, len(values) + 1)
        )
        assert impl.count_divisible_subarrays(values, divisor) == expected


@pytest.mark.parametrize("divisor", [0, -3])
def test_invalid_divisor(impl, divisor):
    with pytest.raises(ValueError):
        impl.count_divisible_subarrays([1], divisor)
