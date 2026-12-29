import pytest


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [([5, 1, 5, 3], 3), ([-1, -2], -2), ([1, 2, 3], 2), ([3, 2, 1], 2), ([0, 9, 9, -4], 0)],
)
def test_second_largest(impl, numbers, expected):
    assert impl.second_largest(iter(numbers)) == expected


@pytest.mark.parametrize("numbers", [[], [1], [7, 7, 7]])
def test_needs_two_distinct_values(impl, numbers):
    with pytest.raises(ValueError):
        impl.second_largest(numbers)
