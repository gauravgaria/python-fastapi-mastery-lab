"""D13.L04: Dijkstra, Bellman-Ford and Floyd-Warshall (reference solution)

    algorithm        weights          time              answers
    Dijkstra         non-negative     O((V+E) log V)    one source
    Bellman-Ford     any              O(V E)            one source, detects cycles
    Floyd-Warshall   any              O(V^3)            all pairs

Dijkstra settles the closest unsettled vertex; that is safe only because no later edge can
reduce a distance. heapq has no decrease-key, so push again and skip stale entries.
Bellman-Ford relaxes every edge V - 1 times (a shortest path has at most V - 1 edges); one more
improvement proves a negative cycle.
Floyd-Warshall allows intermediate vertices one at a time; the loop over the intermediate
vertex must be outermost. A negative value on the diagonal reveals a negative cycle.

Java comparison: PriorityQueue for Dijkstra.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l04_shortest_paths.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l04_shortest_paths
"""

import heapq
import math

from dsa.shared import NegativeCycleError, WeightedAdjacency


def dijkstra(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return shortest distances for non-negative weights."""
    if any(weight < 0 for edges in graph.values() for _, weight in edges):
        raise ValueError("Dijkstra needs non-negative weights")
    distance = _initial(graph, start)
    heap = [(0, start)]
    while heap:
        travelled, vertex = heapq.heappop(heap)
        if travelled > distance[vertex]:
            continue
        for neighbour, weight in graph[vertex]:
            if travelled + weight < distance[neighbour]:
                distance[neighbour] = travelled + weight
                heapq.heappush(heap, (distance[neighbour], neighbour))
    return distance


def bellman_ford(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return shortest distances, allowing negative edges."""
    distance = _initial(graph, start)
    edges = [(u, v, w) for u, found in graph.items() for v, w in found]
    for _ in range(len(graph) - 1):
        for source, target, weight in edges:
            distance[target] = min(distance[target], distance[source] + weight)
    if any(distance[u] + w < distance[v] for u, v, w in edges):
        raise NegativeCycleError("negative cycle reachable from the start")
    return distance


def floyd_warshall(graph: WeightedAdjacency) -> dict[int, dict[int, float]]:
    """Return shortest distances between all pairs."""
    distance = {u: {v: 0 if u == v else math.inf for v in graph} for u in graph}
    for source, edges in graph.items():
        for target, weight in edges:
            distance[source][target] = min(distance[source][target], weight)
    for middle in graph:
        for source in graph:
            for target in graph:
                through = distance[source][middle] + distance[middle][target]
                if through < distance[source][target]:
                    distance[source][target] = through
        if any(distance[vertex][vertex] < 0 for vertex in graph):
            raise NegativeCycleError("the graph has a negative cycle")
    return distance


def _initial(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    if start not in graph:
        raise KeyError(start)
    distance = dict.fromkeys(graph, math.inf)
    distance[start] = 0
    return distance


if __name__ == "__main__":
    sample = {0: [(1, 4), (2, 1)], 1: [], 2: [(1, 2)]}
    print(dijkstra(sample, 0), bellman_ford(sample, 0))
