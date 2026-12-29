"""D13.Q10: Vertices that can never reach a cycle (reference solution)

Reverse thinking: sinks are safe; a vertex becomes safe when all its successors are. That is
Kahn's algorithm on the reversed graph, using the out-degree as the counter. Whatever is never
released lies on a cycle or leads to one.

Alternative: three-colour DFS.
Complexity: O(V + E).
Use in practice: finding workflow states that are guaranteed to terminate.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q10_eventual_safe_vertices.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q10_eventual_safe_vertices
"""

from dsa.shared import Adjacency


def eventual_safe_vertices(graph: Adjacency) -> list[int]:
    """Return the sorted vertices from which every path terminates."""
    remaining = {vertex: len(targets) for vertex, targets in graph.items()}
    predecessors: dict[int, list[int]] = {vertex: [] for vertex in graph}
    for vertex, targets in graph.items():
        for target in targets:
            predecessors[target].append(vertex)
    safe = [vertex for vertex, count in remaining.items() if count == 0]
    for vertex in safe:
        for previous in predecessors[vertex]:
            remaining[previous] -= 1
            if remaining[previous] == 0:
                safe.append(previous)
    return sorted(safe)


if __name__ == "__main__":
    print(eventual_safe_vertices({0: [1], 1: [2], 2: [], 3: [3], 4: [3, 2]}))
