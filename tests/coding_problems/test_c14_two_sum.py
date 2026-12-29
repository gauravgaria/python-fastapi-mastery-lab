import pytest


@pytest.mark.parametrize(
    ("numbers", "target", "expected"),
    [
        ([2, 7, 11, 15], 9, (0, 1)),
        ([3, 3], 6, (0, 1)),
        ([3, 2, 4], 6, (1, 2)),
        ([-1, 5, -4], -5, (0, 2)),
        ([1, 1, 2, 3], 4, (0, 3)),
        ([1, 4, 2, 3], 5, (0, 1)),
        ([3], 6, None),
        ([1, 2], 10, None),
        ([], 0, None),
    ],
)
def test_two_sum(impl, numbers, target, expected):
    assert impl.two_sum(numbers, target) == expected
