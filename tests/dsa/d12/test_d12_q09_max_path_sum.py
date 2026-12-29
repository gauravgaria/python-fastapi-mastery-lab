import random

import pytest

from dsa.shared import build_tree
from tests.dsa.helpers import random_tree, tree_adjacency


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3], 6),
        ([-10, 9, 20, None, None, 15, 7], 42),
        ([-3], -3),
        ([-2, -1], -1),
        ([2, -1, -1], 2),
        ([1, 5, -2, 4, 6], 15),
    ],
)
def test_max_path_sum(impl, values, expected):
    assert impl.max_path_sum(build_tree(values)) == expected


def test_random_against_every_path(impl):
    generator = random.Random(39)
    for _ in range(200):
        tree = random_tree(generator, generator.randint(1, 10), values=range(-8, 9))
        adjacency = tree_adjacency(tree)
        sums = []
        for start in adjacency:
            stack = [(start, None, start.value)]
            while stack:
                node, parent, total = stack.pop()
                sums.append(total)
                stack += [(n, node, total + n.value) for n in adjacency[node] if n is not parent]
        assert impl.max_path_sum(tree) == max(sums)


def test_empty(impl):
    with pytest.raises(ValueError):
        impl.max_path_sum(None)
