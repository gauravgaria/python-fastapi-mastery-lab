"""D13.Q12: Count connected groups in a matrix

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D13.L01, D13.L05
Concept note: dsa/concepts/d13_graphs.md

Objective: find components when the graph is given as an adjacency matrix.

Contract: matrix[i][j] == 1 means cities i and j are directly connected. The matrix is square,
symmetric and contains only 0 and 1 (otherwise ValueError); the diagonal does not matter.
Return the number of connected groups.
Examples: [[1,1,0],[1,1,0],[0,0,1]] -> 2
Edge cases: empty matrix, no connections, everything connected, indirect connections.
Complexity target: O(n^2).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q12_count_provinces.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q12_count_provinces
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q12 1
"""

from collections.abc import Sequence


def count_provinces(matrix: Sequence[Sequence[int]]) -> int:
    """Return the number of connected groups."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q12 count_provinces: not implemented yet")


if __name__ == "__main__":
    print(count_provinces([[1, 1, 0], [1, 1, 0], [0, 0, 1]]))
