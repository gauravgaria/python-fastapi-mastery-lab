import pytest

from dsa.shared import TreeNode, build_tree


def balanced(values):
    if not values:
        return None
    middle = len(values) // 2
    return TreeNode(values[middle], balanced(values[:middle]), balanced(values[middle + 1 :]))


def test_every_k(impl):
    for size in range(1, 12):
        values = [3 * i for i in range(size)]
        tree = balanced(values)
        assert [impl.kth_smallest(tree, k) for k in range(1, size + 1)] == values


def test_unbalanced(impl):
    assert impl.kth_smallest(build_tree([3, 1, 4, None, 2]), 3) == 3


@pytest.mark.parametrize(("values", "k"), [([], 1), ([1], 0), ([1], 2), ([2, 1], -1)])
def test_out_of_range(impl, values, k):
    with pytest.raises(ValueError):
        impl.kth_smallest(build_tree(values), k)
