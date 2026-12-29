"""D13.Q04: Can the graph be split into two sides? (reference solution)

Idea: colour the start 0, every neighbour the opposite colour, and so on. An edge between two
equal colours means an odd cycle, and a graph is bipartite exactly when it has none.

Complexity: O(V + E).
Use in practice: checking that relations really are between two kinds of things (users and
items in a recommender).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q04_bipartite.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q04_bipartite
"""

from dsa.shared import Adjacency


def is_bipartite(graph: Adjacency) -> bool:
    """Return True if the graph is two-colourable."""
    if any(u not in graph.get(v, ()) for u, found in graph.items() for v in found):
        raise ValueError("the adjacency list of an undirected graph must be symmetric")
    colour: dict[int, int] = {}
    for root in graph:
        if root in colour:
            continue
        colour[root] = 0
        stack = [root]
        while stack:
            vertex = stack.pop()
            for neighbour in graph[vertex]:
                if neighbour not in colour:
                    colour[neighbour] = 1 - colour[vertex]
                    stack.append(neighbour)
                elif colour[neighbour] == colour[vertex]:
                    return False
    return True


if __name__ == "__main__":
    print(is_bipartite({0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}))
