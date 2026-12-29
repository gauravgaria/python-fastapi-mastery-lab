import random

import pytest


@pytest.mark.parametrize(
    ("graph", "expected"),
    [
        ({0: [1], 1: [2], 2: [], 3: [3], 4: [3, 2]}, [0, 1, 2]),
        ({0: [1], 1: [0]}, []),
        ({1: [], 0: []}, [0, 1]),
        ({}, []),
    ],
)
def test_eventual_safe(impl, graph, expected):
    assert impl.eventual_safe_vertices(graph) == expected


def reaches_cycle(graph, vertex, path=()):
    return vertex in path or any(reaches_cycle(graph, n, (*path, vertex)) for n in graph[vertex])


def test_random_against_every_path(impl):
    generator = random.Random(51)
    for _ in range(300):
        size = generator.randint(1, 6)
        graph = {v: [t for t in range(size) if generator.random() < 0.2] for v in range(size)}
        expected = [v for v in range(size) if not reaches_cycle(graph, v)]
        assert impl.eventual_safe_vertices(graph) == expected
