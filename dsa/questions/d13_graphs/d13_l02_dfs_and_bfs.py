"""D13.L02: Depth-first and breadth-first search

Level: Intermediate   Estimated time: 45 minutes   Priority: A
Prerequisites: D13.L01, D09.L01, D06.L01
Concept note: dsa/concepts/d13_graphs.md

Objective: traverse a graph with a visited set, recursively and iteratively.

Contract: `graph` is an adjacency list; neighbours are explored in the listed order. A start
vertex that is not a key raises KeyError.
- dfs_recursive, dfs_iterative: the same preorder of reachable vertices; the iterative one must
  work on a path of 5000 vertices
- bfs_order: reachable vertices in breadth-first order
- bfs_distances: {vertex: fewest edges from start}, reachable vertices only
- connected_components: for an undirected (symmetric) graph; each component sorted, the list
  ordered by smallest member
Examples: {0:[1,2], 1:[0,3], 2:[0], 3:[1]} from 0: DFS [0,1,3,2], BFS [0,1,2,3]
Edge cases: cycles, self-loops, unreachable vertices, a single vertex, empty graph.
Complexity target: O(V + E) time, O(V) space.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l02_dfs_and_bfs.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l02_dfs_and_bfs
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L02 1
"""

from collections import deque

from dsa.shared import Adjacency


def dfs_recursive(graph: Adjacency, start: int) -> list[int]:
    """Return the depth-first preorder from `start`."""
    # TODO: remember what you have visited before recursing
    raise NotImplementedError("D13.L02 dfs_recursive: not implemented yet")


def dfs_iterative(graph: Adjacency, start: int) -> list[int]:
    """Return the same preorder using an explicit stack."""
    # TODO: push neighbours reversed; skip vertices already visited when popped
    raise NotImplementedError("D13.L02 dfs_iterative: not implemented yet")


def bfs_order(graph: Adjacency, start: int) -> list[int]:
    """Return the breadth-first order from `start`."""
    # TODO: distances are discovered in exactly this order
    raise NotImplementedError("D13.L02 bfs_order: not implemented yet")


def bfs_distances(graph: Adjacency, start: int) -> dict[int, int]:
    """Return the fewest edges to every reachable vertex."""
    # TODO: a deque, and record the distance when you enqueue
    raise NotImplementedError("D13.L02 bfs_distances: not implemented yet")


def connected_components(graph: Adjacency) -> list[list[int]]:
    """Return the components of an undirected graph."""
    # TODO: start a new search from every vertex not yet seen, smallest first
    raise NotImplementedError("D13.L02 connected_components: not implemented yet")


if __name__ == "__main__":
    sample = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}
    print(dfs_recursive(sample, 0), bfs_order(sample, 0), bfs_distances(sample, 0))
