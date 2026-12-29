"""D11.Q07: Find the node where a cycle begins

Level: Intermediate   Estimated time: 20 minutes   Priority: B
Prerequisites: D11.Q06
Concept note: dsa/concepts/d11_fast_slow_pointers.md

Objective: use the distances travelled by Floyd's pointers to locate the cycle entry.

Contract: return the first node (by identity) of the cycle reachable from `head`, or None if
there is no cycle. O(1) extra space; do not modify the list.
Examples: 1 -> 2 -> 3 -> back to 2 returns the node holding 2
Edge cases: empty list, cycle starting at head, self-loop at the tail, repeated values.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q07_cycle_entry.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q07_cycle_entry
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q07 1
"""

from dsa.shared import ListNode


def cycle_entry(head: ListNode | None) -> ListNode | None:
    """Return the node at which the cycle starts, or None."""
    # TODO: after the two meet, walk one pointer from head and one from the meeting point
    raise NotImplementedError("D11.Q07 cycle_entry: not implemented yet")


if __name__ == "__main__":
    tail = ListNode(3)
    second = ListNode(2, tail)
    tail.next = second
    print(cycle_entry(ListNode(1, second)).value)
