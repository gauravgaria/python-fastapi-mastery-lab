"""D13.Q04: Can the graph be split into two sides?

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: two-colour a graph during a search.

Contract: `graph` is an undirected (symmetric) adjacency list, otherwise ValueError. Return
True if the vertices can be divided into two groups with every edge crossing between them. A
self-loop makes it False. Check every component.
Examples: square -> True; triangle -> False
Edge cases: empty graph, isolated vertices, odd cycle in a later component, self-loop.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q04_bipartite.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q04_bipartite
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q04 1
"""

from dsa.shared import Adjacency


def is_bipartite(graph: Adjacency) -> bool:
    """Return True if the graph is two-colourable."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q04 is_bipartite: not implemented yet")


if __name__ == "__main__":
    print(is_bipartite({0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}))
