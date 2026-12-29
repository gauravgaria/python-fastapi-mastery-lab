"""D13.L06: Minimum spanning tree with Prim and Kruskal

Level: Advanced   Estimated time: 45 minutes   Priority: C
Prerequisites: D13.L05, D13.L04
Concept note: dsa/concepts/d13_graphs.md

Objective: connect everything as cheaply as possible, two ways.

Contract: an **undirected** weighted graph given as vertex_count and (u, v, weight) edges.
Both kruskal and prim return (total weight, chosen edges). For a disconnected graph return the
minimum spanning **forest**: a tree for each component, vertex_count - components edges in
all. Chosen edges are tuples taken from the input. Self-loops are never chosen; parallel edges
and negative weights are allowed. ValueError for an unknown vertex.
Examples: triangle with weights 1, 2, 3 -> total 3
Edge cases: no vertices, no edges, isolated vertices, equal weights, disconnected graph.
Complexity target: O(E log E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l06_minimum_spanning_tree.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l06_minimum_spanning_tree
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L06 1
"""

import heapq
from collections.abc import Sequence

type Edge = tuple[int, int, int]


def kruskal(vertex_count: int, edges: Sequence[Edge]) -> tuple[int, list[Edge]]:
    """Return the weight and edges of a minimum spanning forest."""
    # TODO: sort by weight; skip an edge whose ends are already connected
    raise NotImplementedError("D13.L06 kruskal: not implemented yet")


def prim(vertex_count: int, edges: Sequence[Edge]) -> tuple[int, list[Edge]]:
    """Return the weight and edges of a minimum spanning forest."""
    # TODO: a heap of edges leaving the tree; start again for each component
    raise NotImplementedError("D13.L06 prim: not implemented yet")


if __name__ == "__main__":
    triangle = [(0, 1, 1), (1, 2, 2), (0, 2, 3)]
    print(kruskal(3, triangle), prim(3, triangle))
