"""D04.Q02: Count the nodes of a circular list (reference solution)

Idea: count while stepping until the walk is back at `head`, compared by identity (`is`).
Comparing values would stop early on duplicates.

Complexity: O(n) time, O(1) space. Java comparison: `==` on references is Python's `is`.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q02_count_circular_nodes.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_q02_count_circular_nodes
"""

from dsa.shared import ListNode


def count_circular_nodes(head: ListNode | None) -> int:
    """Return the number of nodes in the ring."""
    if head is None:
        return 0
    count, node = 1, head.next
    while node is not head:
        if node is None:
            raise ValueError("the list is not circular")
        count, node = count + 1, node.next
    return count


if __name__ == "__main__":
    only = ListNode(1)
    only.next = only
    print(count_circular_nodes(only))
