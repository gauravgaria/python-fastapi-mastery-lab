import math
import random

import pytest


def all_path_weights(graph, start, end):
    stack, found = [(start, 0)], []
    while stack:
        vertex, cost = stack.pop()
        if vertex == end:
            found.append(cost)
        stack += [(target, cost + weight) for target, weight in graph[vertex]]
    return found


def test_random_against_every_path(impl):
    generator = random.Random(46)
    for _ in range(200):
        size = generator.randint(1, 7)
        labels = generator.sample(range(size), size)
        graph = {v: [] for v in range(size)}
        for i in range(size):
            for j in range(i + 1, size):
                for _ in range(generator.choice([0, 0, 1, 2])):
                    graph[labels[i]].append((labels[j], generator.randint(-4, 9)))
        start = generator.randrange(size)
        shortest = impl.shortest_paths_dag(graph, start)
        longest = impl.longest_paths_dag(graph, start)
        for end in graph:
            weights = all_path_weights(graph, start, end)
            assert shortest[end] == min(weights, default=math.inf)
            assert longest[end] == max(weights, default=-math.inf)
            assert impl.count_paths_dag(graph, start, end) == len(weights)


@pytest.mark.parametrize("name", ["shortest_paths_dag", "longest_paths_dag", "count_paths_dag"])
def test_cycle_and_unknown_vertex(impl, name):
    function = getattr(impl, name)
    extra = (0,) if name == "count_paths_dag" else ()
    with pytest.raises(ValueError):
        function({0: [], 1: [(2, 1)], 2: [(1, 1)]}, 0, *extra)
    with pytest.raises(KeyError):
        function({0: []}, 5, *extra)
