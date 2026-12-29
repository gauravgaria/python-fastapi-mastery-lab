"""D13.Q07: Can every room be entered?

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: check reachability from one start.

Contract: rooms[i] lists the keys found in room i; a key is the number of the room it opens.
Room 0 is open. Return True if every room can be entered. A key outside the room numbers raises
ValueError. No rooms gives True.
Examples: [[1], [2], []] -> True; [[1], [], []] -> False
Edge cases: no rooms, one room, keys for already open rooms, a key locked inside its own room.
Complexity target: O(rooms + keys).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q07_keys_and_rooms.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q07_keys_and_rooms
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q07 1
"""

from collections.abc import Sequence


def can_visit_all_rooms(rooms: Sequence[Sequence[int]]) -> bool:
    """Return True if every room is reachable from room 0."""
    # TODO: search from room 0 and compare the visited count with the room count
    raise NotImplementedError("D13.Q07 can_visit_all_rooms: not implemented yet")


if __name__ == "__main__":
    print(can_visit_all_rooms([[1], [2], []]))
