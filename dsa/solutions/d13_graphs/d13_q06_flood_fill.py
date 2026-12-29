"""D13.Q06: Flood fill (reference solution)

Idea: copy the image, remember the original colour, then search from the start through cells
that still have it. If the new colour equals the old one, return early: otherwise repainted
cells still look unvisited and the search never ends.

Complexity: O(rows x columns). Note that a shallow image.copy() would still share the rows.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q06_flood_fill.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q06_flood_fill
"""

from collections.abc import Sequence


def flood_fill(image: Sequence[Sequence[int]], row: int, col: int, color: int) -> list[list[int]]:
    """Return a repainted copy of the image."""
    if not (0 <= row < len(image) and 0 <= col < len(image[row])):
        raise IndexError("start is outside the image")
    result = [list(line) for line in image]
    old = result[row][col]
    if old == color:
        return result
    result[row][col] = color
    stack = [(row, col)]
    while stack:
        r, c = stack.pop()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < len(result) and 0 <= nc < len(result[nr]) and result[nr][nc] == old:
                result[nr][nc] = color
                stack.append((nr, nc))
    return result


if __name__ == "__main__":
    print(flood_fill([[1, 1], [1, 0]], 0, 0, 2))
