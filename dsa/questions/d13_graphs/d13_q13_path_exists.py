"""D13.Q13: Is there a path between two vertices?

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: build a graph from an edge list and search it.

Contract: an undirected graph with vertices 0..vertex_count-1. Return True if `destination` can
be reached from `source`. ValueError for any unknown vertex.
Examples: 3, [(0, 1)], 0, 1 -> True; 3, [(0, 1)], 0, 2 -> False
Edge cases: source equal to destination, isolated vertices, cycles, no edges.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q13_path_exists.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q13_path_exists
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q13 1
"""

from collections.abc import Sequence


def path_exists(
    vertex_count: int, edges: Sequence[tuple[int, int]], source: int, destination: int
) -> bool:
    """Return True if the two vertices are connected."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q13 path_exists: not implemented yet")


if __name__ == "__main__":
    print(path_exists(3, [(0, 1)], 0, 1), path_exists(3, [(0, 1)], 0, 2))
