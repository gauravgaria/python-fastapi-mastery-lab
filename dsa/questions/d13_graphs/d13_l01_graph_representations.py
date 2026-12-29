"""D13.L01: Adjacency lists, matrices and degrees

Level: Beginner   Estimated time: 30 minutes   Priority: A
Prerequisites: D10.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: turn an edge list into the usual representations, including isolated vertices and
edge direction.

Contract: vertices are 0..vertex_count-1. ValueError for a negative count or an edge using an
unknown vertex. When directed is False every edge works both ways.
- build_adjacency: {vertex: sorted neighbours without duplicates}; every vertex is a key; a
  self-loop lists the vertex once
- build_weighted_adjacency: {vertex: [(neighbour, weight)]} in input order, keeping parallel
  edges; an undirected self-loop is stored once
- build_matrix: matrix[u][v] is 1 if there is an edge u -> v, else 0
- degrees: for an undirected adjacency list; a self-loop adds 2
- in_out_degrees: {vertex: (in degree, out degree)} for a directed adjacency list
Examples: 3 vertices, edge (0, 1) -> {0: [1], 1: [0], 2: []}
Edge cases: no vertices, no edges, isolated vertex, self-loop, repeated edge.
Complexity target: O(V + E) for lists (plus sorting), O(V^2) for the matrix.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l01_graph_representations.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l01_graph_representations
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L01 1
"""

from collections.abc import Iterable

from dsa.shared import Adjacency


def build_adjacency(
    vertex_count: int, edges: Iterable[tuple[int, int]], directed: bool = False
) -> dict[int, list[int]]:
    """Return an adjacency list with sorted, unique neighbours."""
    # TODO: create every key first, then add edges to sets
    raise NotImplementedError("D13.L01 build_adjacency: not implemented yet")


def build_weighted_adjacency(
    vertex_count: int, edges: Iterable[tuple[int, int, int]], directed: bool = False
) -> dict[int, list[tuple[int, int]]]:
    """Return a weighted adjacency list that keeps every edge."""
    # TODO: append (neighbour, weight) pairs
    raise NotImplementedError("D13.L01 build_weighted_adjacency: not implemented yet")


def build_matrix(
    vertex_count: int, edges: Iterable[tuple[int, int]], directed: bool = False
) -> list[list[int]]:
    """Return a 0/1 adjacency matrix."""
    # TODO: build independent rows, not [[0] * n] * n
    raise NotImplementedError("D13.L01 build_matrix: not implemented yet")


def degrees(graph: Adjacency) -> dict[int, int]:
    """Return the degree of every vertex of an undirected graph."""
    # TODO: a self-loop is listed once but touches the vertex twice
    raise NotImplementedError("D13.L01 degrees: not implemented yet")


def in_out_degrees(graph: Adjacency) -> dict[int, tuple[int, int]]:
    """Return (in, out) degrees of a directed graph."""
    # TODO: out degree is the list length; count appearances for in degree
    raise NotImplementedError("D13.L01 in_out_degrees: not implemented yet")


if __name__ == "__main__":
    print(build_adjacency(3, [(0, 1)]), build_matrix(2, [(0, 1)], directed=True))
