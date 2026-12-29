import pytest


@pytest.mark.parametrize(
    ("numbers", "expected"), [([3, 0, 1], 2), ([], 0), ([0], 1), ([1], 0), ([0, 1, 2], 3)]
)
def test_missing_number(impl, numbers, expected):
    assert impl.missing_number(numbers) == expected


@pytest.mark.parametrize("numbers", [[0, 0], [2], [-1, 0]])
def test_invalid_input(impl, numbers):
    with pytest.raises(ValueError):
        impl.missing_number(numbers)
