import itertools
import random

import pytest


@pytest.mark.parametrize(
    ("graph", "expected"),
    [
        ({0: [2], 1: [2], 2: [3], 3: []}, [0, 1, 2, 3]),
        ({2: [0], 1: [], 0: []}, [1, 2, 0]),
        ({0: [1], 1: [0]}, None),
        ({0: [0]}, None),
        ({0: [], 1: [2], 2: [1]}, None),
        ({}, []),
    ],
)
def test_topological_order(impl, graph, expected):
    assert impl.topological_order(graph) == expected


def test_random_against_every_permutation(impl):
    generator = random.Random(45)
    for _ in range(300):
        size = generator.randint(1, 5)
        graph = {
            v: [t for t in range(size) if t != v and generator.random() < 0.2] for v in range(size)
        }
        expected = next(
            (
                list(order)
                for order in itertools.permutations(range(size))
                if all(order.index(u) < order.index(v) for u in graph for v in graph[u])
            ),
            None,
        )
        assert impl.topological_order(graph) == expected
