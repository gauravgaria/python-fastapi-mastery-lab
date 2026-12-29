"""D13.Q13: Is there a path between two vertices? (reference solution)

Build the adjacency list, search from the source, stop when the destination appears.
For many queries on the same graph, a disjoint set answers each in almost O(1).
Complexity: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q13_path_exists.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q13_path_exists
"""

from collections.abc import Sequence


def path_exists(
    vertex_count: int, edges: Sequence[tuple[int, int]], source: int, destination: int
) -> bool:
    """Return True if the two vertices are connected."""
    used = [source, destination, *(vertex for edge in edges for vertex in edge)]
    if any(not 0 <= vertex < vertex_count for vertex in used):
        raise ValueError("unknown vertex")
    graph: list[list[int]] = [[] for _ in range(vertex_count)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    seen = {source}
    stack = [source]
    while stack:
        vertex = stack.pop()
        if vertex == destination:
            return True
        for neighbour in graph[vertex]:
            if neighbour not in seen:
                seen.add(neighbour)
                stack.append(neighbour)
    return False


if __name__ == "__main__":
    print(path_exists(3, [(0, 1)], 0, 1), path_exists(3, [(0, 1)], 0, 2))
