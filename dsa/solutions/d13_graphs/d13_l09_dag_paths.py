"""D13.L09: Shortest, longest and counted paths in a DAG (reference solution)

In topological order, all paths into a vertex are settled before it is processed, so each edge
is relaxed exactly once. Negative weights are no problem, and longest path (NP-hard in general
graphs) becomes easy: relax with max.

Counting: paths(start) = 1 and each edge adds the count of its source to its target.

Complexity: O(V + E) time, O(V) space. Use in practice: critical path of a task pipeline is
the longest path.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l09_dag_paths.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l09_dag_paths
"""

import math
from collections.abc import Callable

from dsa.shared import WeightedAdjacency


def shortest_paths_dag(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return the shortest distance to every vertex."""
    return _relax(graph, start, min, math.inf)


def longest_paths_dag(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return the longest distance to every vertex."""
    return _relax(graph, start, max, -math.inf)


def count_paths_dag(graph: WeightedAdjacency, start: int, end: int) -> int:
    """Return the number of paths from `start` to `end`."""
    order = _order(graph)
    if start not in graph or end not in graph:
        raise KeyError(start if start not in graph else end)
    paths = dict.fromkeys(graph, 0)
    paths[start] = 1
    for vertex in order:
        for target, _weight in graph[vertex]:
            paths[target] += paths[vertex]
    return paths[end]


def _relax(
    graph: WeightedAdjacency, start: int, better: Callable[..., float], unreachable: float
) -> dict[int, float]:
    order = _order(graph)
    if start not in graph:
        raise KeyError(start)
    distance = dict.fromkeys(graph, unreachable)
    distance[start] = 0
    for vertex in order:
        if distance[vertex] == unreachable:
            continue
        for target, weight in graph[vertex]:
            distance[target] = better(distance[target], distance[vertex] + weight)
    return distance


def _order(graph: WeightedAdjacency) -> list[int]:
    waiting = dict.fromkeys(graph, 0)
    for edges in graph.values():
        for target, _weight in edges:
            waiting[target] += 1
    order = [vertex for vertex, count in waiting.items() if count == 0]
    for vertex in order:
        for target, _weight in graph[vertex]:
            waiting[target] -= 1
            if waiting[target] == 0:
                order.append(target)
    if len(order) != len(graph):
        raise ValueError("the graph has a cycle")
    return order


if __name__ == "__main__":
    diamond = {0: [(1, 1), (2, 4)], 1: [(3, 1)], 2: [(3, 1)], 3: []}
    print(shortest_paths_dag(diamond, 0), count_paths_dag(diamond, 0, 3))
