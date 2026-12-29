import pytest

from dsa.shared import build_linked_list


@pytest.mark.parametrize("values", [[], [5], [1, 2, 3], [-4, 4, -1]])
def test_sum_list(impl, values):
    assert impl.sum_list(build_linked_list(values)) == sum(values)


def test_long_list(impl):
    assert impl.sum_list(build_linked_list([1] * 5000)) == 5000
