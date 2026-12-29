"""D13.Q07: Can every room be entered? (reference solution)

The rooms are vertices and the keys are directed edges; the question is whether a search from 0
visits everything. Complexity: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q07_keys_and_rooms.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q07_keys_and_rooms
"""

from collections.abc import Sequence


def can_visit_all_rooms(rooms: Sequence[Sequence[int]]) -> bool:
    """Return True if every room is reachable from room 0."""
    if any(not 0 <= key < len(rooms) for keys in rooms for key in keys):
        raise ValueError("a key opens a room that does not exist")
    if not rooms:
        return True
    opened = {0}
    stack = [0]
    while stack:
        for key in rooms[stack.pop()]:
            if key not in opened:
                opened.add(key)
                stack.append(key)
    return len(opened) == len(rooms)


if __name__ == "__main__":
    print(can_visit_all_rooms([[1], [2], []]))
