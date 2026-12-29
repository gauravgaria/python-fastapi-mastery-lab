"""D04.Q02: Count the nodes of a circular list

Level: Beginner   Estimated time: 10 minutes   Priority: C
Prerequisites: D04.L02
Concept note: dsa/concepts/d04_linked_lists.md

Objective: terminate a traversal that has no None.

Contract: `head` is None or the head of a circular singly linked list, meaning the last node's
next is `head`. Return the number of nodes (0 for None). If the walk reaches None the input is
not circular: raise ValueError. A list whose cycle does not return to `head` is outside this
contract (see D11.Q07).
Examples: ring 4,5,6 -> 3; one node pointing to itself -> 1
Edge cases: None, one node, equal values (compare nodes, not values), a non-circular list.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q02_count_circular_nodes.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_q02_count_circular_nodes
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.Q02 1
"""

from dsa.shared import ListNode


def count_circular_nodes(head: ListNode | None) -> int:
    """Return the number of nodes in the ring."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D04.Q02 count_circular_nodes: not implemented yet")


if __name__ == "__main__":
    only = ListNode(1)
    only.next = only
    print(count_circular_nodes(only))
