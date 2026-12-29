"""D13.Q15: Fewest edge reversals so every vertex reaches the root (reference solution)

In a tree there is exactly one route from each vertex to the root, so each edge must point
towards the root. Walk outwards from the root over both directions; every edge that is
traversed in its own direction points away and needs reversing.

Validation: a connected graph with V - 1 edges is a tree. Complexity: O(V).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q15_reorient_tree_edges.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q15_reorient_tree_edges
"""

from collections.abc import Sequence


def min_reversals(vertex_count: int, edges: Sequence[tuple[int, int]], root: int) -> int:
    """Return the number of edges pointing away from the root."""
    used = [root, *(vertex for edge in edges for vertex in edge)]
    if any(not 0 <= vertex < vertex_count for vertex in used):
        raise ValueError("unknown vertex")
    if len(edges) != vertex_count - 1:
        raise ValueError("a tree has exactly vertex_count - 1 edges")
    links: list[list[tuple[int, int]]] = [[] for _ in range(vertex_count)]
    for source, target in edges:
        links[source].append((target, 1))
        links[target].append((source, 0))
    seen = {root}
    stack = [root]
    reversals = 0
    while stack:
        for neighbour, away in links[stack.pop()]:
            if neighbour not in seen:
                seen.add(neighbour)
                stack.append(neighbour)
                reversals += away
    if len(seen) != vertex_count:
        raise ValueError("the edges do not form a tree")
    return reversals


if __name__ == "__main__":
    print(min_reversals(3, [(1, 0), (1, 2)], 0))
