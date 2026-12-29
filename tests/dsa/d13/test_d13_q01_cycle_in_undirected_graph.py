import itertools
import random

import pytest


@pytest.mark.parametrize(
    ("graph", "expected"),
    [
        ({}, False),
        ({0: []}, False),
        ({0: [0]}, True),
        ({0: [1], 1: [0]}, False),
        ({0: [1], 1: [0, 2], 2: [1]}, False),
        ({0: [1, 2], 1: [0, 2], 2: [0, 1]}, True),
        ({0: [], 1: [2, 3], 2: [1, 3], 3: [1, 2]}, True),
    ],
)
def test_has_cycle(impl, graph, expected):
    assert impl.has_cycle_undirected(graph) is expected


def components(graph):
    label = {v: v for v in graph}
    for u in graph:
        for v in graph[u]:
            old, new = label[u], label[v]
            label = {k: new if value == old else value for k, value in label.items()}
    return len(set(label.values()))


def test_random_against_the_edge_count(impl):
    generator = random.Random(47)
    for _ in range(300):
        size = generator.randint(1, 7)
        graph = {v: [] for v in range(size)}
        edges = 0
        for u, v in itertools.combinations(range(size), 2):
            if generator.random() < 0.25:
                graph[u].append(v)
                graph[v].append(u)
                edges += 1
        assert impl.has_cycle_undirected(graph) is (edges > size - components(graph))


@pytest.mark.parametrize("graph", [{0: [1], 1: []}, {0: [5]}])
def test_asymmetric_input(impl, graph):
    with pytest.raises(ValueError):
        impl.has_cycle_undirected(graph)
