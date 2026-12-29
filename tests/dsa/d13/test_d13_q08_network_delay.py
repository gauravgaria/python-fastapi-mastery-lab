import random

import pytest


def reference(graph, source):
    best = {source: 0}
    for _ in graph:
        for vertex, edges in graph.items():
            for neighbour, weight in edges:
                if vertex in best:
                    best[neighbour] = min(best.get(neighbour, 10**9), best[vertex] + weight)
    return max(best.values()) if len(best) == len(graph) else None


@pytest.mark.parametrize(
    ("graph", "expected"),
    [
        ({0: [(1, 2), (2, 7)], 1: [(2, 3)], 2: []}, 5),
        ({0: []}, 0),
        ({0: [], 1: [(0, 1)]}, None),
        ({0: [(1, 4), (1, 1)], 1: [(0, 0)]}, 1),
    ],
)
def test_max_delay(impl, graph, expected):
    assert impl.max_delay(graph, 0) == expected


def test_random(impl):
    generator = random.Random(50)
    for _ in range(300):
        size = generator.randint(1, 6)
        graph = {
            v: [
                (generator.randrange(size), generator.randint(0, 9))
                for _ in range(generator.randint(0, 3))
            ]
            for v in range(size)
        }
        assert impl.max_delay(graph, 0) == reference(graph, 0)


def test_invalid_input(impl):
    with pytest.raises(ValueError):
        impl.max_delay({0: [(0, -1)]}, 0)
    with pytest.raises(KeyError):
        impl.max_delay({0: []}, 4)
