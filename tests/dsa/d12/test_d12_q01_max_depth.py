import pytest

from dsa.shared import build_tree


@pytest.mark.parametrize(
    ("values", "expected"),
    [([], 0), ([1], 1), ([3, 9, 20, None, None, 15, 7], 3), ([1, None, 2, None, 3], 3)],
)
def test_max_depth(impl, values, expected):
    assert impl.max_depth(build_tree(values)) == expected
