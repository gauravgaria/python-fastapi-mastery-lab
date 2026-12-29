import pytest

from dsa.shared import build_linked_list


@pytest.mark.parametrize("size", [1, 2, 5])
def test_counts_one_round(impl, size):
    assert impl.count_circular_nodes(build_linked_list([7] * size, cycle_at=0)) == size


def test_empty(impl):
    assert impl.count_circular_nodes(None) == 0


def test_straight_list_is_rejected(impl):
    with pytest.raises(ValueError):
        impl.count_circular_nodes(build_linked_list([1, 2, 3]))
