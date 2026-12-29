"""D13.L01: Adjacency lists, matrices and degrees (reference solution)

                        adjacency list      matrix
    space               O(V + E)            O(V^2)
    is there an edge?   O(degree)           O(1)
    visit neighbours    O(degree)           O(V)

Sparse graphs, which are the common case, favour lists.
Complexity: list building is O(V + E log E) with sorted neighbours.
Java comparison: List<List<Integer>> or int[][].

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l01_graph_representations.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l01_graph_representations
"""

from collections.abc import Iterable

from dsa.shared import Adjacency


def build_adjacency(
    vertex_count: int, edges: Iterable[tuple[int, int]], directed: bool = False
) -> dict[int, list[int]]:
    """Return an adjacency list with sorted, unique neighbours."""
    neighbours: dict[int, set[int]] = {v: set() for v in _vertices(vertex_count)}
    for source, target in edges:
        _require(vertex_count, source, target)
        neighbours[source].add(target)
        if not directed:
            neighbours[target].add(source)
    return {vertex: sorted(found) for vertex, found in neighbours.items()}


def build_weighted_adjacency(
    vertex_count: int, edges: Iterable[tuple[int, int, int]], directed: bool = False
) -> dict[int, list[tuple[int, int]]]:
    """Return a weighted adjacency list that keeps every edge."""
    graph: dict[int, list[tuple[int, int]]] = {v: [] for v in _vertices(vertex_count)}
    for source, target, weight in edges:
        _require(vertex_count, source, target)
        graph[source].append((target, weight))
        if not directed and source != target:
            graph[target].append((source, weight))
    return graph


def build_matrix(
    vertex_count: int, edges: Iterable[tuple[int, int]], directed: bool = False
) -> list[list[int]]:
    """Return a 0/1 adjacency matrix."""
    matrix = [[0] * vertex_count for _ in _vertices(vertex_count)]
    for source, target in edges:
        _require(vertex_count, source, target)
        matrix[source][target] = 1
        if not directed:
            matrix[target][source] = 1
    return matrix


def degrees(graph: Adjacency) -> dict[int, int]:
    """Return the degree of every vertex of an undirected graph."""
    return {vertex: len(found) + (vertex in found) for vertex, found in graph.items()}


def in_out_degrees(graph: Adjacency) -> dict[int, tuple[int, int]]:
    """Return (in, out) degrees of a directed graph."""
    incoming = dict.fromkeys(graph, 0)
    for found in graph.values():
        for target in found:
            incoming[target] += 1
    return {vertex: (incoming[vertex], len(found)) for vertex, found in graph.items()}


def _vertices(vertex_count: int) -> range:
    if vertex_count < 0:
        raise ValueError("vertex_count must not be negative")
    return range(vertex_count)


def _require(vertex_count: int, *vertices: int) -> None:
    if not all(0 <= vertex < vertex_count for vertex in vertices):
        raise ValueError(f"unknown vertex in {vertices}")


if __name__ == "__main__":
    print(build_adjacency(3, [(0, 1)]), build_matrix(2, [(0, 1)], directed=True))
