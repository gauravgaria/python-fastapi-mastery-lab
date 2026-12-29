import itertools

import pytest

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def check_path(grid, path):
    assert path[0] == (0, 0) and path[-1] == (len(grid) - 1, len(grid[0]) - 1)
    assert all(grid[r][c] == "." for r, c in path)
    assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in itertools.pairwise(path))


@pytest.mark.parametrize(
    ("grid", "length"),
    [
        (["."], 1),
        (["..", "#."], 3),
        (["...", "##.", "...", ".##", "..."], 11),
        (["....", ".##.", "...."], 6),
    ],
)
def test_maze_shortest_path(impl, grid, length):
    path = impl.solve_maze(grid)
    check_path(grid, path)
    assert len(path) == length


@pytest.mark.parametrize("grid", [["#"], [".#", "#."], ["..#", "###", "..."], ["..", ".#"]])
def test_blocked_maze(impl, grid):
    assert impl.solve_maze(grid) is None


@pytest.mark.parametrize("grid", [[], [""], ["..", "."]])
def test_invalid_maze(impl, grid):
    with pytest.raises(ValueError):
        impl.solve_maze(grid)


def neighbours(state):
    blank = state.index(0)
    for other in range(9):
        if abs(other // 3 - blank // 3) + abs(other % 3 - blank % 3) == 1:
            board = list(state)
            board[blank], board[other] = board[other], 0
            yield tuple(board)


def test_puzzle_distances_near_the_goal(impl):
    distance, frontier = {GOAL: 0}, [GOAL]
    for depth in range(1, 9):
        frontier = [n for s in frontier for n in neighbours(s) if n not in distance]
        for state in frontier:
            distance.setdefault(state, depth)
    for state, moves in list(distance.items())[::7]:
        assert impl.is_solvable(state)
        assert impl.solve_eight_puzzle(state) == moves


def test_unsolvable(impl):
    swapped = (2, 1, 3, 4, 5, 6, 7, 8, 0)
    assert impl.is_solvable(swapped) is False
    assert impl.solve_eight_puzzle(swapped) is None


@pytest.mark.parametrize("state", [(1, 2, 3), (1,) * 9, tuple(range(1, 10))])
def test_invalid_state(impl, state):
    for function in (impl.is_solvable, impl.solve_eight_puzzle):
        with pytest.raises(ValueError):
            function(state)
