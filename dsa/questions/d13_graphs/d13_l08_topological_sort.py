"""D13.L08: Topological order with Kahn's algorithm

Level: Intermediate   Estimated time: 25 minutes   Priority: A
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: order tasks so that every dependency comes first, and detect cycles.

Contract: `graph` is a directed adjacency list where u -> v means u must come before v. Return
a topological order of all vertices; when several vertices are available take the smallest
first. Return None if the graph has a cycle.
Examples: {0: [2], 1: [2], 2: [3], 3: []} -> [0, 1, 2, 3]; {0: [1], 1: [0]} -> None
Edge cases: empty graph, isolated vertices, self-loop, a cycle in only one part.
Complexity target: O((V + E) log V) with the smallest-first rule.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l08_topological_sort.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l08_topological_sort
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L08 1
"""

import heapq

from dsa.shared import Adjacency


def topological_order(graph: Adjacency) -> list[int] | None:
    """Return the smallest topological order, or None for a cyclic graph."""
    # TODO: track in-degrees and a heap of the vertices that are ready
    raise NotImplementedError("D13.L08 topological_order: not implemented yet")


if __name__ == "__main__":
    print(topological_order({0: [2], 1: [2], 2: [3], 3: []}))
