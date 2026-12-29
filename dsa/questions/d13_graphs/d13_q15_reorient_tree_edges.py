"""D13.Q15: Fewest edge reversals so every vertex reaches the root

Level: Intermediate   Estimated time: 15 minutes   Priority: C
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: traverse a directed tree while ignoring, then judging, edge direction.

Contract: vertices 0..vertex_count-1 and directed edges (from, to) that form a tree when
direction is ignored: exactly vertex_count - 1 edges and connected, otherwise ValueError. The
root must be a vertex. Return how many edges must be reversed so that every vertex has a path
to `root`.
Examples: 3, [(1, 0), (1, 2)], root 0 -> 1
Edge cases: one vertex, all edges already towards the root, all pointing away, not a tree.
Complexity target: O(V).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q15_reorient_tree_edges.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q15_reorient_tree_edges
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q15 1
"""

from collections.abc import Sequence


def min_reversals(vertex_count: int, edges: Sequence[tuple[int, int]], root: int) -> int:
    """Return the number of edges pointing away from the root."""
    # TODO: store each edge in both directions with a cost of 1 for the original one
    raise NotImplementedError("D13.Q15 min_reversals: not implemented yet")


if __name__ == "__main__":
    print(min_reversals(3, [(1, 0), (1, 2)], 0))
