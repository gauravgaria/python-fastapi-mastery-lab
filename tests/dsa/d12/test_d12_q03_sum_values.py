import pytest

from dsa.shared import build_tree


@pytest.mark.parametrize(
    ("values", "expected"), [([], 0), ([5], 5), ([1, 2, 3], 6), ([4, -4, -1, None, 7], 6)]
)
def test_sum_values(impl, values, expected):
    assert impl.sum_values(build_tree(values)) == expected
