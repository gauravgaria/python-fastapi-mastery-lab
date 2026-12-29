"""D13.L02: Depth-first and breadth-first search (reference solution)

The visited set is what makes graph search differ from tree traversal: without it a cycle loops
forever.

- DFS dives along one branch. To match the recursive order with a stack, push neighbours in
  reverse and mark a vertex when it is **popped**.
- BFS expands in rings, so the first time a vertex is reached is by a fewest-edge path. Mark it
  when it is **enqueued**, or it can enter the queue many times.

Complexity: O(V + E) time, O(V) space (the DFS stack can hold O(E) entries).
Java comparison: the same with ArrayDeque and HashSet.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l02_dfs_and_bfs.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l02_dfs_and_bfs
"""

from collections import deque

from dsa.shared import Adjacency


def dfs_recursive(graph: Adjacency, start: int) -> list[int]:
    """Return the depth-first preorder from `start`."""
    seen: set[int] = set()
    order: list[int] = []

    def visit(vertex: int) -> None:
        seen.add(vertex)
        order.append(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in seen:
                visit(neighbour)

    visit(start)
    return order


def dfs_iterative(graph: Adjacency, start: int) -> list[int]:
    """Return the same preorder using an explicit stack."""
    seen: set[int] = set()
    order: list[int] = []
    stack = [start]
    while stack:
        vertex = stack.pop()
        if vertex in seen:
            continue
        seen.add(vertex)
        order.append(vertex)
        stack.extend(reversed(graph[vertex]))
    return order


def bfs_order(graph: Adjacency, start: int) -> list[int]:
    """Return the breadth-first order from `start`."""
    return list(bfs_distances(graph, start))


def bfs_distances(graph: Adjacency, start: int) -> dict[int, int]:
    """Return the fewest edges to every reachable vertex."""
    if start not in graph:
        raise KeyError(start)
    distance = {start: 0}
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        for neighbour in graph[vertex]:
            if neighbour not in distance:
                distance[neighbour] = distance[vertex] + 1
                queue.append(neighbour)
    return distance


def connected_components(graph: Adjacency) -> list[list[int]]:
    """Return the components of an undirected graph."""
    seen: set[int] = set()
    components = []
    for vertex in sorted(graph):
        if vertex not in seen:
            component = dfs_iterative(graph, vertex)
            seen.update(component)
            components.append(sorted(component))
    return components


if __name__ == "__main__":
    sample = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}
    print(dfs_recursive(sample, 0), bfs_order(sample, 0), bfs_distances(sample, 0))
