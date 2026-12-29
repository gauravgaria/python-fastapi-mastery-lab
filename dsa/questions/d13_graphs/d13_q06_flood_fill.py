"""D13.Q06: Flood fill

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: search a region of equal values.

Contract: return a new image in which the 4-connected region containing (row, col) that shares
its colour is repainted with `color`. The input is not modified. A start outside the image
(including negative indexes) raises IndexError.
Examples: [[1,1],[1,0]] from (0,0) with 2 -> [[2,2],[2,0]]
Edge cases: new colour equal to the old one, one cell, diagonal cells, large region.
Complexity target: O(rows x columns).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q06_flood_fill.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q06_flood_fill
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q06 1
"""

from collections.abc import Sequence


def flood_fill(image: Sequence[Sequence[int]], row: int, col: int, color: int) -> list[list[int]]:
    """Return a repainted copy of the image."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q06 flood_fill: not implemented yet")


if __name__ == "__main__":
    print(flood_fill([[1, 1], [1, 0]], 0, 0, 2))
