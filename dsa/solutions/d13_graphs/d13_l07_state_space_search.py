"""D13.L07: Searching implicit graphs: mazes and the 8-puzzle (reference solution)

A state space is a graph you never build: a function lists the neighbours of a state, and BFS
with a visited set finds a shortest solution. States must be hashable (tuples).

8-puzzle parity: a horizontal move keeps the number of inversions (ignoring the blank), a
vertical move changes it by -2, 0 or +2 on a 3-wide board, so its parity never changes. The
goal has 0 inversions, so only even states are solvable: 9!/2 = 181,440 of them.

Complexity: maze O(rows x columns); puzzle O(states) worst case. Larger puzzles need A* with a
heuristic.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l07_state_space_search.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l07_state_space_search
"""

from collections import deque
from collections.abc import Iterator, Sequence

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def solve_maze(grid: Sequence[str]) -> list[tuple[int, int]] | None:
    """Return a shortest path through the maze, or None."""
    if not grid or not grid[0] or any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("the grid must be a non-empty rectangle")
    start, goal = (0, 0), (len(grid) - 1, len(grid[0]) - 1)
    if grid[0][0] == "#":
        return None
    previous: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        if cell == goal:
            path = [cell]
            while (step := previous[path[-1]]) is not None:
                path.append(step)
            return path[::-1]
        row, column = cell
        for r, c in ((row + 1, column), (row, column + 1), (row - 1, column), (row, column - 1)):
            inside = 0 <= r < len(grid) and 0 <= c < len(grid[0])
            if inside and grid[r][c] != "#" and (r, c) not in previous:
                previous[r, c] = cell
                queue.append((r, c))
    return None


def is_solvable(state: tuple[int, ...]) -> bool:
    """Return True if the goal can be reached from `state`."""
    if sorted(state) != list(range(9)):
        raise ValueError("state must be a permutation of 0..8")
    tiles = [tile for tile in state if tile]
    inversions = sum(a > b for i, a in enumerate(tiles) for b in tiles[i + 1 :])
    return inversions % 2 == 0


def solve_eight_puzzle(state: tuple[int, ...]) -> int | None:
    """Return the minimum number of moves, or None."""
    state = tuple(state)
    if not is_solvable(state):
        return None
    queue = deque([(state, 0)])
    seen = {state}
    while queue:
        current, moves = queue.popleft()
        if current == GOAL:
            return moves
        for neighbour in _moves(current):
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append((neighbour, moves + 1))
    return None


def _moves(state: tuple[int, ...]) -> Iterator[tuple[int, ...]]:
    blank = state.index(0)
    row, column = divmod(blank, 3)
    for r, c in ((row + 1, column), (row - 1, column), (row, column + 1), (row, column - 1)):
        if 0 <= r < 3 and 0 <= c < 3:
            board = list(state)
            board[blank], board[3 * r + c] = board[3 * r + c], 0
            yield tuple(board)


if __name__ == "__main__":
    print(solve_maze(["..", "#."]), solve_eight_puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8)))
