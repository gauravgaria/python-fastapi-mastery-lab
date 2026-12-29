"""D13.Q14: Time for a spread to cover a grid

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D13.L03
Concept note: dsa/concepts/d13_graphs.md

Objective: advance several fronts together, one time step per BFS level.

Contract: rows of "0" (empty), "1" (healthy) and "2" (source). Every minute each infected cell
infects its healthy up, down, left and right neighbours. Return the minutes until no healthy
cell remains, 0 if there is none to begin with, or None if some can never be reached.
ValueError for ragged rows or other characters. Do not modify the input.
Examples: ["211", "110", "011"] -> 4; ["2", "0", "1"] -> None
Edge cases: no sources, no healthy cells, several sources, unreachable cell, empty grid.
Complexity target: O(rows x columns).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q14_spread_simulation.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q14_spread_simulation
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q14 1
"""

from collections.abc import Sequence


def minutes_to_spread(grid: Sequence[str]) -> int | None:
    """Return the minutes needed to reach every healthy cell, or None."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q14 minutes_to_spread: not implemented yet")


if __name__ == "__main__":
    print(minutes_to_spread(["211", "110", "011"]))
