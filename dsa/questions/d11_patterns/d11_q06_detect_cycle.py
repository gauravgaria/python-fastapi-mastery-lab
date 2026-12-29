"""D11.Q06: Detect a cycle in a linked list

Level: Intermediate   Estimated time: 15 minutes   Priority: A
Prerequisites: D04.Q01
Concept note: dsa/concepts/d11_fast_slow_pointers.md

Objective: apply Floyd's two-speed technique.

Contract: return True if following `next` from `head` ever revisits a node. Do not modify the
list and use O(1) extra space: no list, set or dict of visited nodes. Equal values do not
imply a cycle.
Examples: 1 -> 2 -> 3 -> back to 2 gives True; 1 -> 2 -> 3 gives False
Edge cases: empty list, one node without and with a self-loop, repeated values.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q06_detect_cycle.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q06_detect_cycle
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q06 1
"""

from dsa.shared import ListNode


def has_cycle(head: ListNode | None) -> bool:
    """Return True if the list loops back on itself."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q06 has_cycle: not implemented yet")


if __name__ == "__main__":
    print(has_cycle(ListNode(1, ListNode(2))))
