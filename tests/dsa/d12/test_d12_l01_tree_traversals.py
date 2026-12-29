import random

import pytest

from dsa.shared import TreeNode, build_tree
from tests.dsa.helpers import is_recursive, random_tree

SAMPLE = [1, 2, 3, 4, 5]


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("preorder", [1, 2, 4, 5, 3]),
        ("inorder", [4, 2, 5, 1, 3]),
        ("inorder_iterative", [4, 2, 5, 1, 3]),
        ("postorder", [4, 5, 2, 3, 1]),
    ],
)
def test_orders(impl, name, expected):
    traverse = getattr(impl, name)
    assert traverse(build_tree(SAMPLE)) == expected
    assert traverse(None) == []
    assert traverse(TreeNode(9)) == [9]


def test_iterative_matches_recursive(impl):
    generator = random.Random(33)
    for size in range(30):
        tree = random_tree(generator, size)
        assert impl.inorder_iterative(tree) == impl.inorder(tree)
    assert not is_recursive(impl.inorder_iterative)


def test_iterative_inorder_handles_a_deep_chain(impl):
    root = None
    for value in range(5000):
        root = TreeNode(value, left=root)
    assert impl.inorder_iterative(root) == list(range(5000))


def test_level_order(impl):
    assert impl.level_order(build_tree(SAMPLE)) == [[1], [2, 3], [4, 5]]
    assert impl.level_order(build_tree([1, None, 2, 3])) == [[1], [2], [3]]
    assert impl.level_order(None) == []


@pytest.mark.parametrize(
    ("values", "expected"), [([], -1), ([1], 0), (SAMPLE, 2), ([1, None, 2, None, 3], 2)]
)
def test_height(impl, values, expected):
    assert impl.height(build_tree(values)) == expected


def test_depth_and_degree(impl):
    tree = build_tree(SAMPLE)
    assert [impl.depth_of(tree, value) for value in (1, 3, 5, 9)] == [0, 1, 2, -1]
    assert impl.depth_of(None, 1) == -1
    assert [impl.degree(node) for node in (tree, tree.right)] == [2, 0]
    assert impl.degree(TreeNode(1, right=TreeNode(2))) == 1
