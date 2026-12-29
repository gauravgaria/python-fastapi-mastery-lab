"""D13.L07: Searching implicit graphs: mazes and the 8-puzzle

Level: Advanced   Estimated time: 45 minutes   Priority: C
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: treat positions or board states as vertices that are generated on demand.

Contract:
- solve_maze(grid): rows of "." (open) and "#" (wall); move up, down, left or right from the
  top-left to the bottom-right cell. Return one shortest path as (row, column) cells including
  both ends, or None. ValueError for an empty or ragged grid
- is_solvable(state): state is 9 numbers, a permutation of 0..8 (0 is the blank) read row by
  row; the goal is (1,2,3,4,5,6,7,8,0). ValueError otherwise
- solve_eight_puzzle(state): fewest moves to the goal, or None if unsolvable (check
  solvability first, do not search)
Examples: solve_maze(["..", "#."]) -> [(0,0), (0,1), (1,1)]; goal state -> 0 moves
Edge cases: one-cell maze, blocked start or goal, unsolvable puzzle, already solved.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l07_state_space_search.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l07_state_space_search
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L07 1
"""

from collections import deque
from collections.abc import Iterator, Sequence

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def solve_maze(grid: Sequence[str]) -> list[tuple[int, int]] | None:
    """Return a shortest path through the maze, or None."""
    # TODO: BFS over cells, remembering where you came from
    raise NotImplementedError("D13.L07 solve_maze: not implemented yet")


def is_solvable(state: tuple[int, ...]) -> bool:
    """Return True if the goal can be reached from `state`."""
    # TODO: count inversions among the tiles, ignoring the blank
    raise NotImplementedError("D13.L07 is_solvable: not implemented yet")


def solve_eight_puzzle(state: tuple[int, ...]) -> int | None:
    """Return the minimum number of moves, or None."""
    # TODO: reject unsolvable states, then BFS over board tuples
    raise NotImplementedError("D13.L07 solve_eight_puzzle: not implemented yet")


if __name__ == "__main__":
    print(solve_maze(["..", "#."]), solve_eight_puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8)))
