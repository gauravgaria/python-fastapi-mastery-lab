import pytest

from dsa.shared import build_tree


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 9, 20, None, None, 15, 7], 24),
        ([], 0),
        ([5], 0),
        ([1, 2, None, 3], 3),
        ([1, None, 2, None, 3], 0),
        ([1, 2, 3, 4, 5], 4),
    ],
)
def test_sum_left_leaves(impl, values, expected):
    assert impl.sum_left_leaves(build_tree(values)) == expected
