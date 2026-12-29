import itertools
import random

import pytest


@pytest.mark.parametrize(
    ("graph", "expected"),
    [
        ({}, True),
        ({0: [], 1: []}, True),
        ({0: [0]}, False),
        ({0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}, True),
        ({0: [1, 2], 1: [0, 2], 2: [0, 1]}, False),
        ({0: [], 1: [2, 3], 2: [1, 3], 3: [1, 2]}, False),
    ],
)
def test_is_bipartite(impl, graph, expected):
    assert impl.is_bipartite(graph) is expected


def test_random_against_every_colouring(impl):
    generator = random.Random(48)
    for _ in range(200):
        size = generator.randint(1, 7)
        graph = {v: [] for v in range(size)}
        for u, v in itertools.combinations(range(size), 2):
            if generator.random() < 0.3:
                graph[u].append(v)
                graph[v].append(u)
        expected = any(
            all(sides[u] != sides[v] for u in graph for v in graph[u])
            for sides in itertools.product((0, 1), repeat=size)
        )
        assert impl.is_bipartite(graph) is expected


def test_asymmetric_input(impl):
    with pytest.raises(ValueError):
        impl.is_bipartite({0: [1], 1: []})
