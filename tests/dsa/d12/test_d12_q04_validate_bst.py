import random

import pytest

from dsa.shared import build_tree
from tests.dsa.helpers import random_tree


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], True),
        ([1], True),
        ([2, 1, 3], True),
        ([2, 2], False),
        ([2, None, 2], False),
        ([5, 1, 4, None, None, 3, 6], False),
        ([5, 4, 6, None, None, 3, 7], False),
        ([10, 5, 15, 2, 12], False),
    ],
)
def test_is_valid_bst(impl, values, expected):
    assert impl.is_valid_bst(build_tree(values)) is expected


def subtree(node):
    return [] if node is None else [*subtree(node.left), node, *subtree(node.right)]


def test_random_against_the_definition(impl):
    generator = random.Random(38)
    for _ in range(400):
        tree = random_tree(generator, generator.randint(1, 5), values=range(5))
        expected = all(
            all(n.value < node.value for n in subtree(node.left))
            and all(n.value > node.value for n in subtree(node.right))
            for node in subtree(tree)
        )
        assert impl.is_valid_bst(tree) is expected
