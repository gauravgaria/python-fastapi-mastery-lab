"""D13.Q02: Count connected land areas in a grid

Level: Intermediate   Estimated time: 15 minutes   Priority: A
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: treat a grid as a graph and count its components.

Contract: `grid` is a list of equal-length strings of "1" (land) and "0" (water). Land cells
connect up, down, left and right only. Return the number of connected land areas. ValueError
for ragged rows or other characters. Do not modify the input, and handle a large all-land grid.
Examples: ["110", "010", "001"] -> 2
Edge cases: empty grid, all water, all land, diagonal neighbours (not connected).
Complexity target: O(rows x columns).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q02_count_islands.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q02_count_islands
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q02 1
"""

from collections.abc import Sequence


def count_islands(grid: Sequence[str]) -> int:
    """Return the number of 4-connected land areas."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q02 count_islands: not implemented yet")


if __name__ == "__main__":
    print(count_islands(["110", "010", "001"]))
