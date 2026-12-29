"""D04.Q01: Middle node of a linked list

Level: Beginner   Estimated time: 10 minutes   Priority: A
Prerequisites: D04.L01
Concept note: dsa/concepts/d04_linked_lists.md

Objective: find the middle in one pass without counting first.

Contract: return the middle **node** of the list starting at `head`. For an even number of
nodes return the second of the two middle nodes. An empty list gives None. Do not modify the
list, and use O(1) extra space.
Examples: 1,2,3 -> node 2; 1,2,3,4 -> node 3
Edge cases: empty list, one node, two nodes, repeated values.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q01_middle_node.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_q01_middle_node
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.Q01 1
"""

from dsa.shared import ListNode


def find_midpoint(head: ListNode | None) -> ListNode | None:
    """Return the middle node (the second one for even lengths)."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D04.Q01 find_midpoint: not implemented yet")


if __name__ == "__main__":
    from_list = ListNode(1, ListNode(2, ListNode(3)))
    print(find_midpoint(from_list))
