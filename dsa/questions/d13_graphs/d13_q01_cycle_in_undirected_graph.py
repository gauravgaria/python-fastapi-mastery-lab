"""D13.Q01: Detect a cycle in an undirected graph

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: distinguish going back along the edge you came by from a real cycle.

Contract: `graph` is an undirected adjacency list without repeated neighbours: if v is listed
under u then u is listed under v, otherwise raise ValueError. Return True if any component has
a cycle. A self-loop is a cycle; a single edge is not.
Examples: triangle -> True; path 0-1-2 -> False
Edge cases: several components, isolated vertices, self-loop, asymmetric input.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q01_cycle_in_undirected_graph.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q01_cycle_in_undirected_graph
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q01 1
"""

from dsa.shared import Adjacency


def has_cycle_undirected(graph: Adjacency) -> bool:
    """Return True if the undirected graph contains a cycle."""
    # TODO: check symmetry, then search every component while remembering parents
    raise NotImplementedError("D13.Q01 has_cycle_undirected: not implemented yet")


if __name__ == "__main__":
    print(has_cycle_undirected({0: [1, 2], 1: [0, 2], 2: [0, 1]}))
