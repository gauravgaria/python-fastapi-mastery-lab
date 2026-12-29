"""D13.Q12: Count connected groups in a matrix (reference solution)

Run one search from every unvisited city, scanning its matrix row for neighbours. A disjoint
set works equally well.

Reading the whole matrix is unavoidable: O(n^2) time, O(n) space.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q12_count_provinces.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q12_count_provinces
"""

from collections.abc import Sequence


def count_provinces(matrix: Sequence[Sequence[int]]) -> int:
    """Return the number of connected groups."""
    size = len(matrix)
    if any(len(row) != size for row in matrix) or any(
        matrix[i][j] not in (0, 1) or matrix[i][j] != matrix[j][i]
        for i in range(size)
        for j in range(size)
    ):
        raise ValueError("expected a square symmetric 0/1 matrix")
    unvisited = set(range(size))
    groups = 0
    while unvisited:
        groups += 1
        stack = [unvisited.pop()]
        while stack:
            city = stack.pop()
            for other in [other for other in unvisited if matrix[city][other]]:
                unvisited.remove(other)
                stack.append(other)
    return groups


if __name__ == "__main__":
    print(count_provinces([[1, 1, 0], [1, 1, 0], [0, 0, 1]]))
