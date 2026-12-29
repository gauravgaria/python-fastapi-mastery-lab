import math
import random

import pytest

from dsa.shared import NegativeCycleError

INF = math.inf


def random_graph(generator, size, weights):
    return {
        v: [
            (generator.randrange(size), generator.choice(weights))
            for _ in range(generator.randint(0, 3))
        ]
        for v in range(size)
    }


def path_costs(graph, start):
    """Cheapest simple path to every vertex, by trying all of them."""
    best = dict.fromkeys(graph, INF)
    stack = [(start, 0, {start})]
    while stack:
        vertex, cost, seen = stack.pop()
        best[vertex] = min(best[vertex], cost)
        stack += [(n, cost + w, seen | {n}) for n, w in graph[vertex] if n not in seen]
    return best


SAMPLE = {0: [(1, 4), (2, 1)], 1: [(3, 1)], 2: [(1, 2), (3, 5)], 3: [], 4: [(0, 1)]}


def test_sample(impl):
    expected = {0: 0, 1: 3, 2: 1, 3: 4, 4: INF}
    assert impl.dijkstra(SAMPLE, 0) == expected
    assert impl.bellman_ford(SAMPLE, 0) == expected
    assert impl.floyd_warshall(SAMPLE)[0] == expected


def test_all_three_match_every_simple_path(impl):
    generator = random.Random(42)
    for _ in range(150):
        graph = random_graph(generator, generator.randint(1, 6), range(0, 8))
        matrix = impl.floyd_warshall(graph)
        for start in graph:
            expected = path_costs(graph, start)
            assert impl.dijkstra(graph, start) == expected
            assert impl.bellman_ford(graph, start) == expected
            assert matrix[start] == expected


def test_negative_edges_without_a_cycle(impl):
    graph = {0: [(1, 5), (2, 2)], 1: [(2, -4)], 2: [(3, 1)], 3: []}
    expected = {0: 0, 1: 5, 2: 1, 3: 2}
    assert impl.bellman_ford(graph, 0) == expected
    assert impl.floyd_warshall(graph)[0] == expected
    with pytest.raises(ValueError):
        impl.dijkstra(graph, 0)


def test_reachable_negative_cycle(impl):
    graph = {0: [(1, 1)], 1: [(2, -2)], 2: [(1, 1)]}
    with pytest.raises(NegativeCycleError):
        impl.bellman_ford(graph, 0)
    with pytest.raises(NegativeCycleError):
        impl.floyd_warshall(graph)


def test_unreachable_negative_cycle(impl):
    graph = {0: [], 1: [(2, -2)], 2: [(1, 1)]}
    assert impl.bellman_ford(graph, 0) == {0: 0, 1: INF, 2: INF}
    with pytest.raises(NegativeCycleError):
        impl.floyd_warshall(graph)


def test_unknown_start(impl):
    for function in (impl.dijkstra, impl.bellman_ford):
        with pytest.raises(KeyError):
            function({0: []}, 3)
