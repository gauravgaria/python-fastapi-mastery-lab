"""D04.Q04: Minimum and maximum of a linked list

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D04.L01
Concept note: dsa/concepts/d04_linked_lists.md

Objective: keep two running results in one traversal.

Contract: return (minimum, maximum) of the node values. An empty list raises ValueError.
Examples: 3,1,4 -> (1, 4); 7 -> (7, 7)
Edge cases: empty list, one node, all negative values, duplicates.
Complexity target: one pass, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q04_min_and_max.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_q04_min_and_max
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.Q04 1
"""

from dsa.shared import ListNode


def min_max(head: ListNode | None) -> tuple[int, int]:
    """Return the smallest and largest node values."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D04.Q04 min_max: not implemented yet")


if __name__ == "__main__":
    print(min_max(ListNode(3, ListNode(1, ListNode(4)))))
