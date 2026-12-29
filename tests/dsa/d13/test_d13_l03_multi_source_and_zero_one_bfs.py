import random

import pytest

from tests.dsa.helpers import calls

LINE = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2, 4], 4: [3], 5: []}


def test_multi_source(impl):
    assert impl.multi_source_distances(LINE, [0, 4]) == {0: 0, 4: 0, 1: 1, 3: 1, 2: 2}
    assert impl.multi_source_distances(LINE, [2, 2]) == {2: 0, 1: 1, 3: 1, 0: 2, 4: 2}
    assert impl.multi_source_distances(LINE, []) == {}
    with pytest.raises(KeyError):
        impl.multi_source_distances(LINE, [9])


def cheapest(graph, start):
    best = {start: 0}
    for _ in graph:
        for vertex, edges in graph.items():
            for neighbour, weight in edges:
                if vertex in best:
                    best[neighbour] = min(best.get(neighbour, 10**9), best[vertex] + weight)
    return best


def test_zero_one_bfs_against_relaxation(impl):
    generator = random.Random(41)
    for _ in range(300):
        size = generator.randint(1, 7)
        graph = {
            v: [
                (generator.randrange(size), generator.randint(0, 1))
                for _ in range(generator.randint(0, 3))
            ]
            for v in range(size)
        }
        assert impl.zero_one_bfs(graph, 0) == cheapest(graph, 0)
    assert not calls(impl.zero_one_bfs) & {"heappush", "heappop"}


@pytest.mark.parametrize("weight", [2, -1])
def test_invalid_weight_anywhere(impl, weight):
    with pytest.raises(ValueError):
        impl.zero_one_bfs({0: [], 1: [(0, weight)]}, 0)


def test_unknown_start(impl):
    with pytest.raises(KeyError):
        impl.zero_one_bfs({0: []}, 1)
