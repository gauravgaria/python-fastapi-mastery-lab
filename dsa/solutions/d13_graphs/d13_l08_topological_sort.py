"""D13.L08: Topological order with Kahn's algorithm (reference solution)

Kahn: count incoming edges; repeatedly output a vertex with count 0 and decrease the counts of
its successors. If vertices remain, each of them still waits for another one: there is a cycle.

A plain queue gives some valid order in O(V + E); a heap gives the deterministic smallest one.
Use in practice: build steps, migrations, and pipeline stages with dependencies. The standard
library offers graphlib.TopologicalSorter.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l08_topological_sort.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l08_topological_sort
"""

import heapq

from dsa.shared import Adjacency


def topological_order(graph: Adjacency) -> list[int] | None:
    """Return the smallest topological order, or None for a cyclic graph."""
    waiting = dict.fromkeys(graph, 0)
    for targets in graph.values():
        for target in targets:
            waiting[target] += 1
    ready = [vertex for vertex, count in waiting.items() if count == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        vertex = heapq.heappop(ready)
        order.append(vertex)
        for target in graph[vertex]:
            waiting[target] -= 1
            if waiting[target] == 0:
                heapq.heappush(ready, target)
    return order if len(order) == len(graph) else None


if __name__ == "__main__":
    print(topological_order({0: [2], 1: [2], 2: [3], 3: []}))
