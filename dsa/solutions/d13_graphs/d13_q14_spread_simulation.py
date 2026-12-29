"""D13.Q14: Time for a spread to cover a grid (reference solution)

Multi-source BFS: all sources form the first level. Each level is one minute. The answer is the
number of levels that infected something; leftovers mean None.

Running a separate BFS from each source would repeat work.
Complexity: O(rows x columns).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q14_spread_simulation.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q14_spread_simulation
"""

from collections.abc import Sequence


def minutes_to_spread(grid: Sequence[str]) -> int | None:
    """Return the minutes needed to reach every healthy cell, or None."""
    if any(len(row) != len(grid[0]) or set(row) - {"0", "1", "2"} for row in grid):
        raise ValueError("the grid must be rectangular and contain only 0, 1 and 2")
    cells = {(r, c): value for r, row in enumerate(grid) for c, value in enumerate(row)}
    healthy = {cell for cell, value in cells.items() if value == "1"}
    frontier = [cell for cell, value in cells.items() if value == "2"]
    minutes = 0
    while healthy and frontier:
        following = []
        for r, c in frontier:
            for neighbour in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if neighbour in healthy:
                    healthy.remove(neighbour)
                    following.append(neighbour)
        frontier = following
        minutes += bool(following)
    return None if healthy else minutes


if __name__ == "__main__":
    print(minutes_to_spread(["211", "110", "011"]))
