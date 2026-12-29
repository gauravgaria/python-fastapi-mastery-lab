"""D13.Q02: Count connected land areas in a grid (reference solution)

Idea: scan the cells; each unvisited land cell starts a new area, and a search marks all of it.
The stack is explicit: a large island would exceed the recursion limit.

Complexity: O(rows x columns) time and space. Java comparison: many solutions overwrite the
grid; here a visited set keeps the input intact.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q02_count_islands.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q02_count_islands
"""

from collections.abc import Sequence


def count_islands(grid: Sequence[str]) -> int:
    """Return the number of 4-connected land areas."""
    if any(len(row) != len(grid[0]) or set(row) - {"0", "1"} for row in grid):
        raise ValueError("the grid must be rectangular and contain only 0 and 1")
    land = {(r, c) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == "1"}
    islands = 0
    while land:
        islands += 1
        stack = [land.pop()]
        while stack:
            r, c = stack.pop()
            for neighbour in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if neighbour in land:
                    land.remove(neighbour)
                    stack.append(neighbour)
    return islands


if __name__ == "__main__":
    print(count_islands(["110", "010", "001"]))
