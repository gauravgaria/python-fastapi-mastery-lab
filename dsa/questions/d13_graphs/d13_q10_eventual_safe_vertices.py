"""D13.Q10: Vertices that can never reach a cycle

Level: Intermediate   Estimated time: 20 minutes   Priority: C
Prerequisites: D13.L08
Concept note: dsa/concepts/d13_graphs.md

Objective: peel a directed graph from its sinks.

Contract: `graph` is a directed adjacency list. A vertex is safe if **every** path from it ends
at a vertex with no outgoing edges. Return the safe vertices in ascending order.
Examples: {0: [1], 1: [2], 2: [], 3: [3], 4: [3, 2]} -> [0, 1, 2]
Edge cases: self-loop, a vertex with one safe and one unsafe successor, no edges, empty graph.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q10_eventual_safe_vertices.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q10_eventual_safe_vertices
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q10 1
"""

from dsa.shared import Adjacency


def eventual_safe_vertices(graph: Adjacency) -> list[int]:
    """Return the sorted vertices from which every path terminates."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q10 eventual_safe_vertices: not implemented yet")


if __name__ == "__main__":
    print(eventual_safe_vertices({0: [1], 1: [2], 2: [], 3: [3], 4: [3, 2]}))
