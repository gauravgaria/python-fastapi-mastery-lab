"""D13.L04: Dijkstra, Bellman-Ford and Floyd-Warshall

Level: Advanced   Estimated time: 75 minutes   Priority: B
Prerequisites: D13.L02, D13.L03
Concept note: dsa/concepts/d13_graphs.md

Objective: choose a shortest-path algorithm from the properties of the graph.

Contract: `graph` is a weighted adjacency list. Distances are returned for **every** vertex,
with math.inf for unreachable ones. An unknown start raises KeyError.
- dijkstra: single source with heapq; ValueError if any edge weight is negative
- bellman_ford: single source, negative edges allowed; raise NegativeCycleError (from
  dsa.shared, a ValueError) if a negative cycle is reachable from start
- floyd_warshall: all pairs as distances[source][target]; raise NegativeCycleError if the graph
  has any negative cycle
Examples: {0: [(1, 4), (2, 1)], 2: [(1, 2)], 1: []} -> distance to 1 is 3
Edge cases: unreachable vertices, parallel edges, zero weights, negative edge without a cycle,
negative cycle that cannot be reached from the start.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l04_shortest_paths.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l04_shortest_paths
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L04 1
"""

import heapq
import math

from dsa.shared import NegativeCycleError, WeightedAdjacency


def dijkstra(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return shortest distances for non-negative weights."""
    # TODO: a heap of (distance, vertex); skip entries that are out of date
    raise NotImplementedError("D13.L04 dijkstra: not implemented yet")


def bellman_ford(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return shortest distances, allowing negative edges."""
    # TODO: V - 1 rounds, then check whether anything can still improve
    raise NotImplementedError("D13.L04 bellman_ford: not implemented yet")


def floyd_warshall(graph: WeightedAdjacency) -> dict[int, dict[int, float]]:
    """Return shortest distances between all pairs."""
    # TODO: the intermediate vertex is the outer loop
    raise NotImplementedError("D13.L04 floyd_warshall: not implemented yet")


if __name__ == "__main__":
    sample = {0: [(1, 4), (2, 1)], 1: [], 2: [(1, 2)]}
    print(dijkstra(sample, 0), bellman_ford(sample, 0))
