"""D13.L06: Minimum spanning tree with Prim and Kruskal (reference solution)

Both rely on the cut property: the lightest edge leaving any set of vertices can be part of a
minimum spanning tree.

- Kruskal: take edges from lightest to heaviest, keeping those that join two different
  components (a disjoint set answers that). O(E log E).
- Prim: grow one tree, always adding the lightest edge that leaves it (a heap). Restart from
  every unvisited vertex to build a forest. O(E log E).

Several different trees can share the minimum weight. MSTs are not shortest-path trees, and the
idea does not apply to directed graphs.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l06_minimum_spanning_tree.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l06_minimum_spanning_tree
"""

import heapq
from collections.abc import Sequence

type Edge = tuple[int, int, int]


def kruskal(vertex_count: int, edges: Sequence[Edge]) -> tuple[int, list[Edge]]:
    """Return the weight and edges of a minimum spanning forest."""
    _validate(vertex_count, edges)
    parent = list(range(vertex_count))

    def root(vertex: int) -> int:
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    chosen: list[Edge] = []
    for edge in sorted(edges, key=lambda item: item[2]):
        first, second = root(edge[0]), root(edge[1])
        if first != second:
            parent[first] = second
            chosen.append(edge)
    return sum(edge[2] for edge in chosen), chosen


def prim(vertex_count: int, edges: Sequence[Edge]) -> tuple[int, list[Edge]]:
    """Return the weight and edges of a minimum spanning forest."""
    _validate(vertex_count, edges)
    incident: list[list[tuple[int, int, int]]] = [[] for _ in range(vertex_count)]
    for index, (u, v, weight) in enumerate(edges):
        incident[u].append((weight, index, v))
        incident[v].append((weight, index, u))
    visited: set[int] = set()
    chosen: list[Edge] = []
    for start in range(vertex_count):
        if start in visited:
            continue
        visited.add(start)
        heap = list(incident[start])
        heapq.heapify(heap)
        while heap:
            _weight, index, vertex = heapq.heappop(heap)
            if vertex in visited:
                continue
            visited.add(vertex)
            chosen.append(edges[index])
            for item in incident[vertex]:
                heapq.heappush(heap, item)
    return sum(edge[2] for edge in chosen), chosen


def _validate(vertex_count: int, edges: Sequence[Edge]) -> None:
    if any(not 0 <= vertex < vertex_count for u, v, _ in edges for vertex in (u, v)):
        raise ValueError("edge uses an unknown vertex")


if __name__ == "__main__":
    triangle = [(0, 1, 1), (1, 2, 2), (0, 2, 3)]
    print(kruskal(3, triangle), prim(3, triangle))
