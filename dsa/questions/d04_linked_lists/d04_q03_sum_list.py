"""D04.Q03: Sum of a linked list

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D04.L01
Concept note: dsa/concepts/d04_linked_lists.md

Objective: the basic traverse-and-accumulate loop.

Contract: return the sum of the values from `head`; an empty list sums to 0. Do not modify
the list.
Examples: 1,2,3 -> 6; None -> 0
Edge cases: empty list, negative values, a list long enough to overflow naive recursion.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q03_sum_list.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_q03_sum_list
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.Q03 1
"""

from dsa.shared import ListNode


def sum_list(head: ListNode | None) -> int:
    """Return the sum of all node values."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D04.Q03 sum_list: not implemented yet")


if __name__ == "__main__":
    print(sum_list(ListNode(1, ListNode(2))))
