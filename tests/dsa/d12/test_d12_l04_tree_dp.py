import itertools
import random

import pytest

from dsa.shared import build_tree
from tests.dsa.helpers import random_tree, tree_adjacency


def test_subtree_sizes(impl):
    assert impl.subtree_sizes(build_tree([1, 2, 3, 4])) == {1: 4, 2: 2, 3: 1, 4: 1}
    assert impl.subtree_sizes(None) == {}


@pytest.mark.parametrize(
    ("values", "expected"),
    [([3, 2, 3, None, 3, None, 1], 7), ([], 0), ([-5], 0), ([5], 5), ([1, 10, 10], 20)],
)
def test_max_non_adjacent_sum(impl, values, expected):
    assert impl.max_non_adjacent_sum(build_tree(values)) == expected


@pytest.mark.parametrize(
    ("values", "expected"),
    [([], 0), ([1], 0), ([1, 2], 1), ([1, 2, 3, 4, 5], 3), ([1, 2, None, 3, 4, 5, None], 3)],
)
def test_diameter(impl, values, expected):
    assert impl.diameter(build_tree(values)) == expected


def independent_sets(adjacency):
    nodes = list(adjacency)
    for size in range(len(nodes) + 1):
        for chosen in itertools.combinations(nodes, size):
            picked = set(chosen)
            if not any(other in picked for node in chosen for other in adjacency[node]):
                yield chosen


def test_random_against_every_subset(impl):
    generator = random.Random(35)
    for size in range(1, 9):
        for _ in range(10):
            tree = random_tree(generator, size, values=range(-5, 6))
            adjacency = tree_adjacency(tree)
            expected = max(sum(n.value for n in chosen) for chosen in independent_sets(adjacency))
            assert impl.max_non_adjacent_sum(tree) == expected


def test_random_diameter_against_all_paths(impl):
    generator = random.Random(36)
    for size in range(1, 15):
        tree = random_tree(generator, size)
        adjacency = tree_adjacency(tree)
        longest = 0
        for start in adjacency:
            stack = [(start, None, 0)]
            while stack:
                node, parent, edges = stack.pop()
                longest = max(longest, edges)
                stack += [(n, node, edges + 1) for n in adjacency[node] if n is not parent]
        assert impl.diameter(tree) == longest
