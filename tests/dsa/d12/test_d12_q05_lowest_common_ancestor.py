import itertools

import pytest

from dsa.shared import build_tree

TREE = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]


def path(root, value):
    nodes = [root]
    while nodes[-1].value != value:
        nodes.append(nodes[-1].left if value < nodes[-1].value else nodes[-1].right)
    return nodes


@pytest.mark.parametrize(("first", "second", "expected"), [(2, 8, 6), (2, 4, 2), (5, 3, 4)])
def test_examples(impl, first, second, expected):
    assert impl.lowest_common_ancestor(build_tree(TREE), first, second).value == expected


def test_every_pair(impl):
    root = build_tree(TREE)
    values = [0, 2, 3, 4, 5, 6, 7, 8, 9]
    for first, second in itertools.product(values, values):
        shared = [a for a, b in zip(path(root, first), path(root, second), strict=False) if a is b]
        assert impl.lowest_common_ancestor(root, first, second) is shared[-1]
