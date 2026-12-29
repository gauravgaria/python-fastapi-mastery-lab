"""D13.L09: Shortest, longest and counted paths in a DAG

Level: Advanced   Estimated time: 40 minutes   Priority: C
Prerequisites: D13.L08, D13.L04
Concept note: dsa/concepts/d13_graphs.md

Objective: process vertices in topological order so that one pass is enough.

Contract: `graph` is a weighted adjacency list of a directed acyclic graph. A cycle anywhere
raises ValueError; an unknown vertex raises KeyError.
- shortest_paths_dag(graph, start): {every vertex: distance}, math.inf when unreachable
- longest_paths_dag(graph, start): the same with the largest distance, -math.inf when
  unreachable
- count_paths_dag(graph, start, end): number of different paths (parallel edges count
  separately); 1 when start == end, 0 when unreachable
Examples: diamond 0->1->3 and 0->2->3 has 2 paths from 0 to 3
Edge cases: negative weights, unreachable vertices, start equal to end, parallel edges.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l09_dag_paths.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l09_dag_paths
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L09 1
"""

import math
from collections.abc import Callable

from dsa.shared import WeightedAdjacency


def shortest_paths_dag(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return the shortest distance to every vertex."""
    # TODO: relax edges in topological order
    raise NotImplementedError("D13.L09 shortest_paths_dag: not implemented yet")


def longest_paths_dag(graph: WeightedAdjacency, start: int) -> dict[int, float]:
    """Return the longest distance to every vertex."""
    # TODO: the same sweep, choosing the larger value
    raise NotImplementedError("D13.L09 longest_paths_dag: not implemented yet")


def count_paths_dag(graph: WeightedAdjacency, start: int, end: int) -> int:
    """Return the number of paths from `start` to `end`."""
    # TODO: add counts instead of comparing distances
    raise NotImplementedError("D13.L09 count_paths_dag: not implemented yet")


if __name__ == "__main__":
    diamond = {0: [(1, 1), (2, 4)], 1: [(3, 1)], 2: [(3, 1)], 3: []}
    print(shortest_paths_dag(diamond, 0), count_paths_dag(diamond, 0, 3))
