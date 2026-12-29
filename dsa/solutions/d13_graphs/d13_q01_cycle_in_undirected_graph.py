"""D13.Q01: Detect a cycle in an undirected graph (reference solution)

Idea: during a traversal remember each vertex's parent. Meeting an already seen neighbour that
is not the parent closes a cycle. Start from every unseen vertex.

Alternatives: a disjoint set (an edge inside one set closes a cycle), or checking
edges > vertices - components.

Complexity: O(V + E). Note that the directed case needs a different test (D13.Q05).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q01_cycle_in_undirected_graph.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q01_cycle_in_undirected_graph
"""

from dsa.shared import Adjacency


def has_cycle_undirected(graph: Adjacency) -> bool:
    """Return True if the undirected graph contains a cycle."""
    if any(u not in graph.get(v, ()) for u, found in graph.items() for v in found):
        raise ValueError("the adjacency list of an undirected graph must be symmetric")
    seen: set[int] = set()
    for root in graph:
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, None)]
        while stack:
            vertex, parent = stack.pop()
            for neighbour in graph[vertex]:
                if neighbour == parent:
                    continue
                if neighbour in seen:
                    return True
                seen.add(neighbour)
                stack.append((neighbour, vertex))
    return False


if __name__ == "__main__":
    print(has_cycle_undirected({0: [1, 2], 1: [0, 2], 2: [0, 1]}))
